# BootFlowOS V2.01 release notes

Release date: 2026-08-24  
Architecture: amd64  
Release tag: `v2.01`

V2.01 is the repaired distribution release of BootFlowOS V2. The installed operating system still identifies as BootFlow OS 2.0; `V2.01` identifies this corrected GitHub release and download set.

## Corrections in this release

- Corrected `/cdrom/.disk/info` so Ubuntu Desktop Bootstrap recognizes the intended live media and starts normally.
- Aligned the derivative OS codename fields with the ISO's Ubuntu `resolute` repository.
- Added `UBUNTU_CODENAME=resolute` for Ubuntu tooling that checks the upstream codename on derivative systems.
- Installed the BootFlow archive keyring in the target filesystem so the ISO repository can be authenticated during installation.
- Regenerated the repository metadata and signatures used by the final installer image.
- Rebuilt the SquashFS and ISO checksum metadata after the repairs.

The idempotent codename correction used during the repair is published at [`build/patches/apply_codename_fix.py`](https://github.com/BootFlowOS/BootFlowOS-V2.01/blob/main/build/patches/apply_codename_fix.py). Final release metadata is under [`build/metadata`](https://github.com/BootFlowOS/BootFlowOS-V2.01/tree/main/build/metadata).

## Verification record

The exact release ISO completed:

1. SHA-256 verification
2. UEFI live boot
3. Interactive installation to a fresh blank 40 GiB virtual disk
4. Installation completion
5. Installed-system boot with installation media removed
6. User login and GNOME desktop startup
7. Internet connectivity and Ubuntu repository update
8. NetworkManager and GDM service checks
9. `systemctl --failed` with zero failed units

## ISO identity

```text
Filename: BootFlowOS_V2_2026.08.23-final-r2-desktop-amd64.iso
Bytes:    7950565376
SHA-256:  94e12b2b21971922a36333746c66d44e4a89d1350e76dcb912733e1754af1782
```

See the [download and reconstruction instructions](https://github.com/BootFlowOS/BootFlowOS-V2.01/blob/main/DOWNLOAD.md) for multipart download and reconstruction steps.
