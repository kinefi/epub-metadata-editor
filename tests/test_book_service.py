import tempfile
import unittest
import zipfile
from pathlib import Path

from services._book_service import BookService


def create_epub(path: Path) -> None:
    container = """<?xml version="1.0" encoding="UTF-8"?>
<container xmlns="urn:oasis:names:tc:opendocument:xmlns:container">
  <rootfiles>
    <rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/>
  </rootfiles>
</container>
"""
    opf = """<?xml version="1.0" encoding="UTF-8"?>
<package xmlns="http://www.idpf.org/2007/opf" xmlns:dc="http://purl.org/dc/elements/1.1/" version="3.0">
  <metadata>
    <dc:title>Test Book</dc:title>
    <dc:creator>Test Author</dc:creator>
    <dc:publisher>Test Publisher</dc:publisher>
    <dc:date>2024-05-10</dc:date>
    <dc:identifier>urn:isbn:9781234567890</dc:identifier>
  </metadata>
</package>
"""
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr("mimetype", "application/epub+zip")
        archive.writestr("META-INF/container.xml", container)
        archive.writestr("OEBPS/content.opf", opf)


class BookServiceTests(unittest.TestCase):
    def test_extract_isbn_accepts_only_isbn_lengths(self):
        service = BookService(cache_path=Path(":memory:"))

        self.assertEqual(service._extract_isbn(["not an isbn"]), "")
        self.assertEqual(
            service._extract_isbn(["urn:isbn:9781234567890"]), "9781234567890"
        )
        self.assertEqual(service._extract_isbn(["123456789X"]), "")

    def test_format_filename_sanitizes_separators_and_template_fields(self):
        service = BookService(cache_path=Path(":memory:"))

        filename = service.format_filename(
            "{year} - {title} ({author})",
            {
                "year": "ignored",
                "date": "2024-05-10",
                "title": "A/B",
                "author": "C\\D",
            },
        )

        self.assertEqual(filename, "2024 - A_B (C_D).epub")

    def test_get_metadata_reads_epub_and_uses_cache(self):
        with tempfile.TemporaryDirectory() as directory:
            epub_path = Path(directory) / "test.epub"
            cache_path = Path(directory) / "metadata.sqlite3"
            create_epub(epub_path)
            service = BookService(cache_path=cache_path)

            first = service.get_metadata(epub_path)
            second = service.get_metadata(epub_path)

            self.assertEqual(first["title"], "Test Book")
            self.assertEqual(first["author"], "Test Author")
            self.assertEqual(first["isbn"], "9781234567890")
            self.assertEqual(second, first)


if __name__ == "__main__":
    unittest.main()
