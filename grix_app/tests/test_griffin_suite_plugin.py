import json
import tempfile
import unittest
from pathlib import Path

from grix.plugins.griffin_suite import plugin


class GriffinSuitePluginTests(unittest.TestCase):
    def test_ignores_appimage_mount_capacity_findings_only(self):
        findings = [
            {
                "id": "inode_usage",
                "title": "/tmp/.mount_GitHubDFMJKM is 100% full (inodes)",
                "status": "red",
                "summary": "100% of inodes used",
                "details": "confirmed; rule SIO-001 v1.0",
            },
            {
                "id": "space_usage",
                "title": "/tmp/.mount_GitHubDFMJKM is 100% full (space)",
                "status": "red",
                "summary": "100% of space used",
                "details": "confirmed; rule SIO-001 v1.0",
            },
            {
                "id": "root_space",
                "title": "/ is 100% full (space)",
                "status": "red",
                "summary": "100% of space used",
            },
            {
                "id": "mount_warning",
                "title": "/tmp/.mount_GitHubDFMJKM is unavailable",
                "status": "yellow",
                "summary": "Mount could not be read",
            },
        ]
        with tempfile.TemporaryDirectory() as temp_dir:
            status_file = Path(temp_dir) / "status.json"
            status_file.write_text(json.dumps(findings))

            results = plugin._parse_status_file("storage", str(status_file))

        self.assertEqual(
            [result.id for result in results],
            ["griffin_storage_root_space", "griffin_storage_mount_warning"],
        )


if __name__ == "__main__":
    unittest.main()
