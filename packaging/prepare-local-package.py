#!/usr/bin/env python3
"""Stage checksummed native tarballs with a local makepkg recipe; no release pins change."""
import argparse
import hashlib
import re
import shutil
import tarfile
from pathlib import Path

from linux_arch import elf_arch

RECIPE = Path(__file__).parent / "omarchy-pkgs/miniti-bin/PKGBUILD"
NAME = re.compile(r"miniti-(\d+\.\d+\.\d+)-(x86_64|aarch64)-unknown-linux-gnu\.tar\.gz")


def inspect_archive(path: Path):
    match = NAME.fullmatch(path.name)
    if not match:
        raise ValueError(f"unexpected tarball name: {path.name}")
    version, arch = match.groups()
    root = path.name.removesuffix(".tar.gz")
    with tarfile.open(path, "r:gz") as archive:
        member = archive.getmember(f"{root}/miniti")
        if not member.isfile() or not member.mode & 0o111:
            raise ValueError("archive miniti must be an executable regular file")
        with archive.extractfile(member) as binary:
            actual = elf_arch(binary.read(64))
        if actual != arch:
            raise ValueError(f"{path.name} contains {actual}, expected {arch}")
    return version, arch, hashlib.sha256(path.read_bytes()).hexdigest()


def prepare(paths, output):
    records = [(path, *inspect_archive(path)) for path in paths]
    if len({row[1] for row in records}) != 1:
        raise ValueError("all tarballs must have the same version")
    if len({row[2] for row in records}) != len(records):
        raise ValueError("duplicate architecture")
    # A new directory avoids mixing old tarballs/recipe outputs into a candidate.
    output.mkdir(parents=True, exist_ok=False)
    recipe = RECIPE.read_text()
    recipe = re.sub(r"^pkgver=.*$", f"pkgver={records[0][1]}", recipe, flags=re.M)
    recipe = re.sub(r"^pkgrel=.*$", "pkgrel=1", recipe, flags=re.M)
    recipe = re.sub(r"^arch=.*$", f"arch=({' '.join(row[2] for row in records)})", recipe, flags=re.M)
    recipe = re.sub(r"^(source|sha256sums)_\w+=.*\n", "", recipe, flags=re.M)
    recipe += "\n# Local candidate assets, checked against their ELF architecture.\n"
    for path, _, arch, digest in records:
        recipe += f'source_{arch}=("{path.name}")\nsha256sums_{arch}=(\'{digest}\')\n'
        shutil.copyfile(path, output / path.name)
    (output / "PKGBUILD").write_text(recipe)
    (output / "INSTALL.txt").write_text(
        "Unreleased Linux test candidate. On the matching Arch/Omarchy machine,\n"
        "extract this directory and run makepkg -si as your normal user.\n"
        "The recipe verifies the included tarball's SHA-256 checksum.\n"
        "This is a local package; it does not enable an upstream repository.\n"
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("tarballs", nargs="+", type=Path)
    args = parser.parse_args()
    try:
        prepare(args.tarballs, args.output)
    except (OSError, ValueError, KeyError, tarfile.TarError) as error:
        parser.exit(1, f"error: {error}\n")
    print(args.output)


if __name__ == "__main__":
    main()
