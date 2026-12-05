#!/usr/bin/env python3
"""Identify supported Linux ELF binaries without executing them."""
import argparse
import struct
from pathlib import Path


def elf_arch(header: bytes) -> str:
    if len(header) < 64 or header[:7] != b"\x7fELF\x02\x01\x01":
        raise ValueError("expected a 64-bit little-endian ELF binary")
    if header[7] not in (0, 3):  # System V or GNU/Linux ABI
        raise ValueError("expected a Linux-compatible ELF ABI")
    kind, machine = struct.unpack_from("<HH", header, 16)
    if kind not in (2, 3):  # executable or PIE
        raise ValueError("expected an executable ELF binary")
    try:
        return {62: "x86_64", 183: "aarch64"}[machine]
    except KeyError as error:
        raise ValueError(f"unsupported ELF machine: {machine}") from error


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("--expect", choices=("x86_64", "aarch64"))
    args = parser.parse_args()
    try:
        with args.binary.open("rb") as binary:
            arch = elf_arch(binary.read(64))
        if args.expect and arch != args.expect:
            raise ValueError(f"binary is {arch}, expected {args.expect}")
    except (OSError, ValueError) as error:
        parser.exit(1, f"error: {error}\n")
    print(arch)


if __name__ == "__main__":
    main()
