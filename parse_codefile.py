#!/usr/bin/env python3
"""Parse SYSTEM.COMODORE (p-System codefile) and generate da65 .info file.

Based on analysis:
- File is 15872 bytes ($3E00)
- Name "SYSTEM.COMODORE" at offset 9
- Native 6502 serial I/O driver at $021F-$02FF (PIA $E8xx registers)
- No JMP dispatch table in native code
- All $Dxxx references are p-code operands, not native code
"""

import struct

with open('/root/ai/ucsd-c128/pascal1.bin', 'rb') as f:
    p1 = f.read()

com = p1[:15872]

# Try to find the segment dictionary

# Format 1: IVA.1 codefile - dictionary at known offset
# Look for the segment count word
seg_count = struct.unpack_from('<H', com, 0)[0]
print(f"Word at offset 0: {seg_count} (${seg_count:04x})")

# Try word at offset 2
w2 = struct.unpack_from('<H', com, 2)[0]
print(f"Word at offset 2: {w2} (${w2:04x})")

# Try word at offset 4
w4 = struct.unpack_from('<H', com, 4)[0]
print(f"Word at offset 4: {w4} (${w4:04x})")

# The name starts at offset 9
name = com[9:24]
print(f"Name: {name.decode('ascii', errors='replace')}")

# Search for segment descriptors
# In some p-System formats, the segment dict is a sequence of:
#   segnum(1), segtype(1), addr(2), length(2) = 6 bytes per entry
# The dictionary starts at some offset and has a count at the start

print("\n=== Searching for segment directory ===")
# Look for clusters of valid 6-byte entries
for dict_offset in [0, 2, 6, 8, 24, 26]:
    count = struct.unpack_from('<H', com, dict_offset)[0]
    if 1 <= count <= 32:
        print(f"\nTrying dict at offset ${dict_offset:04x} with count={count}:")
        valid = True
        for i in range(count):
            off = dict_offset + 2 + i * 6
            if off + 6 > len(com):
                valid = False
                break
            segnum, segtype, addr, length = struct.unpack_from('<BBHH', com, off)
            if not (1 <= segnum <= 64 and segtype <= 3 and addr + length <= len(com)):
                valid = False
                break
            segtypes = {0: 'pcode', 1: 'native', 2: 'data', 3: '?'}
            print(f"  [{i}] seg#{segnum:2d} type={segtype}({segtypes.get(segtype,'?')}) "
                  f"addr=${addr:04x} len={length:5d} (${length:04x}) "
                  f"file=[${addr:04x}-${addr+length-1:04x}] "
                  f"end=${addr+length:04x}")
        if valid and count > 0:
            print(f"  -> VALID at offset ${dict_offset:04x}")

# Also search for directory at END of file (common in some formats)
print("\n=== Searching for segment directory near end of file ===")
# Last 256 bytes
tail = com[-256:]
# Look for patterns
for i in range(0, 240, 6):
    segnum, segtype, addr, length = struct.unpack_from('<BBHH', tail, i)
    if 1 <= segnum <= 64 and segtype <= 3 and addr + length <= len(com) and length > 0:
        print(f"  tail+${i:04x}: seg#{segnum:2d} type={segtype} addr=${addr:04x} len={length}")

# Check if there's a segment table referenced by the header
# Common in later p-Systems: offset 0 = link, offset 2 = seg dict offset
print("\n=== Parsing using structure at offset 0-7 ===")
# First word could be: offset to global dict
# Looking at typical UCSD p-System II/IV codefile format
# Format from "The UCSD p-System File System" (1982):
# Byte 0-1: Disk file link (usually 0 for codefile)
# Byte 2-3: Global dictionary offset  
# Or: File type + flags
print(f"Bytes 0-3: {' '.join(f'{b:02x}' for b in com[0:4])}")
print(f"Bytes 4-7: {' '.join(f'{b:02x}' for b in com[4:8])}")
print(f"Bytes 8-15: {' '.join(f'{b:02x}' for b in com[8:16])}")

