# Installing BootFlowOS V2.01

## Before starting

- Back up important files.
- Reassemble and verify the ISO using [DOWNLOAD.md](DOWNLOAD.md).
- Write the ISO to an 8 GiB or larger USB drive with Rufus, Etcher, GNOME Disks, KDE ISO Image Writer, or Ventoy.
- Know whether you intend to erase the entire destination disk or preserve another operating system.

## Boot the USB

1. Shut down the destination computer.
2. Insert the BootFlowOS USB.
3. Turn on the computer and open its one-time boot menu. Common keys include `F12`, `F11`, `F9`, `Esc`, and `Del`.
4. Select the USB's UEFI entry.
5. Select the normal **Try or Install** boot option. Use safe graphics only if the normal option produces a black or unusable display.
6. Wait for the live BootFlow desktop. The installer should open automatically; if it does not, launch the installer from the desktop or application menu.

## Installer selections used by the verified test

1. **Language:** English
2. **Accessibility:** Leave options off unless needed
3. **Keyboard:** English (US)
4. **Network:** Connect Ethernet or Wi-Fi if available; offline installation is also supported
5. **Install choice:** Install BootFlow OS (some installer pages may still say Ubuntu)
6. **Installation mode:** Interactive installation
7. **Application selection:** Default selection
8. **Third-party software:** Enable proprietary drivers or media support if your hardware requires them
9. **Disk setup:**
   - For a dedicated BootFlowOS computer, choose **Erase disk and install** only after verifying the target drive.
   - For dual boot or preserved partitions, do not choose Erase disk. Use the guided alongside option or manual partitioning.
10. **Account:** Enter your display name, computer name, username, and a strong password.
11. Review the summary and start installation.
12. When **BootFlow OS 2.0 is installed and ready to use** appears, select **Restart now**.
13. Remove the USB when prompted and press Enter.

## After installation

Open a terminal and verify updates:

```bash
sudo apt-get update
systemctl --failed
systemctl is-active NetworkManager gdm
```

The verified test returned a successful package update, zero failed units, and `active` for both NetworkManager and GDM.

## Hardware caveat

The release passed a complete UEFI virtual-machine installation and first boot. Physical hardware may still require machine-specific graphics, Wi-Fi, Secure Boot, firmware, or storage-controller configuration. Report reproducible problems through the repository's Issues page and include the computer model, GPU, network adapter, boot mode, and exact error text.
