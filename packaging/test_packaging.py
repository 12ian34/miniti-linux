"""Architecture and checksum regressions; synthetic headers are not runtime evidence."""
import hashlib
import importlib.util
import io
import struct
import subprocess
import tarfile
import tempfile
import unittest
from pathlib import Path

from linux_arch import elf_arch

spec = importlib.util.spec_from_file_location("local_package", Path(__file__).with_name("prepare-local-package.py"))
local_package = importlib.util.module_from_spec(spec)
spec.loader.exec_module(local_package)


def header(machine):
    data = bytearray(64)
    data[:7] = b"\x7fELF\x02\x01\x01"
    struct.pack_into("<HH", data, 16, 3, machine)
    return bytes(data)


class PackagingTests(unittest.TestCase):
    def archive(self, directory, arch, machine, version="0.7.2"):
        root = f"miniti-{version}-{arch}-unknown-linux-gnu"
        path = directory / f"{root}.tar.gz"
        with tarfile.open(path, "w:gz") as archive:
            member = tarfile.TarInfo(f"{root}/miniti")
            member.mode = 0o755
            member.size = 64
            archive.addfile(member, io.BytesIO(header(machine)))
        return path

    def test_both_machines_and_invalid_headers(self):
        self.assertEqual(elf_arch(header(62)), "x86_64")
        self.assertEqual(elf_arch(header(183)), "aarch64")
        for data in (b"\xcf\xfa\xed\xfe" + bytes(60), header(40), header(62)[:20],
                     header(62)[:4] + b"\x01" + header(62)[5:]):
            with self.assertRaises(ValueError):
                elf_arch(data)

    def test_candidate_checksums_and_package_directory_for_both_architectures(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            paths = [self.archive(directory, "x86_64", 62), self.archive(directory, "aarch64", 183)]
            output = directory / "candidate"
            local_package.prepare(paths, output)
            for arch, path in zip(("x86_64", "aarch64"), paths):
                result = subprocess.run(["bash", "-c", f'source "$1"; printf "%s\\n%s\\n" "${{source_{arch}[0]}}" "${{sha256sums_{arch}[0]}}"', "test", str(output / "PKGBUILD")], check=True, capture_output=True, text=True)
                self.assertEqual(result.stdout.splitlines(), [path.name, hashlib.sha256(path.read_bytes()).hexdigest()])
                self.assertEqual((output / path.name).read_bytes(), path.read_bytes())
            self.assertIn('miniti-$pkgver-$CARCH-unknown-linux-gnu', (output / "PKGBUILD").read_text())

    def test_wrong_architecture_duplicate_and_mixed_versions_fail_before_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            wrong = self.archive(directory, "aarch64", 62)
            output = directory / "candidate"
            with self.assertRaisesRegex(ValueError, "contains x86_64"):
                local_package.prepare([wrong], output)
            right = self.archive(directory, "aarch64", 183)
            with self.assertRaisesRegex(ValueError, "duplicate"):
                local_package.prepare([right, right], output)
            other = self.archive(directory, "x86_64", 62, "0.8.0")
            with self.assertRaisesRegex(ValueError, "same version"):
                local_package.prepare([right, other], output)
            self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()
