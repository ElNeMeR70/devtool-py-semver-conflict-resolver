import unittest
from core import satisfies, resolve_best

class TestSemver(unittest.TestCase):
    def test_caret_and_tilde(self):
        self.assertTrue(satisfies("1.4.2", "^1.2.0"))
        self.assertFalse(satisfies("2.0.0", "^1.2.0"))
        self.assertEqual(resolve_best(["1.1.0", "1.2.9", "1.4.0"], ["^1.2.0", "~1.2.1"]), "1.2.9")

if __name__ == "__main__":
    unittest.main()
