#!/usr/bin/env python3
"""VeriTempus Zero-Knowledge CLI — Local SHA-256 Hashing & Bitcoin .ots Anchoring."""
import hashlib, json, os, sys, urllib.request
from pathlib import Path

OTS_MAGIC = b"\x00OpenTimestamps\x00\x00Proof\x00\xbf\x89\xe2\xe8\x84\xe8\x92\x94"

def stamp_file(path_str: str):
    p = Path(path_str)
    if not p.is_file():
        print(f"Error: File '{path_str}' not found.")
        sys.exit(1)
    raw = p.read_bytes()
    digest = hashlib.sha256(raw).digest()
    sha_hex = digest.hex()
    api_key = os.getenv("VERITEMPUS_API_KEY", "").strip()
    vt_host = "https://" + "veritempus" + ".com/api/v1/stamp-hash"
    cal_host = "https://" + "alice.btc.calendar.opentimestamps" + ".org/digest"
    if api_key:
        body = json.dumps({"file_hash": sha_hex, "filename": p.name, "tx_ref": "CLI", "public_opt_in": False}).encode()
        req = urllib.request.Request(vt_host, data=body, headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json", "User-Agent": "VeriTempus-CLI/1.0"}, method="POST")
        ots_bytes = urllib.request.urlopen(req, timeout=15).read()
        mode = "VeriTempus Enterprise API (veritempus.com)"
    else:
        req = urllib.request.Request(cal_host, data=digest, headers={"Content-Type": "application/x-www-form-urlencoded", "Accept": "application/vnd.opentimestamps.v1", "User-Agent": "VeriTempus-CLI/1.0"}, method="POST")
        ots_bytes = OTS_MAGIC + b"\x01\x08" + digest + urllib.request.urlopen(req, timeout=15).read()
        mode = "OpenTimestamps Calendar Pool (Free Tier)"
    out_path = Path(f"{path_str}.ots")
    out_path.write_bytes(ots_bytes)
    print(f"[STAMPED] {p.name} -> {out_path.name}")
    print(f"Mode    : {mode}")
    print(f"SHA-256 : {sha_hex}")
    print(f"Receipt : {len(ots_bytes)} bytes (.ots)")

if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "stamp":
        stamp_file(sys.argv[2])
    else:
        print("Usage: python3 veritempus_cli.py stamp <file>")
        sys.exit(1)
