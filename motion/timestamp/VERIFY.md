# Verification of the first edition

The RFC 3161 timestamp covers the SHA-256 digest of [the manifest](../RELEASE-MANIFEST.sha256). It fixes the eight files listed there. The evidence and this report are outside the manifest to avoid circularity. The timestamp service received the imprint, without the files.

| Field | Value |
|---|---|
| Time UTC | 2026-12-28T00:48:16Z |
| Time UTC+08 | 2026-12-28T08:48:16+08:00 |
| TSA | http://timestamp.digicert.com |
| Policy OID | 2.16.840.1.114412.7.1 |
| Serial | 0x48961485848BCEF0823A793C9744BD9A |
| Root | CN=DigiCert Trusted Root G4,OU=www.digicert.com,O=DigiCert Inc,C=US |
| Root SHA-256 (DER) | 552f7bdcf1a7af9e6ce672017f4f12abf77240c78e761ac203d1d9d20ac89988 |
| Input SHA-256 | 79faf2f8ba24ba6c13be0bb4e0e9523f57e61aca6935b743ec3f1f03358afe39 |
| Query SHA-256 | 8cd7f449388d5593bdd08b7acd64f1ccb43739824a786f0464cbdc08d0398c13 |
| Reply SHA-256 | 4d13499a41b5bf7260ec9082043d4c17136dda74045e1404c84284c5d5d2788b |

The response was granted. The SHA-256 imprint of the manifest matched both the request and reply. OpenSSL verified the signed reply against the request and directly against the manifest, with a root selected from an independent trust bundle. The separate Ed25519 signature was checked with OpenSSL and Python cryptography. The one-time verification key has no public identity binding. The Git commit is unsigned.

## File sizes and SHA-256 digests

| Path | Bytes | SHA-256 |
|---|---:|---|
| checks/checks.py | 4500 | fa1c1b597c60896078b23d323b8151c323317e35a8a07bfe9f1b75fb1cb013b9 |
| checks/examples.py | 2201 | e091bd14a16247886d294d98aa1051c6c2c048cbaccb5aef5a8c75affc0f6692 |
| checks/results.txt | 1031 | 466ed698b0175d13b60f3f8074d53215b24f915f21fb0a9b8830daddbabd6fa8 |
| checks/widths.py | 1931 | 57e371b3a8316328d9c56660136a10af264be540e106be75726b304dc15a0788 |
| paper/moving-families.pdf | 322603 | fa0af037d0893065e96751f5423d67d6520698d7c6a7bb2ca789d2dad08468b8 |
| paper/moving-families.tex | 49257 | 8e4331c4c00a40d093eafe39b50c7f778cd22e87e9286ebc5486114ef07edb53 |
| paper/proof-supplement.pdf | 4073970 | 76c449987a62c8c4011cebc2ce65b78464fe2c2cbc0d3885f93b82bfda01b022 |
| README.md | 3703 | f01961df38342b078e36cd19deeb51909a16767669e0d2f9b191d1459cbb7cfc |
| RELEASE-MANIFEST.sha256 | 689 | 79faf2f8ba24ba6c13be0bb4e0e9523f57e61aca6935b743ec3f1f03358afe39 |
| timestamp/manifest.sig | 64 | e689681b66e329867fe328d779d4fd4912b35f6c263c732a07324497678bbff9 |
| timestamp/manifest.tsq | 70 | 8cd7f449388d5593bdd08b7acd64f1ccb43739824a786f0464cbdc08d0398c13 |
| timestamp/manifest.tsr | 6007 | 4d13499a41b5bf7260ec9082043d4c17136dda74045e1404c84284c5d5d2788b |
| timestamp/verification-key.pem | 113 | 6f539b61888246ff67c6f86f5b58d02c9462b44d2ace488cb6ecd74c6578291f |

## Offline verification

Run from the directory that contains RELEASE-MANIFEST.sha256 using GNU coreutils and OpenSSL 3. Set CA_FILE to an independently trusted PEM bundle containing the stated root.

~~~sh
sha256sum -c RELEASE-MANIFEST.sha256
openssl pkeyutl -verify -pubin -inkey timestamp/verification-key.pem -rawin -in RELEASE-MANIFEST.sha256 -sigfile timestamp/manifest.sig
openssl ts -reply -in timestamp/manifest.tsr -text
openssl ts -verify -CAfile "$CA_FILE" -queryfile timestamp/manifest.tsq -in timestamp/manifest.tsr
openssl ts -verify -CAfile "$CA_FILE" -data RELEASE-MANIFEST.sha256 -in timestamp/manifest.tsr
~~~

These checks support file integrity and existence by the recorded time. They do not establish authorship, priority, correctness or peer review.
