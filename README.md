# Filewink

Small file actions, with a full editor when you need it.

Convert photos, edit PDF pages, trim video and audio, and read text from images.
File processing stays on your computer. No account, uploads or ads.

## Get Filewink 0.5.10

| System | Download | Help |
| --- | --- | --- |
| Windows 11 x64 | [Installer (.exe)](https://github.com/ayushxaw/filewink-downloads/releases/download/v0.5.10-windows-preview.1/Filewink-0.5.10-Setup-x64.exe) | [Preview notes and checksums](https://github.com/ayushxaw/filewink-downloads/releases/tag/v0.5.10-windows-preview.1) |
| Ubuntu amd64 | [Package (.deb)](https://github.com/ayushxaw/filewink-downloads/releases/download/v0.5.10-beta.1/filewink-0.5.10-beta1-ubuntu-amd64.deb) | [Beta notes and checksums](https://github.com/ayushxaw/filewink-downloads/releases/tag/v0.5.10-beta.1) |

[Installation and updates](https://filewink.me/#download) · [Report a problem](https://github.com/ayushxaw/filewink-downloads/issues)

After exporting from the wheel, choose **Show folder** to find your file,
**Copy path** to paste its location or **Save to…** to put a copy somewhere else.
This update also fixes a crash when clearing the file list during a long press.

![Filewink action wheel](images/action-wheel.png)

## Install with APT

Download the [APT setup package](https://github.com/ayushxaw/filewink-downloads/releases/download/apt-setup-2/filewink-archive-keyring_2026.12.15.1_all.deb),
open a terminal in its folder and run these commands.

```bash
sudo apt install ./filewink-archive-keyring_2026.12.15.1_all.deb
sudo apt update
sudo apt install filewink
```

The small setup package adds a public signing key and a source scoped to
Filewink. Future published versions arrive through normal APT upgrades.
[Repository details](https://filewink.me/apt/) ·
[Setup checksums](https://github.com/ayushxaw/filewink-downloads/releases/tag/apt-setup-2)

Each release checks installation, upgrade selection, packaged output and removal.
[View the latest deployment checks](https://github.com/ayushxaw/filewink-downloads/actions/workflows/publish-apt.yml)

Run this command to keep Filewink and turn off its APT updates.

```bash
sudo apt purge filewink-archive-keyring
```

### Direct install

For a direct install, download the app `.deb` and run this command in its folder.

```bash
sudo apt install ./filewink-0.5.10-beta1-ubuntu-amd64.deb
```

Apt installs the required Ubuntu libraries and conversion tools. LibreOffice
components install with normal apt recommendations. Internet is needed for
missing packages. You do not need to install Python packages or clone a repo.

Open Filewink from Applications, or choose **Open With → Filewink** on a file.
The small wheel opens quick actions. **Open full app** opens the larger editors. After exporting, use **Save to…** to put a copy in a folder you choose.

For **Shift+hold** and **Shift+Space** in GNOME Files, choose **Enable Files
gestures** in Filewink settings, then close and reopen Files. The right-click
provider also loads when Files restarts. Desktop icons and other file managers
can use Open With; the hold gesture is specific to GNOME Files.

## Everyday tools

- Photos: JPEG, PNG, WebP, AVIF and more; crop, resize, rotate and annotate.
- PDFs: merge, split, reorder, remove and rotate pages; compress, password
  protect, extract pictures, and export text, documents or page images.
- Videos: trim the beginning, end or middle; join kept clips; compress and export.
- Audio: preview, trim, add fades, adjust volume, compress, join or convert tracks, and edit MP3 tags.
- Text: offline OCR with a review step before copying or saving the result.

PDF-to-document conversion can change layout. PDF-to-PowerPoint creates image
slides. OCR can make mistakes. Keep your original signed PDFs. HEIC, PDF text
editing and a multitrack video timeline are not included.

![Filewink photo editor](images/photo-editor.png)

## Remove on Ubuntu

If you enabled user gestures, remove them before uninstalling the app.

```bash
filewink-integrate --uninstall
sudo apt remove filewink
sudo apt purge filewink-archive-keyring  # if you enabled APT updates
```

Quit Filewink first. Your originals, generated files and settings are kept.

## Windows

The Windows preview supports Windows 11 x64. Run the installer and
enable Explorer gestures if you want Shift + hold and Shift + Space.
[Download the Windows installer](https://github.com/ayushxaw/filewink-downloads/releases/download/v0.5.10-windows-preview.1/Filewink-0.5.10-Setup-x64.exe) · [Setup help, checksums and dependency sources](https://github.com/ayushxaw/filewink-downloads/releases/tag/v0.5.10-windows-preview.1)

For an update, close Filewink, download the new installer and run it over the
existing installation. Windows may show a SmartScreen warning because the
preview is unsigned. The installation guide shows how to verify the setup file
with its SHA-256 checksum. [Windows install guide](https://filewink.me/#windows-install)

Filewink can use installed desktop Word, PowerPoint or Excel for supported PDF
conversions. That route is still being tested on Windows 11. LibreOffice is
available separately for users without the matching Microsoft app. [Optional LibreOffice download](https://www.libreoffice.org/download/)

To uninstall, quit Filewink and choose **Settings → Apps → Installed apps → Filewink → Uninstall**.

## About this repository

This is the public download and issue tracker. The Filewink application
repository stays private. The releases contain the app installer, checksums,
installation notes, and matching third-party dependency sources. Those sources
are for Qt/PySide/FFmpeg and do not contain Filewink's private application source.
The application and dependencies retain their individual licences, included in
the installed app under **About → Third-party licences**.

Found a bug? [Open an issue](https://github.com/ayushxaw/filewink-downloads/issues)
with your Windows or Ubuntu version, what you tried and what happened. Leave private files
and passwords out of public reports.

Made by Ayush Awasthi. Filewink is free to use. A voluntary support link will be
added when it is ready.
