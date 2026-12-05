#!/bin/bash
# Pinned, portable constant-time AES for the SWEET legacy CBC/ECB API.
set -euo pipefail
[[ "${MACHINE_CONFIG:-}" == SWEET ]] || exit 0
[[ -f libkern/crypto/corecrypto_aes.c ]] || exit 1
bearssl_sha=7bea48e5e850ab4cafbe68d3765cdaba13a86d6f
bearssl_archive="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/bearssl/source.tar.gz"
python3 - "$bearssl_archive" <<'PY'
from pathlib import Path
import hashlib
import sys
import tarfile

source = Path(sys.argv[1])
if hashlib.sha256(source.read_bytes()).hexdigest() != '457afd5a2c030d1571fdcf192d46305d56c1e5c5fcfada118835efea9cf94daf':
    raise SystemExit('BearSSL source archive checksum mismatch')
target = Path('libkern/crypto/sweet_bearssl')
if target.exists():
    raise SystemExit(f'refusing to overwrite existing AES source: {target}')
with tarfile.open(source, 'r:gz') as archive:
    archive.extractall(target, filter='data')
# XNU exports machine/limits.h instead of the userspace limits.h.
header = target / 'src/inner.h'
text = header.read_text()
assert text.count('#include <limits.h>') == 1
header.write_text(text.replace('#include <limits.h>',
    '#if defined(KERNEL)\n#include <machine/limits.h>\n'
    '#else\n#include <limits.h>\n#endif'))
PY
echo "Staged BearSSL portable AES, MD5, SHA-1 and SHA-384/512 ($bearssl_sha) for SWEET"
