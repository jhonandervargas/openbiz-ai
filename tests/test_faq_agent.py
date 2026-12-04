import unittest
from faq_agent import answer, FALLBACK

class FAQTests(unittest.TestCase):
    def setUp(self):
        self.entries = [{"questions": ["What are your hours?"], "answer": "9 to 5"}]

    def test_known_question(self):
        self.assertEqual(answer("What are your hours?", self.entries), "9 to 5")

    def test_normalization(self):
        self.assertEqual(answer("WHAT are your hours!", self.entries), "9 to 5")

    def test_unknown(self):
        self.assertEqual(answer("Can I get a refund?", self.entries), FALLBACK)

    def test_empty(self):
        self.assertEqual(answer("", self.entries), FALLBACK)

    def test_conflict(self):
        entries = self.entries + [{"questions": ["What are your hours?"], "answer": "10 to 6"}]
        self.assertEqual(answer("What are your hours?", entries), FALLBACK)
