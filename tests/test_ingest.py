import unittest
from pathlib import Path
import tempfile
import importlib.util
import importlib.machinery

# Get path to ingest_url
repo_root = Path(__file__).parent.parent
ingest_url_path = repo_root / "ingest_url"

loader = importlib.machinery.SourceFileLoader("ingest_url", str(ingest_url_path))
spec = importlib.util.spec_from_loader("ingest_url", loader)
ingest_url = importlib.util.module_from_spec(spec)
loader.exec_module(ingest_url)

class TestIngestUrl(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.test_file = Path(self.temp_dir.name) / "test_hash.txt"

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_add_to_file_creates_file(self):
        """Test that add_to_file creates a new file and writes the item."""
        result = ingest_url.add_to_file(self.test_file, "http://example.com/test1")

        self.assertTrue(self.test_file.exists())
        self.assertEqual(result, ["http://example.com/test1"])
        self.assertEqual(self.test_file.read_text().strip(), "http://example.com/test1")

    def test_add_to_file_appends_and_sorts(self):
        """Test that add_to_file appends correctly and sorts the entries."""
        # Setup initial file state with some blank lines and unsorted items
        initial_content = "http://example.com/z\n\nhttp://example.com/a\n  \n"
        self.test_file.write_text(initial_content)

        result = ingest_url.add_to_file(self.test_file, "http://example.com/m")

        expected_list = [
            "http://example.com/a",
            "http://example.com/m",
            "http://example.com/z"
        ]
        self.assertEqual(result, expected_list)
        self.assertEqual(self.test_file.read_text(), "\n".join(expected_list))

    def test_add_to_file_handles_duplicates(self):
        """Test that add_to_file ignores duplicates and doesn't duplicate existing ones."""
        initial_content = "http://example.com/a\nhttp://example.com/a"
        self.test_file.write_text(initial_content)

        result = ingest_url.add_to_file(self.test_file, "http://example.com/a")

        expected_list = ["http://example.com/a"]
        self.assertEqual(result, expected_list)
        self.assertEqual(self.test_file.read_text(), "http://example.com/a")

if __name__ == '__main__':
    unittest.main()
