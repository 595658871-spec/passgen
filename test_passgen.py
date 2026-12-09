import string
import unittest

import passgen


class PassgenTest(unittest.TestCase):
    def test_password_has_every_kind(self):
        for _ in range(50):
            pw = passgen.password(12)
            self.assertEqual(len(pw), 12)
            self.assertTrue(any(c.islower() for c in pw))
            self.assertTrue(any(c.isupper() for c in pw))
            self.assertTrue(any(c.isdigit() for c in pw))
            self.assertTrue(any(c in passgen.SYMBOLS for c in pw))

    def test_no_symbols(self):
        pw = passgen.password(20, symbols=False)
        self.assertTrue(all(c in string.ascii_letters + string.digits for c in pw))

    def test_too_short(self):
        with self.assertRaises(ValueError):
            passgen.password(3)

    def test_passphrase(self):
        words = passgen.passphrase(5).split("-")
        self.assertEqual(len(words), 5)
        self.assertTrue(all(w in passgen.WORDS for w in words))

    def test_passwords_differ(self):
        self.assertEqual(len({passgen.password() for _ in range(20)}), 20)

    def test_cli(self):
        self.assertEqual(passgen.main(["-l", "8", "-n", "2"]), 0)
        self.assertEqual(passgen.main(["-l", "2"]), 1)


if __name__ == "__main__":
    unittest.main()
