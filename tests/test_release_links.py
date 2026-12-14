"""A cached button, command or checksum must not point to an older build."""

import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from tools.check_apt_client import latest_package
from tools.check_release_links import RELEASES, verify_page, verify_windows_download


class ReleaseLinkTests(unittest.TestCase):
    def setUp(self):
        deb = "filewink-1.2.10-beta1-ubuntu-amd64.deb"
        exe = "Filewink-1.2.10-Setup-x64.exe"
        ubuntu = f"{RELEASES}/download/v1.2.10-beta.1/{deb}"
        windows = f"{RELEASES}/download/v1.2.10-windows-preview.1/{exe}"
        self.package = {
            "version": "1.2.10~beta1",
            "filename": deb,
            "source_url": ubuntu,
            "sha256": "a" * 64,
        }
        self.installer = windows
        keyring = "filewink-archive-keyring_1.2.10_all.deb"
        setup_url = f"{RELEASES}/download/apt-setup-2/{keyring}"
        self.setup = {"filename": keyring, "source_url": setup_url}
        buttons = f'<a href="{ubuntu}">Ubuntu</a><a href="{windows}">Windows</a>'
        self.html = f"""
        {buttons}{buttons}
        <a href="{setup_url}">Setup</a>
        <button data-copy="setup-commands"></button>
        <code id="setup-commands">sudo apt install ./{keyring}
sudo apt update
sudo apt install filewink</code>
        <a href="{RELEASES}/tag/v1.2.10-windows-preview.1">Preview</a>
        <a href="{RELEASES}/tag/v1.2.10-beta.1">Beta</a>
        <button data-copy="apt-commands"></button>
        <button data-copy="ubuntu-check"></button>
        <button data-copy="windows-check"></button>
        <code id="apt-commands">sudo apt install ./{deb}</code>
        <code id="ubuntu-check">sha256sum {deb}</code>
        <code id="windows-check">(Get-FileHash -Algorithm SHA256 .\\{exe}).Hash</code>
        <code id="windows-sha256">{"B" * 64}</code>
        <code id="ubuntu-sha256">{"a" * 64}</code>
        """

    def test_beta_ten_beats_nine_and_keyring_is_selected_separately(self):
        rows = [
            {"name": name, "version": version, "sha256": "d" * 64}
            for name, version in [
                ("filewink", "0.5.10~beta1"),
                ("filewink", "0.5.9~beta1"),
                ("filewink-archive-keyring", "2026.10.23.1"),
                ("filewink-archive-keyring", "2026.12.15.1"),
            ]
        ]
        with tempfile.TemporaryDirectory() as root:
            site = Path(root)
            (site / "apt").mkdir()
            (site / "apt/manifest.json").write_text(json.dumps({"packages": rows}))
            self.assertEqual(latest_package(site), rows[0])
            self.assertEqual(latest_package(site, "filewink-archive-keyring"), rows[3])

    def test_current_downloads(self):
        self.assertEqual(verify_page(self.html, self.package, self.setup), (self.installer, "b" * 64))

    def test_stale_or_miswired_controls(self):
        for text in (
            "apt-setup-2",
            "sudo apt update",
            "v1.2.10-beta.1",
            self.installer,
            "tag/v1.2.10",
            "sudo apt install",
            "sha256sum",
            "Get-FileHash",
            'data-copy="ubuntu-check"',
            "B" * 64,
            "a" * 64,
        ):
            with self.subTest(text=text), self.assertRaises(ValueError):
                verify_page(self.html.replace(text, "wrong", 1), self.package, self.setup)

    @patch("tools.check_release_links.subprocess.run")
    def test_public_installer_must_match_the_displayed_checksum(self, run):
        def download(args, check):
            self.assertTrue(check)
            self.assertEqual(args[-1], self.installer)
            Path(args[args.index("--output") + 1]).write_bytes(b"fixture")

        run.side_effect = download
        verify_windows_download(self.installer, hashlib.sha256(b"fixture").hexdigest())
        with self.assertRaisesRegex(ValueError, "checksum"):
            verify_windows_download(self.installer, "b" * 64)
