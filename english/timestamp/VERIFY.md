# RFC 3161 verification record for English v1

The timestamp covers the exact bytes of [RELEASE-MANIFEST.sha256](../RELEASE-MANIFEST.sha256). The manifest lists the English PDF, its LaTeX source and its README. It excludes this record and the evidence files to avoid a circular dependency.

| Field | Value |
|---|---|
| Time in UTC | 2026-12-26T16:48:49+00:00 |
| Time in UTC+08:00 | 2026-12-27T00:48:49+08:00 |
| Authority endpoint | http://timestamp.digicert.com |
| Policy | 2.16.840.1.114412.7.1 |
| Serial | 0x06A7EF77DE888298CE6DCEDEAD6D9F1E |
| Signed digest | SHA-256 |
| TSA signer | CN=DigiCert SHA256 RSA4096 Timestamp Responder 2026 1,O=DigiCert\, Inc.,C=US |
| Trusted root | CN=DigiCert Trusted Root G4,OU=www.digicert.com,O=DigiCert Inc,C=US |
| Root SHA-256 (DER) | 552f7bdcf1a7af9e6ce672017f4f12abf77240c78e761ac203d1d9d20ac89988 |

The response was granted. OpenSSL verified the time-stamp signature, the certificate chain to the root above, the query including its nonce, and the digest of the manifest itself. The root was selected from an independent local CA bundle. The TSA received a hash query only. The recorded time establishes existence of the digest by that time, subject to trust in the TSA.

## Files and checksums

| File | Bytes | SHA-256 |
|---|---:|---|
| README.md | 2847 | f6dea94a3d7093634c11f71d8ac1e63b34788ab73375ecf8a42ab618927eb0fa |
| paper/cubic-en.pdf | 399311 | 769cd7bc7c598e036186f358b6d265c122281529309a0af21dc877eb9427fbd9 |
| paper/cubic-en.tex | 104269 | 55d545a6a111a6a566bd78b1df9454b7554ae4e351dbb09f893cb1820d8a759f |
| RELEASE-MANIFEST.sha256 | 246 | 11c585180c7d47cd63487373f7209cefbc5b19bce29dff8f7d627e6c6933c60c |
| timestamp/manifest.tsq | 69 | b50b99f75b60623f6740051a1809ed57e004fdaa21aa91242b523cb49d3bb15a |
| timestamp/manifest.tsr | 6006 | a512fc51acb845868ec33ffff35c62819215da33c3bd1663395f7616fda0c516 |
| timestamp/verification-key.pem | 113 | 2f489c4445659e4a7488f9a703bf59f7b7e2d1dcd357a6c0c41da63ec0d38047 |
| timestamp/manifest.sig | 64 | fc35d0b31127d21d512c2e54b95db58231a5aaf647aaecc1c7b58e5f77829c61 |

## Recheck from the english directory

From the repository root, run `cd english` first. Use a trusted CA bundle containing the root named above. Set the shell variable CA_FILE to its path. The commands below use OpenSSL 3 and GNU coreutils.

~~~sh
sha256sum -c RELEASE-MANIFEST.sha256
openssl ts -reply -in timestamp/manifest.tsr -text
openssl ts -verify -CAfile "$CA_FILE" -queryfile timestamp/manifest.tsq -in timestamp/manifest.tsr
openssl ts -verify -CAfile "$CA_FILE" -data RELEASE-MANIFEST.sha256 -in timestamp/manifest.tsr
openssl pkeyutl -verify -pubin -inkey timestamp/verification-key.pem -rawin -in RELEASE-MANIFEST.sha256 -sigfile timestamp/manifest.sig
~~~

The additional Ed25519 signature uses a one-time key generated for this version. It is an integrity check. The key has no certified link to a person or account. Neither signature constitutes mathematical review.
