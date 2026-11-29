#!/usr/bin/env python3
import os
import sys
import hashlib
import shutil

EXPECTED_HASH = "c5a02dca642eaf58dcad83e07c5ea05fa84ff8d3d2b24b8873f0475a164911eb"
FILENAME = "entry.png"

def compute_sha256(filepath):
    sha256 = hashlib.sha256()
    try:
        with open(filepath, "rb") as f:
            while True:
                chunk = f.read(65536)
                if not chunk:
                    break
                sha256.update(chunk)
        return sha256.hexdigest()
    except Exception:
        return None

def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    entry_path = os.path.join(script_dir, FILENAME)

    if not os.path.exists(entry_path):
        sys.stderr.write(f"Error: {FILENAME} not found.\n")
        sys.exit(1)

    digest_orig = compute_sha256(entry_path)
    if digest_orig != EXPECTED_HASH:
        sys.stderr.write("Error: SHA-256 checksum mismatch for source entry.png.\n")
        sys.exit(1)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
    except Exception as e:
        sys.stderr.write(f"Error: Failed to create output directory {output_dir}: {e}\n")
        sys.exit(1)

    dest_path = os.path.join(output_dir, FILENAME)
    try:
        shutil.copy2(entry_path, dest_path)
    except Exception as e:
        sys.stderr.write(f"Error: Failed to copy file to {dest_path}: {e}\n")
        sys.exit(1)

    digest_dest = compute_sha256(dest_path)
    if digest_dest != EXPECTED_HASH:
        sys.stderr.write("Error: SHA-256 checksum mismatch for copied entry.png.\n")
        sys.exit(1)

    sys.stdout.write("entry.png verified and copied successfully.\n")
    sys.exit(0)

if __name__ == "__main__":
    main()
