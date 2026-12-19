"""Check the compiled nabu firmware against the DBKP Sm8150 loader contract."""

import lzma
import struct
import sys
from pathlib import Path


fd = Path(sys.argv[1]).read_bytes()
base, size = 0x9FC00000, 0x300000
if len(fd) != size:
    raise SystemExit(f"DBKP expects {size:#x} bytes, got {len(fd):#x}")

# First FFS file: SEC core, executed in place by DBKP.
ffs = int.from_bytes(fd[0x30:0x32], "little")
end = ffs + int.from_bytes(fd[ffs + 20:ffs + 23], "little")
sec = fd[ffs:end]
te = sec.find(b"VZ\x64\xaa")
if te < 0 or struct.unpack_from("<Q", sec, te + 16)[0] != base:
    raise SystemExit(f"SEC must be linked for DBKP StackBase={base:#x}")

# Second FFS file: GUID-defined LZMA section containing the DXE volume.
section = ((end + 7) & ~7) + 24
length = int.from_bytes(fd[section:section + 3], "little")
offset = int.from_bytes(fd[section + 20:section + 22], "little")
dxe = lzma.decompress(fd[section + offset:section + length], format=lzma.FORMAT_ALONE)

for region, address, length in [
    (b"UEFI FD", base, size),
    (b"UEFI Stack", 0x9FF90000, 0x40000),
    (b"PStore", 0x17FE00000, 0x200000),
]:
    descriptor = struct.pack("<32sQQ", region, address, length)
    for name, volume in [("SEC", sec), ("DXE", dxe)]:
        if descriptor not in volume:
            raise SystemExit(f"{name}: missing {region.decode()} at {address:#x}, size {length:#x}")
