import unittest
from cicada import review,answer

class Demo(unittest.TestCase):
    def test_groups(self):
        self.assertEqual([c["ids"] for c in review()], [["B","C"],["D"]])
    def test_fixed(self):
        self.assertEqual([c["ids"] for c in review(personal=False)], [["A"],["D"]])
    def test_busy(self):
        self.assertIn("urgent",answer("busy"))
        self.assertNotIn("Review the source",answer("busy"))
    def test_boundary(self):
        self.assertEqual(len(review([("a",1,"editor",8,False),("b",6,"editor",8,False)])),2)
    def test_unknown(self):
        self.assertEqual(review([("a",0,"new",14,False)]),[])
    def test_invalid(self):
        self.assertIn("Available",answer("erase files"))
