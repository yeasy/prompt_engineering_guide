"""Check facts that the book states in more than one place, and samples readers will copy."""

import json
import re
import sqlite3
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EDITIONS = ("", "en/")


def pages(edition: str) -> list[Path]:
    base = ROOT / edition
    return sorted(base.glob("[01]*/*.md")) + sorted(base.glob("appendix/*.md"))


def fenced(text: str, language: str) -> list[str]:
    pattern = rf"^(`{{3,}}){language}\n(.*?)^\1\s*$"
    return [match[2] for match in re.finditer(pattern, text, re.MULTILINE | re.DOTALL)]


def load_samples(text: str) -> list:
    """Decode one JSON document, or one per line as in a .jsonl file."""
    try:
        return [json.loads(text)]
    except json.JSONDecodeError:
        return [json.loads(line) for line in text.splitlines() if line.strip()]


class BookConsistencyTests(unittest.TestCase):
    def test_contents_match_page_headings(self):
        for edition in EDITIONS:
            contents = (ROOT / edition / "SUMMARY.md").read_text(encoding="utf-8")
            entries = re.findall(r"\* \[(.+?)\]\((\S+?\.md)\)", contents)
            self.assertGreater(len(entries), 100)
            for title, target in entries:
                with self.subTest(page=edition + target):
                    first = (ROOT / edition / target).read_text(encoding="utf-8").lstrip().split("\n", 1)[0]
                    self.assertEqual(first.lstrip("#").strip().replace("`", ""), title)

    def test_figures_are_numbered_in_order(self):
        for edition, word in (("", "图"), ("en/", "Figure")):
            captions: dict[str, list[int]] = {}
            contents = (ROOT / edition / "SUMMARY.md").read_text(encoding="utf-8")
            for target in re.findall(r"\]\((\S+?\.md)\)", contents):
                text = (ROOT / edition / target).read_text(encoding="utf-8")
                for chapter, number in re.findall(rf"^\*{word} (\w+)-(\d+)", text, re.MULTILINE):
                    captions.setdefault(chapter, []).append(int(number))
            self.assertGreater(len(captions), 10)
            for chapter, numbers in captions.items():
                with self.subTest(edition=edition or "zh", chapter=chapter):
                    self.assertEqual(numbers, list(range(1, len(numbers) + 1)))

    def test_json_samples_parse(self):
        count = 0
        for edition in EDITIONS:
            for path in pages(edition):
                for index, sample in enumerate(fenced(path.read_text(encoding="utf-8"), "json")):
                    with self.subTest(page=str(path.relative_to(ROOT)), sample=index):
                        self.assertTrue(load_samples(sample))
                        count += 1
        self.assertGreater(count, 25)

    def test_strict_schemas_list_every_property(self):
        def objects(node):
            if isinstance(node, dict):
                if isinstance(node.get("properties"), dict):
                    yield node
                for value in node.values():
                    yield from objects(value)
            elif isinstance(node, list):
                for value in node:
                    yield from objects(value)

        checked = 0
        for edition in EDITIONS:
            for path in pages(edition):
                for sample in fenced(path.read_text(encoding="utf-8"), "json"):
                    if '"additionalProperties"' not in sample:
                        continue
                    for schema in objects(load_samples(sample)):
                        with self.subTest(page=str(path.relative_to(ROOT))):
                            self.assertIs(schema["additionalProperties"], False)
                            self.assertEqual(set(schema["required"]), set(schema["properties"]))
                            checked += 1
        self.assertGreater(checked, 5)

    def test_temperature_table_matches_the_softmax(self):
        for edition in EDITIONS:
            with self.subTest(edition=edition or "zh"):
                text = (ROOT / edition / "02_llm_basics/2.3_parameters.md").read_text(encoding="utf-8")
                rows = {
                    float(row[0]): [float(value) for value in re.findall(r"([\d.]+)%", row[1])]
                    for row in re.findall(r"^\| ([\d.]+)[^|]*\|((?: [\d.]+% \|){5})$", text, re.MULTILINE)
                }
                self.assertEqual(sorted(rows), [0.5, 1.0, 2.0])
                for temperature, printed in rows.items():
                    weights = [(p / 100) ** (1 / temperature) for p in rows[1.0]]
                    expected = [round(100 * w / sum(weights), 1) for w in weights]
                    self.assertEqual(printed, expected)

    def test_glossaries_define_the_same_terms(self):
        terms = []
        for edition in EDITIONS:
            text = (ROOT / edition / "appendix/b_glossary.md").read_text(encoding="utf-8")
            terms.append(re.findall(r"^\*\*(.+?)\*\*$", text, re.MULTILINE))
        self.assertGreater(len(terms[0]), 50)
        self.assertEqual(len(terms[0]), len(terms[1]))

    def test_decision_tree_queries_run(self):
        for edition in EDITIONS:
            with self.subTest(edition=edition or "zh"):
                text = (ROOT / edition / "appendix/f_decision_tree.md").read_text(encoding="utf-8")
                sales, cities = re.findall(r"^SQL[：:]\s*\n(SELECT .*?;)$", text, re.MULTILINE | re.DOTALL)
                db = sqlite3.connect(":memory:")
                self.addCleanup(db.close)
                db.executescript("""
                    CREATE TABLE products (id INTEGER PRIMARY KEY, name TEXT, rating REAL);
                    CREATE TABLE orders (id INTEGER PRIMARY KEY, product_id INT, city TEXT, amount REAL, order_date TEXT);
                    INSERT INTO products VALUES (1, 'pen', 4.5), (2, 'pen', 4.0), (3, 'ink', 3.0);
                    INSERT INTO orders VALUES
                        (1, 1, 'A', 60000, '2024-01-01'), (2, 1, 'B', 60000, '2024-12-31'),
                        (3, 2, 'A', 60000, '2024-06-01'), (4, 2, 'A', 60000, '2025-01-01'),
                        (5, 3, 'B', 100000, '2024-06-01');
                """)
                self.assertEqual(db.execute(sales).fetchall(), [("pen", 120000)])
                self.assertEqual(dict(db.execute(cities).fetchall()), {"A": 3, "B": 2})


if __name__ == "__main__":
    unittest.main()
