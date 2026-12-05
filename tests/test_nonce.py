import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import nonce  # noqa: E402


class NonceTests(unittest.TestCase):
    def test_generate_is_valid_and_unique(self):
        values = {nonce.generate() for _ in range(100)}
        self.assertEqual(len(values), 100)
        self.assertTrue(all(nonce.is_valid(v) for v in values))

    def test_is_valid_rejects_bad_input(self):
        for bad in ["", "xyz", "ABCDEF" * 6, "0" * 31, "0" * 33]:
            self.assertFalse(nonce.is_valid(bad), bad)

    def test_rotate_changes_file(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "nonce.txt"
            first = nonce.write(path)
            second = nonce.write(path)
            self.assertNotEqual(first, second)
            self.assertEqual(nonce.read(path), second)

    def test_check_exit_codes(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "nonce.txt"
            path.write_text("not-a-nonce\n")
            self.assertEqual(nonce.main(["check", "--file", str(path)]), 1)
            nonce.write(path)
            self.assertEqual(nonce.main(["check", "--file", str(path)]), 0)

    def test_repo_nonce_is_valid(self):
        self.assertTrue(nonce.is_valid(nonce.read()))


if __name__ == "__main__":
    unittest.main()
