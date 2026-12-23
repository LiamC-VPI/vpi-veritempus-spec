# VeriTempus: Zero-Knowledge Bitcoin OpenTimestamps (.ots) & SHA-256 Spec

- **Live Zero-Knowledge Notary:** https://veritempus.com
- **500-Year Physical Archival Companion:** https://coldprint.vpihive.com

Files are hashed locally in-browser via WebCrypto `SHA-256` and anchored onto Bitcoin via decentralized OpenTimestamps (`.ots`) calendar pools.

---

### Quick Verification & CLI Usage

```bash
git clone https://github.com/LiamC-VPI/vpi-veritempus-spec.git
cd vpi-veritempus-spec
python3 verify_ots.py sample_record.txt sample_record.txt.ots
```

### Stamp Any Local File (Zero File Upload — Only 64-Char SHA-256 Leaves Your Machine)

```bash
# Free OpenTimestamps calendar anchoring:
python3 veritempus_cli.py stamp sample_record.txt

# Or with your VeriTempus API key (veritempus.com):
export VERITEMPUS_API_KEY="vt_your_api_key"
python3 veritempus_cli.py stamp sample_record.txt
```

## VPI Sovereign Ecosystem

| Service | Live Endpoint | Focus |
| :--- | :--- | :--- |
| **VPI Going Dark** | [dark.vpihive.com](https://dark.vpihive.com) | Zero-disk `POSIX mlock()` RAM secret vault & `.ots` Proof-of-Burn |
| **VeriTempus** | [veritempus.com](https://veritempus.com) | Zero-knowledge `SHA-256` & Bitcoin OpenTimestamps notary |
| **VPI ColdPrint** | [coldprint.vpihive.com](https://coldprint.vpihive.com) | 500-year `QR-H + ECC20` analog-digital archival studio |
| **VPI Legacy Vault** | [legacy.vpihive.com](https://legacy.vpihive.com) | Scottish Confirmation, executor duties & UK Letters of Wishes |
| **VPi Solutions** | [vpi.vpihive.com](https://vpi.vpihive.com) | Pre-flight AI security guard & startup code audits |
| **Threshold Walker** | [thresholdwalker.org](https://thresholdwalker.org) | Sovereign Sentinel, Highland orbital telemetry & 11-volume forensic ledger |
