# BootFlowOS build material

BootFlowOS V2 was assembled with Cubic from an Ubuntu-based live desktop image. This repository publishes the BootFlow-specific source, final release metadata, repair logic, and package manifest without committing generated multi-gigabyte files.

## What is included

- `src/bin/` — launchers for the installer, planner, and widgets
- `src/bootflow-widgets/` — planner, weather, network, temperature, and Conky components
- `src/autostart/` — GNOME autostart entries
- `build/metadata/` — final `.disk/info`, installer source definition, and OS-release metadata
- `build/patches/` — the idempotent codename repair used for V2.01
- `manifests/minimal.manifest` — packages and versions in the verified filesystem image

## What is intentionally excluded

- The extracted Linux root filesystem
- SquashFS images and ISO images
- Ubuntu and third-party package pools
- APT repository signing secrets
- Build caches, browser profiles, logs, virtual disks, and test credentials

These files are either redistributable build products, very large generated artifacts, private material, or unsuitable for source control.

## Reproduction outline

1. Install Cubic on a compatible Ubuntu build host.
2. Create a Cubic project from the appropriate Ubuntu-based live desktop ISO.
3. Apply the contents of `src/` at the corresponding filesystem paths.
4. Apply the final metadata under `build/metadata/`.
5. Ensure the ISO package repository and target OS use the same codename. The repair helper accepts an extracted root and the repository `Release` file:

   ```bash
   python3 build/patches/apply_codename_fix.py EXTRACTED_ROOT ISO_REPOSITORY_RELEASE_FILE
   ```

6. Install the repository's public keyring in the target image. Keep the private signing key outside the project and outside Git.
7. Rebuild repository metadata, sign the repository, regenerate the SquashFS, and let Cubic generate the bootable ISO.
8. Generate SHA-256 data for the exact final image.
9. Test the full installation and first boot in a fresh UEFI VM before publishing.

This is a source and release-engineering snapshot, not a self-contained Ubuntu mirror. The upstream base image and packages must be obtained under their respective licenses and distribution terms.
