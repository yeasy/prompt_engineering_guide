"""Run the anti-pattern scripts printed in Appendix E (extended), in both editions."""

import contextlib
import io
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
NAME = "appendix/e2_anti_patterns_deep_dive.md"
CLEAN_PROMPTS = {
    "": "写一个 Python 函数，反转字符串。如果输入不是字符串，返回 null。",
    "en/": "Write a Python function that reverses a string. If the input isn't a string, return null.",
}
CHECKS = {
    "": ("冗余与过度限定", "负向指令优先", "单次调用的超载", "格式要求过死", "缺乏退路"),
    "en/": ("redundancy", "negative instructions first", "overloaded call", "rigid formatting", "no fallback"),
}


def load(edition: str) -> tuple[str, dict, str]:
    text = (ROOT / edition / NAME).read_text(encoding="utf-8")
    namespace: dict = {}
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        for block in re.findall(r"^```python\n(.*?)^```$", text, re.MULTILINE | re.DOTALL):
            exec(compile(block, edition + NAME, "exec"), namespace)
    return text, namespace, output.getvalue()


class AntiPatternScriptTests(unittest.TestCase):
    def setUp(self):
        self.editions = {edition: load(edition) for edition in CLEAN_PROMPTS}

    def test_detector_flags_its_own_bad_example_only(self):
        for edition, (_, ns, _) in self.editions.items():
            with self.subTest(edition=edition or "zh"):
                details = ns["detect_over_prompting"](ns["bad_prompt"])["details"]
                self.assertTrue(all(details.values()), details)
                self.assertEqual(ns["diagnose"](CLEAN_PROMPTS[edition]), [])

    def test_printed_output_matches_the_book(self):
        for edition, (text, _, output) in self.editions.items():
            with self.subTest(edition=edition or "zh"):
                printed = "".join(
                    re.findall(r"^```python\n.*?^```\n\n[^\n]+\n\n```text\n(.*?)^```$",
                               text, re.MULTILINE | re.DOTALL)
                )
                self.assertEqual(output, printed)

    def test_overloaded_prompt_is_sent_to_a_chain(self):
        for edition, (_, ns, _) in self.editions.items():
            with self.subTest(edition=edition or "zh"):
                self.assertEqual(len(ns["split_tasks"](ns["god_prompt"])), 4)

    def test_workshop_prompt_hits_three_checks_before_and_none_after(self):
        for edition, (text, ns, _) in self.editions.items():
            with self.subTest(edition=edition or "zh"):
                workshop = text[text.index("## E.12"):]
                before = re.search(r"^```text\n(.*?)^```$", workshop, re.MULTILINE | re.DOTALL)[1]
                after = re.search(r"^```xml\n(.*?)^```$", workshop, re.MULTILINE | re.DOTALL)[1]
                self.assertEqual(len(ns["diagnose"](before)), 3)
                self.assertEqual(ns["diagnose"](after), [])

    def test_appendix_e_examples_hit_their_own_check(self):
        for edition, (_, ns, _) in self.editions.items():
            text = (ROOT / edition / "appendix/e_anti_patterns.md").read_text(encoding="utf-8")
            examples = re.findall(r"^```text\n(\[[^\n]+\])\n(.*?)^```$", text, re.MULTILINE | re.DOTALL)
            bad = [body for label, body in examples if label in ("[反模式示例]", "[Anti-pattern Example]")]
            fixed = [body for label, body in examples if label in ("[修正示例]", "[Corrected Example]")]
            self.assertEqual((len(bad), len(fixed)), (5, 4))
            hits = [ns["diagnose"](body) for body in bad]
            for section, found in enumerate(hits):
                with self.subTest(edition=edition or "zh", section=f"E.{section + 1}"):
                    self.assertIn(CHECKS[edition][section], found)
            for body in fixed[2:]:
                self.assertNotIn(CHECKS[edition][4], ns["diagnose"](body))

    def test_chain_keeps_reports_separate(self):
        for edition, (_, ns, _) in self.editions.items():
            with self.subTest(edition=edition or "zh"):
                def generate(prompt):
                    if '"sentiment"' in prompt:
                        return '{"sentiment": "neutral", "risk_score": 2}'
                    return prompt[-8:]

                first, second = (ns["process_report"](r, generate) for r in ("REPORT-A", "REPORT-B"))
                self.assertEqual(first["translation"], "REPORT-A")
                self.assertEqual(second["translation"], "REPORT-B")
                self.assertEqual(first["analysis"]["risk_score"], 2)

    def test_markdown_rate_counts_markdown_outputs(self):
        for edition, (_, ns, _) in self.editions.items():
            with self.subTest(edition=edition or "zh"):
                replies = iter(["# Title", "plain text", "- item", "2 * 3 = 6"])
                self.assertEqual(ns["markdown_rate"]("p", lambda _: next(replies), runs=4), 0.5)


if __name__ == "__main__":
    unittest.main()
