# Download BootFlowOS V2.01

## Official release

Download all ten assets from the [BootFlowOS V2.01 release](https://github.com/BootFlowOS/BootFlowOS-V2.01/releases/tag/v2.01):

- Eight ISO parts named `BootFlowOS_V2_2026.08.23-final-r2-desktop-amd64.iso.part-00` through `part-07`
- `BootFlowOS_V2_2026.08.23-final-r2-desktop-amd64.iso.parts.sha256`
- `BootFlowOS_V2_2026.08.23-final-r2-desktop-amd64.iso.sha256`

Keep every file in the same folder. Each numbered part is required.

## Linux: verify parts and rebuild

```bash
sha256sum -c BootFlowOS_V2_2026.08.23-final-r2-desktop-amd64.iso.parts.sha256
cat BootFlowOS_V2_2026.08.23-final-r2-desktop-amd64.iso.part-* > BootFlowOS_V2_2026.08.23-final-r2-desktop-amd64.iso
sha256sum -c BootFlowOS_V2_2026.08.23-final-r2-desktop-amd64.iso.sha256
```

The final command must report `OK`.

## Windows PowerShell: rebuild and verify

Open PowerShell in the download folder and run:

```powershell
$base = "BootFlowOS_V2_2026.08.23-final-r2-desktop-amd64.iso"
$out = [System.IO.File]::Create($base)
try {
    Get-ChildItem "$base.part-*" | Sort-Object Name | ForEach-Object {
        $in = [System.IO.File]::OpenRead($_.FullName)
        try { $in.CopyTo($out) } finally { $in.Dispose() }
    }
} finally {
    $out.Dispose()
}
(Get-FileHash $base -Algorithm SHA256).Hash.ToLower()
```

Expected SHA-256:

```text
94e12b2b21971922a36333746c66d44e4a89d1350e76dcb912733e1754af1782
```

## Write the ISO to USB

Use a proper imaging utility rather than copying the ISO onto a normally formatted USB drive:

- Windows: Rufus or Balena Etcher
- Linux: GNOME Disks, KDE ISO Image Writer, Balena Etcher, or Ventoy
- Cross-platform: Ventoy or Balena Etcher

Use an 8 GiB or larger USB drive. Writing the image erases that USB drive.
