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
