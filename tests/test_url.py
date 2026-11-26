import unittest

from scripts.common.url_analyzer import (
    chuan_hoa_url,
    kiem_tra_ip,
    kiem_tra_punycode,
    trich_xuat_dac_trung
)


class TestURLAnalyzer(unittest.TestCase):

    def test_chuan_hoa_url(self):
        self.assertEqual(
            chuan_hoa_url("example.com"),
            "http://example.com"
        )

    def test_kiem_tra_ip(self):
        self.assertTrue(kiem_tra_ip("192.168.1.1"))
        self.assertFalse(kiem_tra_ip("example.com"))

    def test_kiem_tra_punycode(self):
        self.assertTrue(
            kiem_tra_punycode("xn--example-9d0b.com")
        )

        self.assertFalse(
            kiem_tra_punycode("example.com")
        )

    def test_trich_xuat_dac_trung(self):
        ket_qua = trich_xuat_dac_trung(
            "https://example.com/login"
        )

        self.assertEqual(ket_qua["scheme"], "https")
        self.assertEqual(ket_qua["hostname"], "example.com")
        self.assertTrue(ket_qua["is_https"])
        self.assertEqual(ket_qua["path"], "/login")


if __name__ == "__main__":
    unittest.main()