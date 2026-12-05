# BearSSL build sources

`source.tar.gz` contains only the30 files used by the SWEET kernel:
public headers, private headers, portable AES, MD5, SHA-1, SHA-384/512,
their codecs and the original MIT license. No binaries are included.

Upstream: https://www.bearssl.org/git/BearSSL
Pinned commit: `7bea48e5e850ab4cafbe68d3765cdaba13a86d6f`.
Archive SHA256: `457afd5a2c030d1571fdcf192d46305d56c1e5c5fcfada118835efea9cf94daf`.

Recovered from the existing sources staged by the pinned Git fetch in earlier
successful builds. All30 files were compared byte-for-byte between the saved
v23 and v41-tested XNU trees. The build-only `inner.h` kernel include change
was reversed before archiving; staging reapplies that same change.

The archive is stored here because the upstream Git server returned repeated
HTTP502 failures. Builds verify its checksum and stage it locally, without
downloading BearSSL. Keep LICENSE.txt and source copyright notices intact.
