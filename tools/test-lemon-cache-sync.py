"""Check actual cache-sync helper preserves physical addresses above4GiB."""
import argparse
from pathlib import Path
import re
import subprocess
import tempfile

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--xnu', type=Path, required=True)
tree = parser.parse_args().xnu
source = (tree/'osfmk/arm/pmap/pmap.c').read_text()
function = re.search(r'void\npmap_sync_page_attributes_phys\(.*?\n}', source, re.S).group()
test = r'''
#include <assert.h>
#include <stdint.h>
typedef uint32_t ppnum_t;
typedef uint64_t vm_offset_t;
#define PAGE_SHIFT 12
#define PAGE_SIZE 4096
#define TRUE 1
static uint64_t observed;
static void flush_dcache(vm_offset_t address, unsigned size, int physical)
{
    assert(size == 4096 && physical == 1);
    observed = address;
}
''' + function + r'''
int main(void)
{
    const uint64_t addresses[] = {
        0, 0x1000, 0x2dbf000, 0xfffff000, 0x100000000,
        0x102dbf000, 0x12fdff000, 0xffffff000
    };
    for (unsigned i = 0; i < sizeof(addresses)/sizeof(addresses[0]); i++) {
        ppnum_t page = (ppnum_t)(addresses[i] >> PAGE_SHIFT);
        pmap_sync_page_attributes_phys(page);
        assert(observed == addresses[i]);
    }
    /* Reproduce v42's truncation with the old32-bit shift. */
    volatile ppnum_t page = (ppnum_t)(UINT64_C(0x102dbf000) >> PAGE_SHIFT);
    assert((vm_offset_t)(page << PAGE_SHIFT) == 0x2dbf000);
    return 0;
}
'''
with tempfile.TemporaryDirectory() as temporary:
    root = Path(temporary)
    (root/'test.c').write_text(test)
    subprocess.run(['cc', '-std=c11', '-Wall', '-Wextra', '-Werror',
                    '-fsanitize=address,undefined', str(root/'test.c'), '-o', str(root/'test')], check=True)
    subprocess.run([str(root/'test')], check=True)
print('PASS: actual cache-sync helper preserves4KiB physical addresses across4GiB boundary; old v42 truncation reproduced; no hardware cache operation tested')
