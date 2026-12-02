# Archive transfer copies — STA 431 Midterm II

Send all 16 `.8xp` files from `calculator_files` using TI Connect CE. These copies
request **Archive** storage; verify that TI Connect CE displays Archive for every
file before sending. Run **PRGM > STAM2 > ENTER** afterward on CE OS 5.3 or later.

Source: `/Users/ibrahimshahid/Documents/Github/ti_84_stats_app/ti_84_stats_app/STA431_TI84_App/output/STA431_Midterm_II_Calculator_Package/calculator_files`

These are transfer-preparation copies only. The validated package was not changed.
Using tivars 1.1.1, each existing variable entry was loaded and its `archive()` API
was called. The existing variable-entry archive byte changes from `0x00` to `0x80`
(file offset 69 / hexadecimal 0x45, zero-based), and the final two-byte file
checksum is recalculated. Each variable name, version, and **entire token payload**
was verified byte-for-byte against its validated source. All 16 output file
checksums were independently verified. Program logic and its 294-check validation
report remain unchanged. Temporary execution RAM is still needed.

The machine-readable `TRANSFER_VERIFICATION.json` records full source/destination
paths, versions, changed offsets, and token-payload hashes.

| Program / file | Original SHA-256 | Archive-copy SHA-256 |
|---|---|---|
| M2CDF.8xp | `3fd62a35728761f8da6bbbd3238ceb478070812976d82c39e9feb240a6251a2b` | `5f7db3831ebbe2980efe921fd88469a8ef09b28c2585ee013f99977e458f91c3` |
| M2CONT.8xp | `82e8238326b48f580ecd696f7002a1bbdf1f9a28565644033ed0b6e3c3c68666` | `efc6226f5d652af9ac66f51e9ceb9683f34c4b0c76bb38aabc39fd2929aaaaae` |
| M2COV.8xp | `cb3784194deb291feeeed7c1571b5798dcbb4830779e5db0767bb8e0d2e1f534` | `b826ad7d70b2915d93db867d200597d20938a65a88338e47b24f5f32f9a07810` |
| M2DISC.8xp | `9b7eeb1da7efb23e77fb3322e45ad0a3362b940cd280d3ae1502da41f01d031a` | `73a2acd0adc070b9773889b500d34e0765888a1c729d800066c2a13f25281459` |
| M2ENC.8xp | `c200d7cfa78d5fb4a98f8082fca28eac0e531e1d995535a339027e17e14051c6` | `1a3df724f2bcb2dd21a3933c7d6ec4b0299b7a84f79b38318a9cf953ba7528e2` |
| M2EXAM.8xp | `ffb22399aad68af71af8449153f96476ad7ca445305498f13b4be56a7be642df` | `9515aa6c1e759d88ef7f09f582e668df480d76474b3d58999a4a1b24bb72610a` |
| M2FMT.8xp | `199dcf41ac0d23d3626c80429f5eb8fa2661570594008465e759dcf38d2e7f0a` | `a5fe9ff1d99976c3bd55d5658bee039e26b744a34d275ae11ad76db6f692bad9` |
| M2GL.8xp | `f332f607b7c933989533c2ae304062803895c13dcdc6e8d509480040debe4c3f` | `cfdb714cbd9c27eb53b2a8c2a5e284507e3807aeac51eb1de5e6998ce5a289e7` |
| M2HW.8xp | `dc7a33090ea617caea9173cfb759fd230cd15e6e8146337ef7c473a98d8b1a1e` | `53ac909c45bb1b2da8dce96bd6d361e6c471e2f0804ceea40d6cee18a6da77c7` |
| M2JAN.8xp | `7996279bb0e17b1f9006681551887a7bfda02188fa2a2cc909c14b897f6fc597` | `ce42599c7a10eb24f4270bb7e488fb25dce6218dcbf2a16cc1ec7a859c9fc1ad` |
| M2JNT.8xp | `9d6c8e76e05235c0d6e9cd4ab84048f719047b4f00c5beff854d8d4c60e0ed49` | `6bc0ef60de5602400c4fb942cd61246c1af2915f30037462b08385388368ad37` |
| M2MGF.8xp | `90dee3b8fb9c42bf017096dc8d62a2fb9070a9d070c0ce8bb546e06f627dad2a` | `febaf684d9de78ddc25050cd7a8a54f5e9019eaf4c7c0dd211ebc0176e3596c8` |
| M2PLY.8xp | `894d059b3c53d1cfcf6a798549876e35dbb3e1c64aa025b8b0a6fc4e612f559c` | `4ff41708453ecf88ccb820c4dc26324c33d3fd22ae1ab573b9afc962e24e2625` |
| M2RUN.8xp | `4d7b7db0ac42a30e88faa3eb5162088d047710053430fa96548647d2e6c80d83` | `47177ca9e674957818dc30fa380ad7d9311bc6e05ee1f925bfbd4e6cde9794d3` |
| M2SLICE.8xp | `c490cbe659e274852c7dddd10207192ccf2061528c5fa8a2ddab2f4413a29fac` | `4b44a1ccb978c00d52da760257d72714c61fb8dbeb583fa034825e00b5e7f114` |
| STAM2.8xp | `23d8473b7cec4c2e431b334d543bb3adac8f06cfe80d5c230d7a727102b2031b` | `e26751654983008576fb476a7fe2305078092a628f6eb68eaaefb364d2f8f28b` |
