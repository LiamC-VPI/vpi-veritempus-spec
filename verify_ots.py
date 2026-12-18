#!/usr/bin/env python3
import hashlib, shutil, subprocess, sys
if len(sys.argv) != 3:
    print("Usage: python3 verify_ots.py <original_file> <proof_file.ots>"); sys.exit(1)
h = hashlib.sha256(open(sys.argv[1], "rb").read()).hexdigest()
print(f"[LOCAL SHA-256] {h}")
ots = shutil.which("ots")
if ots: subprocess.run([ots, "verify", sys.argv[2]])
