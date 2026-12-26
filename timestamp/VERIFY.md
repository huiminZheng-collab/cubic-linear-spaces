# RFC 3161 verification record

The timestamp covers the exact bytes of [RELEASE-MANIFEST.sha256](../RELEASE-MANIFEST.sha256). The manifest lists the article PDF, its LaTeX source, README and Git attributes. It excludes this record and the evidence files to avoid a circular dependency.

| Field | Value |
|---|---|
| Time in UTC | 2026-12-26T16:34:54+00:00 |
| Time in UTC+08:00 | 2026-12-27T00:34:54+08:00 |
| Authority endpoint | http://timestamp.digicert.com |
| Policy | 2.16.840.1.114412.7.1 |
| Serial | 0xCC258859A00004EF7DD3CBF990570F54 |
| Signed digest | SHA-256 |
| TSA signer | CN=DigiCert SHA256 RSA4096 Timestamp Responder 2026 1,O=DigiCert\, Inc.,C=US |
| Trusted root | CN=DigiCert Trusted Root G4,OU=www.digicert.com,O=DigiCert Inc,C=US |
| Root SHA-256 (DER) | 552f7bdcf1a7af9e6ce672017f4f12abf77240c78e761ac203d1d9d20ac89988 |

The response was granted. OpenSSL verified the time-stamp signature, the certificate chain to the root above, the query including its nonce, and the digest of the manifest itself. The root was selected from an independent local CA bundle. The TSA received a hash query only. The recorded time establishes existence of the digest by that time, subject to trust in the TSA.

## Files and checksums

| File | Bytes | SHA-256 |
|---|---:|---|
| .gitattributes | 61 | fd2f3b90e3c34e1bdf5c285fef070c6631ce8ba513e13b114ffcbd3bf001e3f7 |
| README.md | 2618 | e0304cfb97ec3b4c35a89fdca05a6d0da33d72191f1c5597d9352f0d06cf3d15 |
| paper/cubic.pdf | 444488 | 92d2be03cc6fa718c010da8df088145c871754434116b39eb3d9b7f3af3ffc1b |
| paper/cubic.tex | 81397 | 0c4f0bc706924b0224223985ef673486060f6c7e9f7c3f4c9b8a310186ee48f1 |
| RELEASE-MANIFEST.sha256 | 321 | 0d931a8d76c0dfab646ff6d38f9430297014187eaaf13a00a75c6e75592ce4cb |
| timestamp/manifest.tsq | 69 | 276b1f806116ae0f22f39b8211b4df35b843946dcccdddece7b4ee287a81c1d3 |
| timestamp/manifest.tsr | 6007 | c06d4687d596259e82223cd31132ed0160008f97336d0183afab73e763c120d0 |
| timestamp/verification-key.pem | 113 | c03c2057094e5ab709b690077d5ce0efdb0dd3da16a6b4c260aa77aabfe7ee0c |
| timestamp/manifest.sig | 64 | 8b5220f0a876ea34acadbcace3a83871813f3dfccd41821d4dd96f904805151f |

## Recheck from the repository root

Use a trusted CA bundle containing the root named above. Set the shell variable CA_FILE to its path. The commands below use OpenSSL 3 and GNU coreutils.

~~~sh
sha256sum -c RELEASE-MANIFEST.sha256
openssl ts -reply -in timestamp/manifest.tsr -text
openssl ts -verify -CAfile "$CA_FILE" -queryfile timestamp/manifest.tsq -in timestamp/manifest.tsr
openssl ts -verify -CAfile "$CA_FILE" -data RELEASE-MANIFEST.sha256 -in timestamp/manifest.tsr
openssl pkeyutl -verify -pubin -inkey timestamp/verification-key.pem -rawin -in RELEASE-MANIFEST.sha256 -sigfile timestamp/manifest.sig
~~~

The additional Ed25519 signature uses a one-time key generated for this version. It is an integrity check. The key has no certified link to a person or account. Neither signature constitutes mathematical review.
