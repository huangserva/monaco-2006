# SPDX-License-Identifier: MIT
"""Restore matching Monaco 2006 media into this checkout. MIT, huangserva."""
import argparse
import hashlib
from pathlib import Path, PurePosixPath
import shutil
import tempfile
from urllib.parse import urlsplit
from urllib.request import urlopen
from zipfile import ZipFile, BadZipFile

ROOT = Path(__file__).resolve().parent
EXPECTED = "45b197db107b0c48d96e1fbb6440f000a1aa5ea478973cf8392888bbd39babab"
SIZE = 989859875

def digest(path):
    value = hashlib.sha256()
    with path.open("rb") as src:
        for block in iter(lambda: src.read(1024 * 1024), b""):
            value.update(block)
    return value.hexdigest()

def download(url, path):
    if urlsplit(url).scheme != "https":
        raise ValueError("Use an HTTPS release URL.")
    with urlopen(url, timeout=60) as src, path.open("xb") as dst:
        if urlsplit(src.geturl()).scheme != "https":
            raise ValueError("Insecure redirect.")
        for block in iter(lambda: src.read(1024 * 1024), b""):
            if dst.tell() + len(block) > SIZE:
                raise ValueError("Attachment exceeds expected size.")
            dst.write(block)

def restore(archive, stage):
    if archive.stat().st_size != SIZE or digest(archive) != EXPECTED:
        raise ValueError("Wrong attachment size or SHA-256. Check the release tag.")
    hashes = {}
    for line in (ROOT / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        fingerprint, name = line.split("  ", 1)
        hashes[name] = fingerprint
    to_install = []
    with ZipFile(archive) as bundle:
        seen = set()
        for info in bundle.infolist():
            name = info.filename
            rel = PurePosixPath(name)
            if (name in seen or name not in hashes or str(rel) != name or
                    ".." in rel.parts or "\\" in name or not name.startswith("film/") or
                    info.is_dir() or (info.external_attr >> 16) & 0o170000 != 0o100000):
                raise ValueError("Invalid media member: " + name)
            seen.add(name)
            target = ROOT / name
            if any((ROOT / p).is_symlink() for p in (rel, *rel.parents)):
                raise ValueError("Symlink in destination: " + name)
            if target.exists():
                if not target.is_file() or digest(target) != hashes[name]:
                    raise ValueError("Preserving local changes: " + name)
                continue
            tmp = stage / name
            tmp.parent.mkdir(parents=True, exist_ok=True)
            with bundle.open(info) as src, tmp.open("xb") as dst:
                shutil.copyfileobj(src, dst, length=1024 * 1024)
            if digest(tmp) != hashes[name]:
                raise ValueError("File checksum failed: " + name)
            to_install.append((tmp, target))
    for tmp, target in to_install:
        target.parent.mkdir(parents=True, exist_ok=True)
        tmp.replace(target)
    print(f"Verified {len(seen)} assets, installed {len(to_install)} into film/.")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--url", help="HTTPS URL of Monaco-2006-assets.zip")
    group.add_argument("--archive", type=Path, help="Local Monaco-2006-assets.zip")
    args = parser.parse_args()
    try:
        with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
            stage = Path(tmp)
            path = args.archive
            if args.url:
                path = stage / "download.zip"
                download(args.url, path)
            restore(path, stage)
    except (OSError, ValueError, BadZipFile) as error:
        raise SystemExit(f"Cannot install assets: {error}") from error

if __name__ == "__main__":
    main()
