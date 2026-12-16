"""URL allowlist in fetch_conditions.get(). Stdlib only, no network.

Run: python3 -m unittest discover -s scripts -p 'test_*.py'
"""
import importlib.util
import pathlib
import tempfile
import time
import unittest
import urllib.request

_spec = importlib.util.spec_from_file_location(
    "fetch_conditions", pathlib.Path(__file__).resolve().parent / "fetch_conditions.py")
fc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(fc)


class UrlAllowlist(unittest.TestCase):
    def test_local_file_is_never_read(self):
        with tempfile.NamedTemporaryFile("w", suffix=".txt") as f:
            f.write("secret")
            f.flush()
            start = time.monotonic()
            with self.assertRaises(ValueError):
                fc.get(pathlib.Path(f.name).as_uri())
            self.assertLess(time.monotonic() - start, 1, "refused URLs must not be retried")

    def test_refused(self):
        for url in ["http://api.weather.gov/points/36.8,-118.9",      # not https
                    "https://example.com/x",                          # not on the list
                    "https://api.weather.gov.example.com/x",          # lookalike host
                    "https://169.254.169.254/latest/meta-data/",      # cloud metadata
                    "https://localhost/x",
                    "ftp://api.weather.gov/x"]:
            with self.subTest(url=url), self.assertRaises(ValueError):
                fc.check_url(url)

    def test_allowed(self):
        for url in ["https://api.weather.gov/gridpoints/HNX/82,97/forecast",
                    "https://roads.dot.ca.gov/roadscell.php?roadnumber=180",
                    "https://router.project-osrm.org/route/v1/driving/1,2;3,4"]:
            with self.subTest(url=url):
                fc.check_url(url)

    def test_redirect_off_the_list_is_refused(self):
        h = fc._AllowlistRedirect()
        req = urllib.request.Request("https://api.weather.gov/points/36.8,-118.9")
        with self.assertRaises(ValueError):
            h.redirect_request(req, None, 302, "Found", {}, "file:///etc/hosts")
        self.assertIsNotNone(
            h.redirect_request(req, None, 301, "Moved", {}, "https://api.weather.gov/points/36.8028,-118.9381"))

    def test_get_fetches_through_the_checked_opener(self):
        calls = []

        class Fake:
            def open(self, req, timeout):
                calls.append(req.full_url)
                raise ValueError("redirect refused")   # what _AllowlistRedirect raises

        real, fc._OPENER = fc._OPENER, Fake()
        try:
            start = time.monotonic()
            with self.assertRaises(ValueError):
                fc.get("https://api.weather.gov/points/36.8,-118.9")
            self.assertLess(time.monotonic() - start, 1, "a refused redirect must not be retried")
        finally:
            fc._OPENER = real
        self.assertEqual(calls, ["https://api.weather.gov/points/36.8,-118.9"])

    def test_checked_opener_carries_the_redirect_guard(self):
        self.assertIn(fc._AllowlistRedirect, {type(h) for h in fc._OPENER.handlers})


if __name__ == "__main__":
    unittest.main()
