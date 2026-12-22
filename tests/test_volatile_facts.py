from __future__ import annotations

import tempfile
import unittest
import re
from datetime import date
from pathlib import Path

import check_project_rules as rules


ROOT = Path(__file__).resolve().parents[1]


class VolatileFactsContractTests(unittest.TestCase):
    def check_status(
        self,
        status: str,
        *,
        as_of: date,
        verified_at: str = "2026-07-10",
        expires_at: str = "2026-08-09",
    ) -> list[str]:
        check = getattr(rules, "check_volatile_facts", lambda **_: ["missing checker"])
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            appendix = root / "appendix"
            appendix.mkdir()
            (appendix / "h_volatile_facts.md").write_text(
                "# Facts\n\n"
                f"<!-- volatile-meta: verified_at={verified_at} "
                f"expires_at={expires_at} ttl_days=30 -->\n"
                f"<!-- volatile-status: id=boundary-fact {status} -->\n",
                encoding="utf-8",
            )
            return check(root=root, as_of=as_of, required_fact_ids=set())

    def test_repository_volatile_facts_are_current_and_consistent(self):
        check = getattr(rules, "check_volatile_facts", lambda **_: ["missing checker"])
        # Check the real ledger as of TODAY. Reading as_of out of the ledger's
        # own verified_at made as_of == verified_at, so the TTL window was always
        # a full 30 days and the expired branch was unreachable — any date, past
        # or future, passed. date.today() keeps re-verification working (the
        # reason the hardcoded date was dropped) while letting the ledger actually
        # go stale. Every other as_of in this file targets a synthetic root and is
        # left alone.
        stamped = re.search(
            r"verified_at=(\d{4})-(\d{2})-(\d{2})",
            (ROOT / "appendix" / "h_volatile_facts.md").read_text(encoding="utf-8"),
        )
        self.assertIsNotNone(stamped, "ledger must carry verified_at")
        self.assertEqual(check(root=ROOT, as_of=date.today()), [])

    def test_contract_expires_after_exact_thirty_day_ttl(self):
        check = getattr(rules, "check_volatile_facts", lambda **_: ["missing checker"])
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            appendix = root / "appendix"
            appendix.mkdir()
            (appendix / "h_volatile_facts.md").write_text(
                "# Facts\n\n"
                "<!-- volatile-meta: verified_at=2026-07-10 expires_at=2026-08-09 ttl_days=30 -->\n"
                "<!-- volatile-status: id=current-fact status=current -->\n",
                encoding="utf-8",
            )
            issues = check(root=root, as_of=date(2026, 8, 10), required_fact_ids=set())
        self.assertTrue(any("expired" in issue for issue in issues), issues)

    def test_verification_date_cannot_be_future_and_expiry_is_inclusive(self):
        invalid_verified = self.check_status(
            "status=current",
            as_of=date(2026, 7, 10),
            verified_at="2026-02-30",
            expires_at="2026-04-01",
        )
        self.assertTrue(
            any("verified_at" in issue and "invalid" in issue for issue in invalid_verified),
            invalid_verified,
        )
        invalid_expiry = self.check_status(
            "status=current",
            as_of=date(2026, 7, 10),
            expires_at="2026-02-30",
        )
        self.assertTrue(
            any("expires_at" in issue and "invalid" in issue for issue in invalid_expiry),
            invalid_expiry,
        )
        future = self.check_status(
            "status=current",
            as_of=date(2026, 7, 10),
            verified_at="2026-07-11",
            expires_at="2026-08-10",
        )
        self.assertTrue(
            any("verified_at" in issue and "future" in issue for issue in future),
            future,
        )

        valid_on_expiry = self.check_status(
            "status=current",
            as_of=date(2026, 8, 9),
        )
        self.assertEqual(valid_on_expiry, [])
        expired_next_day = self.check_status(
            "status=current",
            as_of=date(2026, 8, 10),
        )
        self.assertTrue(any("expired" in issue for issue in expired_next_day))

        wrong_expiry = self.check_status(
            "status=current",
            as_of=date(2026, 7, 10),
            expires_at="2026-08-08",
        )
        self.assertTrue(any("expires_at must equal" in issue for issue in wrong_expiry))

    def test_future_status_requires_valid_date_and_transition_at_boundary(self):
        invalid = self.check_status(
            "status=future effective_at=not-a-date",
            as_of=date(2026, 7, 10),
        )
        self.assertTrue(any("effective_at" in issue and "invalid" in issue for issue in invalid), invalid)

        before = self.check_status(
            "status=future effective_at=2026-07-11",
            as_of=date(2026, 7, 10),
        )
        self.assertEqual(before, [])
        at_boundary = self.check_status(
            "status=future effective_at=2026-07-11",
            as_of=date(2026, 7, 11),
        )
        self.assertTrue(
            any("status=future" in issue and "transition" in issue for issue in at_boundary),
            at_boundary,
        )

    def test_conflict_review_date_is_valid_and_only_overdue_after_boundary(self):
        invalid = self.check_status(
            "status=conflict next_review_at=not-a-date",
            as_of=date(2026, 7, 10),
        )
        self.assertTrue(
            any("next_review_at" in issue and "invalid" in issue for issue in invalid),
            invalid,
        )

        on_review_date = self.check_status(
            "status=conflict next_review_at=2026-07-11",
            as_of=date(2026, 7, 11),
        )
        self.assertEqual(on_review_date, [])
        overdue = self.check_status(
            "status=conflict next_review_at=2026-07-11",
            as_of=date(2026, 7, 12),
        )
        self.assertTrue(
            any("status=conflict" in issue and "overdue" in issue for issue in overdue),
            overdue,
        )

    def test_resolved_conflict_date_is_valid_and_not_after_verification_or_as_of(self):
        valid_boundary = self.check_status(
            "status=resolved-conflict previous=conflict resolved_at=2026-07-10",
            as_of=date(2026, 7, 10),
        )
        self.assertEqual(valid_boundary, [])

        invalid = self.check_status(
            "status=resolved-conflict previous=conflict resolved_at=not-a-date",
            as_of=date(2026, 7, 10),
        )
        self.assertTrue(any("resolved_at" in issue and "invalid" in issue for issue in invalid), invalid)
        historical_resolution = self.check_status(
            "status=resolved-conflict previous=conflict resolved_at=2026-07-09",
            as_of=date(2026, 7, 10),
        )
        self.assertEqual(historical_resolution, [])

        after_verification = self.check_status(
            "status=resolved-conflict previous=conflict resolved_at=2026-07-11",
            as_of=date(2026, 7, 12),
        )
        self.assertTrue(
            any("status=resolved-conflict" in issue and "verified_at" in issue for issue in after_verification),
            after_verification,
        )
        after_today = self.check_status(
            "status=resolved-conflict previous=conflict resolved_at=2026-07-11",
            as_of=date(2026, 7, 10),
        )
        self.assertTrue(
            any("status=resolved-conflict" in issue and "as_of" in issue for issue in after_today),
            after_today,
        )

    def test_resolved_conflict_history_survives_the_next_ttl_verification(self):
        issues = self.check_status(
            "status=resolved-conflict previous=conflict resolved_at=2026-07-10",
            as_of=date(2026, 8, 1),
            verified_at="2026-08-01",
            expires_at="2026-08-31",
        )
        self.assertEqual(issues, [])

    def test_future_conflict_and_resolved_transition_require_dates(self):
        check = getattr(rules, "check_volatile_facts", lambda **_: ["missing checker"])
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            appendix = root / "appendix"
            appendix.mkdir()
            (appendix / "h_volatile_facts.md").write_text(
                "# Facts\n\n"
                "<!-- volatile-meta: verified_at=2026-07-10 expires_at=2026-08-09 ttl_days=30 -->\n"
                "<!-- volatile-status: id=future-fact status=future -->\n"
                "<!-- volatile-status: id=conflict-fact status=conflict -->\n"
                "<!-- volatile-status: id=resolved-fact status=resolved-conflict previous=current -->\n",
                encoding="utf-8",
            )
            issues = check(root=root, as_of=date(2026, 7, 10), required_fact_ids=set())
        joined = "\n".join(issues)
        self.assertIn("future-fact", joined)
        self.assertIn("effective_at", joined)
        self.assertIn("conflict-fact", joined)
        self.assertIn("next_review_at", joined)
        self.assertIn("resolved-fact", joined)
        self.assertIn("previous=conflict", joined)
        self.assertIn("resolved_at", joined)

    def test_current_provider_facts_and_official_sources_are_present(self):
        text = (ROOT / "appendix/h_volatile_facts.md").read_text(encoding="utf-8")
        required = (
            "gpt-5.6-sol",
            "gpt-5.6-terra",
            "gpt-5.6-luna",
            "gpt-6-astra",
            "gpt-6.1-sol",
            "gpt-6-luna",
            "https://developers.openai.com/api/docs/changelog",
            "claude-sonnet-5",
            "claude-opus-5-6",
            "claude-sonnet-5-6",
            "Claude Fable 5",
            "https://platform.claude.com/docs/en/release-notes/overview",
            "gemini-3.5-flash",
            "gemini-3.1-pro-preview",
            "https://ai.google.dev/gemini-api/docs/models",
        )
        for marker in required:
            with self.subTest(marker=marker):
                self.assertIn(marker, text)

    def test_repeated_model_platform_and_future_chapters_match_ledger(self):
        check = getattr(rules, "check_volatile_mirrors", lambda **_: ["missing checker"])
        self.assertEqual(check(root=ROOT), [])

    def test_retired_provider_claims_do_not_remain_in_active_prose(self):
        stale_claims = (
            "2026-06-12 起访问暂停",
            "GPT-5.5 | 官方当前前沿模型",
            "当前复杂任务默认候选",
        )
        offenders: list[str] = []
        for path in ROOT.rglob("*.md"):
            if any(part in {".git", ".agent", "node_modules"} for part in path.parts):
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            for stale in stale_claims:
                if stale in text:
                    offenders.append(f"{path.relative_to(ROOT)}: {stale}")
        self.assertEqual(offenders, [])

    def test_retired_model_recommendation_contract_catches_semantic_variants(self):
        check = getattr(
            rules,
            "check_retired_model_recommendations",
            lambda **_: ["missing checker"],
        )
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "chapter.md").write_text(
                "# Model routing\n\n"
                "- 将 GPT-5.5 作为默认候选。\n"
                "- 对高风险任务优先评估 GPT 5.5。\n"
                "- GPT-5.5：高复杂度任务首选。\n"
                "- GPT-5.5 是当前前沿模型。\n",
                encoding="utf-8",
            )
            issues = check(root=root)
        joined = "\n".join(issues)
        for marker in ("默认候选", "优先评估", "首选", "当前前沿"):
            with self.subTest(marker=marker):
                self.assertIn(marker, joined)

    def test_retired_model_name_requires_explicit_historical_or_migration_context(self):
        check = getattr(
            rules,
            "check_retired_model_recommendations",
            lambda **_: ["missing checker"],
        )
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "chapter.md").write_text(
                "# Migration notes\n\n"
                "- GPT-5.5 是迁移来源，仅用于存量兼容基线。\n",
                encoding="utf-8",
            )
            issues = check(root=root)
        self.assertEqual(issues, [])

    def test_active_default_cannot_hide_behind_a_historical_keyword(self):
        check = getattr(
            rules,
            "check_retired_model_recommendations",
            lambda **_: ["missing checker"],
        )
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "chapter.md").write_text(
                "# Conflicting guidance\n\n"
                "- GPT-5.5 虽是历史模型，仍作为当前默认候选。\n",
                encoding="utf-8",
            )
            issues = check(root=root)
        self.assertTrue(any("当前默认候选" in issue for issue in issues), issues)

    def test_english_migration_notes_cannot_recommend_a_retired_model(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "en").mkdir()
            (root / "en/chapter.md").write_text(
                "GPT-5.5 was the migration baseline.\n"
                "Historical GPT-5.5 is the default for this task.\n"
                "We recommend GPT-5.5 for migration.\n"
                "GPT-5.5 for new projects.\n",
                encoding="utf-8",
            )
            issues = rules.check_retired_model_recommendations(root=root)
        self.assertEqual([line.split(":")[1] for line in issues], ["2", "3", "4"])

    def test_repository_has_no_ambiguous_gpt_5_5_active_guidance(self):
        check = getattr(
            rules,
            "check_retired_model_recommendations",
            lambda **_: ["missing checker"],
        )
        self.assertEqual(check(root=ROOT), [])

    def test_verification_date_cannot_predate_a_restored_access_fact(self):
        check = getattr(
            rules,
            "check_verification_chronology",
            lambda **_: ["missing checker"],
        )
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "chapter.md").write_text(
                "# Availability\n\n"
                "本表按 2026-06-17 官方文档可核验的信息整理。\n\n"
                "Claude Fable 5 已于 2026-07-01 恢复访问。\n",
                encoding="utf-8",
            )
            issues = check(root=root)
        self.assertTrue(
            any("2026-06-17" in issue and "2026-07-01" in issue for issue in issues),
            issues,
        )

    def test_verification_date_at_or_after_restoration_is_valid(self):
        check = getattr(
            rules,
            "check_verification_chronology",
            lambda **_: ["missing checker"],
        )
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "chapter.md").write_text(
                "# Availability\n\n"
                "**核验日期：2026-07-10**\n\n"
                "Claude Fable 5 已于 2026-07-01 恢复访问。\n",
                encoding="utf-8",
            )
            issues = check(root=root)
        self.assertEqual(issues, [])

    def test_invalid_chapter_verification_date_is_reported_without_crashing(self):
        check = getattr(
            rules,
            "check_verification_chronology",
            lambda **_: ["missing checker"],
        )
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "chapter.md").write_text(
                "# Availability\n\n"
                "**核验日期：2026-02-30**\n\n"
                "Claude Fable 5 已于 2026-07-01 恢复访问。\n",
                encoding="utf-8",
            )
            issues = check(root=root)
        self.assertTrue(any("invalid verification date" in issue for issue in issues), issues)

    def test_repository_verification_dates_do_not_predate_restoration_facts(self):
        check = getattr(
            rules,
            "check_verification_chronology",
            lambda **_: ["missing checker"],
        )
        self.assertEqual(check(root=ROOT), [])


if __name__ == "__main__":
    unittest.main()
