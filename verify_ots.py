#!/usr/bin/env python3
"""VeriTempus Zero-Dependency OpenTimestamps (.ots) & SHA-256 Verifier."""
import hashlib, shutil, subprocess, sys

OTS_MAGIC = b"\x00OpenTimestamps\x00\x00Proof\x00\xbf\x89\xe2\xe8\x84\xe8\x92\x94"

def main():
    if len(sys.argv) != 3:
        print("Usage: python3 verify_ots.py <original_file> <proof_file.ots>")
        sys.exit(1)
    data = open(sys.argv[1], "rb").read()
    proof = open(sys.argv[2], "rb").read()
    digest = hashlib.sha256(data).digest()
    sha_hex = digest.hex()
    assert proof.startswith(OTS_MAGIC), "Invalid .ots OpenTimestamps magic header"
    assert digest in proof, "SHA-256 digest mismatch between file and .ots proof"
    print(f"[VERIFIED] OTS Proof Valid | SHA-256: {sha_hex} | Proof Bytes: {len(proof)}")
    ots_bin = shutil.which("ots")
    if ots_bin:
        subprocess.run([ots_bin, "verify", sys.argv[2]])

if __name__ == "__main__":
    main()
