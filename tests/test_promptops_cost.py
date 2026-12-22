"""Combining API calls shares prefixes without dropping any tasks."""

import re
import unittest
from decimal import Decimal
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CHAPTER = "12_automated_pe/12.5_promptops_cost_management.md"


class PromptOpsCostTests(unittest.TestCase):
    def test_same_workload_after_consolidation(self):
        tasks, calls = 30_000, 21_000
        prefix = calls * 3000 * (Decimal("0.8") * Decimal("0.30")
                                 + Decimal("0.2") * Decimal("3.75")) / 1_000_000
        new_input = tasks * 200 * Decimal("0.003") / 1000
        output = tasks * 200 * Decimal("0.015") / 1000
        total = prefix + new_input + output
        for root in (ROOT, ROOT / "en"):
            with self.subTest(edition=root.name):
                text = (root / CHAPTER).read_text(encoding="utf-8")
                block = text.split("30,000 × 70% = 21,000", 1)[1].split("\n\n", 1)[0]
                self.assertEqual(block.count("200 tokens × 30,000"), 2)
                costs = [Decimal(v) for v in re.findall(r"= \$([\d.]+)", block)]
                self.assertEqual(sum(costs[:2]), prefix)
                self.assertEqual(costs[2:], [new_input, output])
                self.assertIn(f"${total:.2f}", block)
                self.assertIn(f"{1 - total / 378:.0%}", block)


class RiskCaseCostTests(unittest.TestCase):
    """The risk-assessment case must price the before and after states identically."""

    LINE = re.compile(
        r"([\d,]+) × \((\d+)×\$([\d.]+) \+ (\d+)×\$([\d.]+)\) / 1000 = \$([\d,.]+)"
    )
    PREFIX = re.compile(
        r"([\d,]+) × 3000 × \(0\.85×\$([\d.]+) \+ 0\.15×\$([\d.]+)\) / 1M = \$([\d.]+)"
    )

    @staticmethod
    def _number(text):
        return Decimal(text.replace(",", ""))

    def test_same_rates_before_and_after(self):
        for root in (ROOT, ROOT / "en"):
            with self.subTest(edition=root.name):
                chapter = (root / CHAPTER).read_text(encoding="utf-8")
                sections = [s for s in chapter.split("\n#### ") if "3800" in s]
                self.assertEqual(len(sections), 1)
                text = sections[0]
                rows = self.LINE.findall(text)
                # Baseline, then the three optimized tiers.
                self.assertEqual(len(rows), 4, rows)
                for requests, in_tokens, in_rate, out_tokens, out_rate, total in rows:
                    computed = (
                        self._number(requests)
                        * (
                            self._number(in_tokens) * Decimal(in_rate)
                            + self._number(out_tokens) * Decimal(out_rate)
                        )
                        / 1000
                    )
                    self.assertEqual(computed, self._number(total))

                baseline, sonnet_tier = rows[0], rows[1]
                self.assertEqual((baseline[2], baseline[4]), (sonnet_tier[2], sonnet_tier[4]))

                # Each tier pays its own cache prices: hits at 0.1x and misses at 1.25x
                # the input price that the same tier pays for dynamic input.
                prefixes = self.PREFIX.findall(text)
                self.assertEqual(len(prefixes), 3, prefixes)
                prefix_total = Decimal(0)
                for tier, (requests, read, write, cost) in zip(rows[1:], prefixes):
                    input_per_million = Decimal(tier[2]) * 1000
                    self.assertEqual(requests, tier[0])
                    self.assertEqual(Decimal(read), input_per_million * Decimal("0.1"))
                    self.assertEqual(Decimal(write), input_per_million * Decimal("1.25"))
                    computed = self._number(requests) * 3000 * self._rate(read, write) / 1_000_000
                    self.assertEqual(computed, Decimal(cost))
                    prefix_total += computed

                daily_before = self._number(baseline[5])
                dynamic = sum(self._number(r[5]) for r in rows[1:])
                daily_after = dynamic + prefix_total
                self.assertIn(f"${dynamic} + ${prefix_total.normalize()} = ${daily_after.normalize()}", text)
                annual_before, annual_after = daily_before * 365, daily_after * 365
                saving = annual_before - annual_after
                self.assertIn(f"${daily_before:,.0f} × 365 = ${annual_before:,.0f}", text)
                self.assertIn(f"${daily_after.normalize()} × 365 ≈ ${annual_after:,.0f}", text)
                self.assertIn(f"${annual_before:,.0f} − ${annual_after:,.0f} = ${saving:,.0f}", text)
                self.assertRegex(text, rf"= \${saving:,.0f}\D*{saving / annual_before:.0%}")
                self.assertIn(f"≈ {saving / 100_000:.1%}", text)
                self.assertIn(f"ROI ≈ {(saving - 100_000) / 100_000:.1%}", text)
                self.assertIn(f"${saving:,.0f} ÷ 365) ≈ {Decimal(100_000) / (saving / 365):.0f}", text)

                # Without tiers: Sonnet handles every request with the same caching.
                requests = self._number(baseline[0])
                flat_dynamic = self._number(sonnet_tier[5]) / self._number(sonnet_tier[0]) * requests
                flat_prefix = requests * 3000 * self._rate(*prefixes[0][1:3]) / 1_000_000
                flat = flat_dynamic + flat_prefix
                self.assertIn(f"${flat_dynamic:.0f} + ${flat_prefix:.2f} = ${flat:.2f}", text)
                self.assertRegex(text, rf"\${flat:.2f}\D+\${flat - daily_after:.0f}\b")

    @staticmethod
    def _rate(read, write):
        """Average prefix price at the 85% hit rate used by the case."""
        return Decimal("0.85") * Decimal(read) + Decimal("0.15") * Decimal(write)
