# RFC 3161 verification record for Extremal cubic forms, version 1

The timestamp covers the exact bytes of [RELEASE-MANIFEST.sha256](../RELEASE-MANIFEST.sha256). The manifest covers the English PDF, LaTeX source, README, chart check and expected results. It excludes this record and the evidence files to avoid a circular dependency.

| Field | Value |
|---|---|
| Time in UTC | 2026-12-27T02:49:08+00:00 |
| Time in UTC+08:00 | 2026-12-27T10:49:08+08:00 |
| Authority endpoint | http://timestamp.digicert.com |
| Policy | 2.16.840.1.114412.7.1 |
| Serial | 0xBB0E8FAE1C2E93B111B05A27A3B4E532 |
| Signed digest | SHA-256 |
| TSA signer | CN=DigiCert SHA256 RSA4096 Timestamp Responder 2026 1,O=DigiCert\, Inc.,C=US |
| Trusted root | CN=DigiCert Trusted Root G4,OU=www.digicert.com,O=DigiCert Inc,C=US |
| Root SHA-256 (DER) | 552f7bdcf1a7af9e6ce672017f4f12abf77240c78e761ac203d1d9d20ac89988 |

The response was granted. OpenSSL verified the time-stamp signature, the certificate chain to the root above, the query including its nonce, and the digest of the manifest itself. The root was selected from an independent local CA bundle. The TSA received a hash query only. The recorded time establishes existence of the digest by that time, subject to trust in the TSA.

## Files and checksums

| File | Bytes | SHA-256 |
|---|---:|---|
| README.md | 3179 | 3cb57d84da19b2771902bbe5fbb030d5d0cdeaf43bff966289c2513dbe37d7a7 |
| checks/fano_charts.py | 4413 | 49435477cb3d7f43d1f35104660a12e066039f94ac6e4271a4571e2819a4fc24 |
| checks/results.txt | 951 | b838ca1f091259e5682a4d246f14253fe75d0139435bfec04252abcb96fcfd47 |
| paper/pw-rigidity.pdf | 545192 | 3d13f3dbf0509ffe72937b40e6992a9663f0451201634c8e280405a05af7ca98 |
| paper/pw-rigidity.tex | 164642 | acc0667f5bf3ee7ffb97c8d1532a29aeaf525bd0d6bd09507ce9b88a9b655027 |
| RELEASE-MANIFEST.sha256 | 425 | 3d2a59e5f199054419e3f00d6a388b8c5e0930510a8418fa1db2f64a2e599caf |
| timestamp/manifest.tsq | 70 | 601462a6a68da85b197ca2d875cd4b01d2bedf35bd44c86cb490f9f1f309aa54 |
| timestamp/manifest.tsr | 6008 | 59c317fe410d10e5215c7da6c57249aa694a548624d424dcebc906c8554e70b6 |
| timestamp/verification-key.pem | 113 | 28d212144962fe9549bd2a7b248b80c969243956fd187829b8c8769816f7418f |
| timestamp/manifest.sig | 64 | b05d6a1653751bc4c2049d42b8e8b862cb09353ef7428d9ca6541128b546fb37 |

## Recheck from the rigidity directory

From the repository root, run `cd rigidity` first. Use a trusted CA bundle containing the root named above. Set the shell variable CA_FILE to its path. The commands below use OpenSSL 3 and GNU coreutils.

~~~sh
sha256sum -c RELEASE-MANIFEST.sha256
openssl ts -reply -in timestamp/manifest.tsr -text
openssl ts -verify -CAfile "$CA_FILE" -queryfile timestamp/manifest.tsq -in timestamp/manifest.tsr
openssl ts -verify -CAfile "$CA_FILE" -data RELEASE-MANIFEST.sha256 -in timestamp/manifest.tsr
openssl pkeyutl -verify -pubin -inkey timestamp/verification-key.pem -rawin -in RELEASE-MANIFEST.sha256 -sigfile timestamp/manifest.sig
~~~

The additional Ed25519 signature uses a one-time key generated for this version. It is an integrity check. The key has no certified link to a person or account. Neither signature constitutes mathematical review.
