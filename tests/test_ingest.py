import unittest
import subprocess
import os

class TestIngestUrl(unittest.TestCase):
    def test_ssrf_file_scheme(self):
        # Attempt to ingest a local file using the file:// scheme
        result = subprocess.run(
            ["python3", "ingest_url", "file:///etc/hostname"],
            capture_output=True,
            text=True
        )
        # Should exit with non-zero status indicating an error
        self.assertNotEqual(result.returncode, 0)
        # The error output should indicate invalid scheme, not an AttributeError from tempfile (meaning it actually fetched it)
        self.assertIn("ValueError", result.stderr)
        self.assertIn("Invalid scheme", result.stderr)

    def test_ssrf_ftp_scheme(self):
        # Attempt to ingest using ftp:// scheme
        result = subprocess.run(
            ["python3", "ingest_url", "ftp://example.com/test"],
            capture_output=True,
            text=True
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("ValueError", result.stderr)
        self.assertIn("Invalid scheme", result.stderr)

    def test_valid_http_scheme(self):
        # Valid HTTP schema should fail due to DNS/network, or at least not fail with our ValueError
        result = subprocess.run(
            ["python3", "ingest_url", "http://example.com"],
            capture_output=True,
            text=True
        )
        self.assertNotIn("Invalid scheme", result.stderr)
