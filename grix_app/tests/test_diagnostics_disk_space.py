import unittest
from unittest.mock import patch

from grix.modules import diagnostics


class DiskSpaceCheckTests(unittest.TestCase):
    def _check(self, df_output):
        def fake_run(command, *args, **kwargs):
            if command[0] == "df":
                return 0, df_output, ""
            return 1, "", ""

        with patch.object(diagnostics, "_run", side_effect=fake_run), patch(
            "os.path.isdir", return_value=False
        ):
            return diagnostics.check_disk_space()

    def test_read_only_fuse_mount_does_not_report_full_disk(self):
        result = self._check(
            "Target Use% Avail Type\n"
            "/tmp/.mount_Grix-abc 100% 0 fuse.AppImage\n"
        )

        self.assertEqual(result.status, diagnostics.Status.UNKNOWN)
        self.assertFalse(result.force_override)
        self.assertIn("does not indicate a full disk", result.summary)

    def test_full_regular_root_filesystem_still_reports_critical_usage(self):
        result = self._check(
            "Target Use% Avail Type\n"
            "/ 100% 0 ext4\n"
        )

        self.assertEqual(result.status, diagnostics.Status.RED)
        self.assertTrue(result.force_override)


if __name__ == "__main__":
    unittest.main()
