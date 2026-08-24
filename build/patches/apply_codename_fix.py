#!/usr/bin/env python3
from pathlib import Path
import re
import sys

if len(sys.argv) != 3:
    raise SystemExit(f"usage: {sys.argv[0]} ROOT ISO_RELEASE_FILE")

root = Path(sys.argv[1])
release_file = Path(sys.argv[2])

etc_os_release = root / "etc/os-release"
usr_os_release = root / "usr/lib/os-release"
lsb_release = root / "etc/lsb-release"

release_text = release_file.read_text()
match = re.search(r"^Codename:\s*(\S+)", release_text, re.MULTILINE)
if not match:
    raise SystemExit(f"No Codename field in {release_file}")
repo_codename = match.group(1)

replacements = [
    (etc_os_release, "VERSION_CODENAME=bootflow", f"VERSION_CODENAME={repo_codename}"),
    (usr_os_release, "VERSION_CODENAME=bootflow", f"VERSION_CODENAME={repo_codename}"),
    (lsb_release, "DISTRIB_CODENAME=bootflow", f"DISTRIB_CODENAME={repo_codename}"),
]

for path, old, new in replacements:
    text = path.read_text()
    old_count = text.count(old)
    new_count = text.count(new)
    if old_count == 1 and new_count == 0:
        path.write_text(text.replace(old, new))
    elif old_count == 0 and new_count == 1:
        pass  # already correct; keeps the repair idempotent
    else:
        raise SystemExit(
            f"Expected exactly one old or new codename in {path}; "
            f"found old={old_count}, new={new_count}"
        )

# Ubuntu tooling such as update-notifier/apt-check deliberately reads
# UBUNTU_CODENAME when ID is a derivative rather than "ubuntu".
ubuntu_codename_line = f"UBUNTU_CODENAME={repo_codename}"
for path in (etc_os_release, usr_os_release):
    text = path.read_text()
    matches = re.findall(r"^UBUNTU_CODENAME=(\S+)$", text, re.MULTILINE)
    if not matches:
        path.write_text(text.rstrip("\n") + "\n" + ubuntu_codename_line + "\n")
    elif matches != [repo_codename]:
        raise SystemExit(f"Unexpected UBUNTU_CODENAME entries in {path}: {matches}")

checks = {
    "etc_version_codename": re.search(r"^VERSION_CODENAME=(\S+)", etc_os_release.read_text(), re.MULTILINE).group(1),
    "etc_ubuntu_codename": re.search(r"^UBUNTU_CODENAME=(\S+)", etc_os_release.read_text(), re.MULTILINE).group(1),
    "usr_version_codename": re.search(r"^VERSION_CODENAME=(\S+)", usr_os_release.read_text(), re.MULTILINE).group(1),
    "usr_ubuntu_codename": re.search(r"^UBUNTU_CODENAME=(\S+)", usr_os_release.read_text(), re.MULTILINE).group(1),
    "lsb_release": re.search(r"^DISTRIB_CODENAME=(\S+)", lsb_release.read_text(), re.MULTILINE).group(1),
    "iso_repository": repo_codename,
}
print(checks)
if len(set(checks.values())) != 1:
    raise SystemExit(f"Codename mismatch remains: {checks}")
print("PASS: target OS codename matches the ISO repository codename")
