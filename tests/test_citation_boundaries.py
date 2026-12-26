"""Apply the citation rules in both editions to the same sentence boundaries."""
import unittest

from test_book_snippets import EDITIONS, load


CHAPTER = "09_rag/9.3_rag_prompt_optimization.md"


class CitationBoundariesTest(unittest.TestCase):
    def test_each_sentence_needs_its_own_sources(self):
        for edition in EDITIONS:
            check = load(edition, CHAPTER, "check_citations")["check_citations"]
            for mark in ".!?。！？":
                with self.subTest(edition=edition, mark=mark):
                    self.assertTrue(check(f"未引用{mark} 另一句 [1]。", 1))
                    self.assertTrue(check(f"Not cited{mark}Next sentence [1].", 1))
                    self.assertEqual(check(f"First [1]{mark}第二句 [1][2]。", 2), [])

    def test_numbers_and_abbreviations_stay_in_one_sentence(self):
        for edition in EDITIONS:
            check = load(edition, CHAPTER, "check_citations")["check_citations"]
            for example in (
                "The U.S. office is open [1].",
                "Dr. Lee approved 5.25 dollars [2].",
                "版本 3.1.4 已发布 [1]。下一版下周发布 [2]。",
            ):
                with self.subTest(edition=edition, example=example):
                    self.assertEqual(check(example, 2), [])
                    self.assertTrue(check("No source. " + example, 2))

    def test_note_cannot_hide_a_second_claim(self):
        for edition, note in (("", "资料未说明："), ("en/", "Not stated: ")):
            check = load(edition, CHAPTER, "check_citations")["check_citations"]
            with self.subTest(edition=edition):
                prefix = f"See clause 1.2 [1].\n{note}"
                self.assertEqual(check(prefix + "Who supervises Dr. Lee?", 1), [])
                self.assertTrue(check(prefix + "The limit. 另有要求。", 1))
