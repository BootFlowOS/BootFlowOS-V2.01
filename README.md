# BootFlowOS V2.01

BootFlowOS is an Ubuntu-based amd64 desktop operating system built for gaming, cybersecurity work, daily productivity, and office use. V2.01 is the repaired and fully verified distribution of the BootFlowOS V2 image.

[Download BootFlowOS V2.01](https://github.com/BootFlowOS/BootFlowOS-V2.01/releases/tag/v2.01) · [Installation guide](INSTALL.md) · [Release notes](RELEASE_NOTES.md) · [Checksum instructions](DOWNLOAD.md)

![BootFlowOS installation complete](assets/screenshots/installation-complete.png)

## Release information

| Item | Value |
| --- | --- |
| GitHub release label | BootFlowOS V2.01 |
| Internal OS version | BootFlow OS 2.0 |
| Architecture | amd64 (64-bit x86) |
| Base | Ubuntu Resolute |
| ISO | `BootFlowOS_V2_2026.08.23-final-r2-desktop-amd64.iso` |
| Size | 7,950,565,376 bytes (about 7.4 GiB) |
| SHA-256 | `94e12b2b21971922a36333746c66d44e4a89d1350e76dcb912733e1754af1782` |

The ISO is distributed as eight GitHub release assets because GitHub cannot accept this 7.4 GiB image as one asset. See [DOWNLOAD.md](DOWNLOAD.md) for exact download, reassembly, and verification commands.

## Highlights

- Customized GNOME desktop, BootFlow branding, and system-monitor widgets
- BootFlow planner and desktop reminder notifications
- Gaming foundation including Steam, Wine, Winetricks, GameMode, and Gamescope
- Cybersecurity tools including Nmap, Wireshark, Aircrack-ng, Hashcat, John, Hydra, SQLMap, Nikto, Gobuster, YARA, Radare2, Binwalk, ClamAV, and more
- Daily-use software including Brave Browser, Thunderbird, Rhythmbox, and LibreOffice components
- Automated graphical live installer startup

The complete package list is in [`manifests/minimal.manifest`](manifests/minimal.manifest).

## Verified release status

The exact ISO identified above passed the following checks in a fresh UEFI virtual machine:

- ISO SHA-256 verification
- Live ISO boot
- Full interactive installation to a blank 40 GiB virtual disk
- Installation completion screen
- Boot of the installed system with the ISO removed
- User login and desktop startup
- Internet connectivity and `apt-get update`
- NetworkManager and GDM active
- Zero failed systemd units

![Installation sequence](assets/screenshots/installation-sequence.png)

Additional verification screenshots are available under [`assets/screenshots`](assets/screenshots).

## Repository contents

- `src/` — BootFlow-specific scripts, planner, widgets, and autostart entries
- `build/` — repaired release metadata and the codename-alignment patch
- `manifests/` — package manifest from the verified ISO
- `assets/` — branding and verified installation screenshots
- `release/` — checksum data
- `INSTALL.md` — USB and installation instructions
- `DOWNLOAD.md` — multipart ISO download and verification instructions
- `RELEASE_NOTES.md` — V2.01 changes and test record

Generated ISO files, extracted root filesystems, Ubuntu packages, signing secrets, test virtual disks, and diagnostic workspaces are deliberately excluded from Git. They are build output rather than source and greatly exceed GitHub's normal repository limits.

## Important warning

Installing an operating system can erase a disk. Back up important data and confirm the destination drive before selecting **Erase disk and install**. Use manual partitioning or a guided alongside option if you need to preserve another operating system.

## Support and security

Use [GitHub Issues](https://github.com/BootFlowOS/BootFlowOS-V2.01/issues) for ordinary bugs and feature requests. Do not post vulnerability details publicly; follow [SECURITY.md](SECURITY.md).
