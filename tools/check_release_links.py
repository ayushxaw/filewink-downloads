"""Keep the downloads, checksums and copyable commands in sync with the release."""

import argparse
import hashlib
import re
import subprocess
import tempfile
from html.parser import HTMLParser
from pathlib import Path

from .check_apt_client import latest_package

RELEASES = "https://github.com/ayushxaw/filewink-downloads/releases"


class DownloadPage(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.buttons = []
        self.commands = {}
        self.current = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "a":
            self.links.append(attrs.get("href", ""))
        if "data-copy" in attrs:
            self.buttons.append(attrs["data-copy"])
        if tag == "code" and attrs.get("id"):
            self.current = attrs["id"]
            if self.current in self.commands:
                raise ValueError(f"Duplicate code block {self.current}")
            self.commands[self.current] = ""

    def handle_data(self, data):
        if self.current:
            self.commands[self.current] += data

    def handle_endtag(self, tag):
        if tag == "code":
            self.current = None


def verify_page(html, package, setup):
    page = DownloadPage()
    page.feed(html)
    version, revision = package["version"].split("~beta")
    ubuntu = Path(package["filename"]).name
    windows = f"Filewink-{version}-Setup-x64.exe"
    win_tag = f"v{version}-windows-preview.1"
    win_url = f"{RELEASES}/download/{win_tag}/{windows}"
    installers = [link for link in page.links if link.endswith((".exe", "-ubuntu-amd64.deb"))]
    if set(installers) != {win_url, package["source_url"]} or any(
        installers.count(url) < 2 for url in set(installers)
    ):
        raise ValueError("The homepage and download cards must link to both current installers.")
    for tag in [win_tag, f"v{version}-beta.{revision}"]:
        if f"{RELEASES}/tag/{tag}" not in page.links:
            raise ValueError(f"Missing release notes for {tag}")
    setup_file = Path(setup["filename"]).name
    if [link for link in page.links if "filewink-archive-keyring_" in link] != [setup["source_url"]]:
        raise ValueError("The APT setup link must use the latest keyring.")
    commands = {
        "setup-commands": f"sudo apt install ./{setup_file}\nsudo apt update\nsudo apt install filewink",
        "apt-commands": f"sudo apt install ./{ubuntu}",
        "ubuntu-check": f"sha256sum {ubuntu}",
        "windows-check": f"(Get-FileHash -Algorithm SHA256 .\\{windows}).Hash",
    }
    if sorted(commands) != sorted(page.buttons):
        raise ValueError("The copy buttons do not match the installation and verification commands.")
    for target, expected in commands.items():
        if page.commands.get(target, "").strip() != expected:
            raise ValueError(f"Incorrect command in {target}")
    if page.commands.get("ubuntu-sha256") != package["sha256"]:
        raise ValueError("Ubuntu checksum differs from the signed package index.")
    digest = page.commands.get("windows-sha256", "")
    if not re.fullmatch("[0-9A-Fa-f]{64}", digest):
        raise ValueError("Missing or invalid Windows SHA-256.")
    return win_url, digest.lower()


def verify_windows_download(url, expected):
    # The APT assembly already downloads and verifies the Ubuntu package.
    with tempfile.TemporaryDirectory() as directory:
        installer = Path(directory) / "installer.exe"
        subprocess.run(
            [
                "curl",
                "--disable",
                "--fail",
                "--location",
                "--silent",
                "--show-error",
                "--proto",
                "=https",
                "--proto-redir",
                "=https",
                "--retry",
                "2",
                "--connect-timeout",
                "30",
                "--max-time",
                "600",
                "--max-filesize",
                "250000000",
                "--output",
                str(installer),
                "--",
                url,
            ],
            check=True,
        )
        with installer.open("rb") as stream:
            if hashlib.file_digest(stream, "sha256").hexdigest() != expected:
                raise ValueError("The public Windows download differs from the homepage checksum.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site", required=True, type=Path)
    site = parser.parse_args().site
    url, checksum = verify_page(
        (site / "index.html").read_text(encoding="utf-8"),
        latest_package(site),
        latest_package(site, "filewink-archive-keyring"),
    )
    verify_windows_download(url, checksum)
    print("Verified the download buttons, commands and both installer checksums.")
