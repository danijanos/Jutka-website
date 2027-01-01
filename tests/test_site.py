"""Checks that the HTML validator and the link checker do not cover."""

import re
import unittest
from pathlib import Path

SITE = Path(__file__).parent.parent / "site"
MAX_GALLERY_PICTURE_BYTES = 150_000


def read(name: str) -> str:
    return (SITE / name).read_text(encoding="utf-8")


class SiteTest(unittest.TestCase):
    def test_gallery_pictures_are_small(self):
        pictures = re.findall(r'<img src="([^"]+)"', read("index.html"))
        self.assertTrue(pictures)
        for picture in pictures:
            with self.subTest(picture):
                self.assertLessEqual((SITE / picture).stat().st_size, MAX_GALLERY_PICTURE_BYTES)

    def test_files_used_by_stylesheet_exist(self):
        files = re.findall(r'url\("([^"]+)"\)', read("style.css"))
        self.assertTrue(files)
        for file in files:
            with self.subTest(file):
                self.assertTrue((SITE / file).is_file())

    def test_every_page_has_favicon(self):
        for page in SITE.glob("*.html"):
            with self.subTest(page.name):
                self.assertRegex(read(page.name), r'<link rel="icon" href="/?favicon\.svg"')

    def test_not_found_page_uses_root_paths(self):
        """GitHub shows 404.html at any address, so relative paths would break."""
        for path in re.findall(r'(?:href|src)="([^"]+)"', read("404.html")):
            with self.subTest(path):
                self.assertTrue(path.startswith("/"))


if __name__ == "__main__":
    unittest.main()