# Try: offset 2 = fild id, offset 4 = seg list length
# From UCSD p-System II.0 Codefile format:
# seg_list_offset = word at offset 2
# seg_list_length = word at offset 4
# seg_list is an array of: ovl(1), unused(1), code_addr(2), code_len(2)
#  = 6 bytes per segment

seg_list_off = struct.unpack_from('<H', com, 2)[0]
seg_list_count = struct.unpack_from('<H', com, 4)[0]
print(f"\nTrying: seg_list at offset ${seg_list_off:04x}, {seg_list_count} entries")

if 0 < seg_list_off < len(com) and 1 <= seg_list_count <= 32:
    print(f"Entries at offset ${seg_list_off:04x}:")
    for i in range(seg_list_count):
        off = seg_list_off + i * 6
        if off + 6 > len(com): break
        ovl, unused, code_addr, code_len = struct.unpack_from('<BBHH', com, off)
        seg_types = {0: 'pcode', 1: 'native', 2: 'data'}
        stype = seg_types.get(unused & 0x03, '?')
        print(f"  [{i}] ovl={ovl} type={unused & 0x03}({stype}) "
              f"addr=${code_addr:04x} len={code_len} " 
              f"file=[${code_addr:04x}-${code_addr+code_len-1:04x}]")
        if code_addr + code_len > len(com):
            print(f"       *** BEYOND FILE END! ***")

# Try finding an offset table by looking for addresses that point back to file
print("\n=== Looking for address tables (p-System segment dict) ===")
# In some formats, the segment table is a list of:
# seg_num(2), version(1), kind(1), code_addr(2), code_len(2)
# Or similar 8-byte entries

for i in range(0, 256):
    if i + 8 > len(com): break
    # Try offset table at offset i
    # Check if values look like segment descriptors
    pass

# Better approach: look for the pattern where offsets in the first few words
# point to valid locations in the file
print("\n=== First 24 bytes as potential pointer table ===")
for i in range(0, 24, 2):
    val = struct.unpack_from('<H', com, i)[0]
    if val < len(com):
        # Check if this offset has more segment descriptors
        pass

# Check if the word at offset 2 is the start of code (right after header)
print(f"\n=== Code after header ===")
# The name is 15 bytes starting at offset 9
# After name: native code starts
name_end = 9 + 15  # 24
print(f"Name ends at offset ${name_end:04x}")
print(f"First 4 bytes after name: {' '.join(f'{b:02x}' for b in com[name_end:name_end+8])}")

# This is the native 6502 init code we found earlier
# The segment directory might be after the init code
# or at a fixed location

# Look for segment directory by scanning for the byte pattern 01 00 (segnum=1, type=pcode)
print("\n=== Scanning for segment directory (segnum range) ===")
for i in range(0, len(com) - 12, 2):
    # Check if we have multiple consecutive valid entries
    valid_entries = 0
    for j in range(8):
        off = i + j * 6
        if off + 6 > len(com): break
        segnum, segtype, addr, length = struct.unpack_from('<BBHH', com, off)
        if (1 <= segnum <= 32 and segtype <= 3 and 
            0 < addr < len(com) and 32 <= length <= 8000 and
            addr + length <= len(com)):
            valid_entries += 1
        else:
            break
    if valid_entries >= 4:
        segtypes = {0: 'pcode', 1: 'native', 2: 'data', 3: '?'}
        print(f"  Segment table at ${i:04x} ({valid_entries} entries):")
        for j in range(valid_entries):
            off = i + j * 6
            segnum, segtype, addr, length = struct.unpack_from('<BBHH', com, off)
            print(f"    [{j}] seg#{segnum:2d} type={segtype}({segtypes.get(segtype,'?')}) "
                  f"addr=${addr:04x} len={length:5d} (${length:04x})")
        print()

print("=== End of analysis ===")
