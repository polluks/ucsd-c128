"""Deep analysis of SYSTEM.COMODORE native 6502 code structure."""

with open('pascal1.bin', 'rb') as f:
    p1 = f.read()

com = p1[:15872]

# The p-System codefile has segments. Let's find the segment table.
# In IVA.1 p-System (p-code interpreter), the file is organized as:
# - Global dictionary (at start)
# - Segment dictionary (array of segment descriptors)
# - Code segments (both p-code and native 6502)
#
# Each segment descriptor typically has: offset (word), length (word), segtype, segnum

print("=== Segment table search ===")
# Look for the segment directory. In SYSTEM.COMODORE, the first bytes are:
# 26 0f = ? (length 0x0F26 = 3878?)
# 4c a3 63 03 = LDA $0363? (native code?)
# 4f 01 = ?
# 0f + name

# The p-System IVA.1 segment directory format:
# At a fixed offset (often 2 or after the name), there's a table
# Each entry: seg_num (1 byte), seg_type (1 byte), addr (2 bytes), length (2 bytes)

# Let's scan for the segment directory
# In IVA.1, segtype 0 = pcode, segtype 1 = native, segtype 2 = data

# After the name string "SYSTEM.COMODORE" at offset 9 (0x09)
# Name is padded to 16 bytes? Let's look after offset 25 (9 + 16)
print("\nBytes at name end (offset 24+):")
for i in range(24, 80, 16):
    hex_str = ' '.join(f'{com[i+j]:02x}' for j in range(16))
    print(f'{i:04x}: {hex_str}')

# Skip header and look for 6502 code
print("\n=== Looking for segment boundaries ===")

# In the p-System, segments are separated by segment descriptors.
# A segment descriptor usually has a pattern like:
# segnum_segtype_offset_lo_offset_hi_len_lo_len_hi

# Let's find the first segment descriptor after the header.
# Scan for small values that could be segment numbers.
# segnum is typically 1-16, segtype is 0-3

# Look for: 01 00 (seg 1, type pcode) or 01 01 (seg 1, type native)
for i in range(0, 256):
    if i + 6 < len(com):
        typ = com[i+1] & 0x03 if len(com) > i+1 else 0
        if typ <= 3:
            seg_num = com[i]
            if 1 <= seg_num <= 32:
                off = com[i+2] | (com[i+3] << 8)
                length = com[i+4] | (com[i+5] << 8)
                if 0 < off < len(com) and 0 < length < len(com) - off and off + length <= len(com):
                    pass  # too many false positives

# Let's look for the actual segment dictionary format
# In the UCSD p-System IVA.1, the global dictionary starts at offset 2
# The segment directory is pointed to by the global dictionary

# Let's look at what's at offset 2
print("\nWord at offset 2:", f"${com[2] | (com[3] << 8):04x}", f"({com[2] | (com[3] << 8)})")
print("Word at offset 4:", f"${com[4] | (com[5] << 8):04x}", f"({com[4] | (com[5] << 8)})")

# Let's analyze header more carefully
# 26 0f = 0x0F26 = 3878 - this could be the total code size?
# 4c a3 = JMP $A34C? (if native code)
# 63 03 = ?
# 4f 01 = BNE $014F? (6502)
# 0f = ?

# The name starts at offset 9, is 15 bytes ("SYSTEM.COMODORE") + padding
# After name: a5 a1 85 a7 a5 a2 ... (looks like 6502 code)

# Let's check from offset 24 (after 15-byte name + 1 byte padding)
print("\n=== Analyzing native code region (offset 24-255) ===")
for i in range(0, 160, 16):
    hex_str = ' '.join(f'{com[i+24+j]:02x}' for j in range(16))
    print(f'{i+24:04x}: {hex_str}')

# Let's look for the native entry point table
# The p-System calls I/O routines through a vector table
# Each vector is a JMP or JSR to the actual native code
# Look for entry points referenced by the segment directory

print("\n=== Looking for segment directory ===")
# Try to find the segment table by looking for small segment numbers
# followed by segtype, then address, then length
# Format guess: segnum(1) segtype(1) addr(2) length(2) = 6 bytes per entry

segments = []
for i in range(len(com) - 6):
    b0, b1, b2, b3, b4, b5 = com[i:i+6]
    seg_num = b0
    seg_type = b1
    if 1 <= seg_num <= 64 and seg_type <= 3:
        addr = b2 | (b3 << 8)
        length = b4 | (b5 << 8)
        if addr + length <= len(com) and length > 0 and 100 <= length <= 10000:
            segments.append((i, seg_num, seg_type, addr, length))

if segments:
    # Find clusters
    from collections import defaultdict
    by_off = defaultdict(list)
    for s in segments:
        by_off[s[0] // 16].append(s)
    
    # Show clusters with multiple segment entries
    for o, segs in sorted(by_off.items()):
        if len(segs) >= 3:
            print(f"\nAt offset ~{o*16}:")
            for s in segs:
                print(f"  off={s[0]:04x} seg#{s[1]:2d} type={s[2]} addr=${s[3]:04x} len={s[4]}")

# Also look for consecutive segment descriptors
print("\n=== Sequential segment descriptors ===")
for i in range(len(com) - 12):
    hits = 0
    for j in range(5):
        off = i + j * 6
        if off + 6 > len(com): break
        b0, b1, b2, b3, b4, b5 = com[off:off+6]
        if 1 <= b0 <= 64 and b1 <= 3 and 0 < b2 | (b3 << 8) < len(com) and 0 < b4 | (b5 << 8) < 10000:
            hits += 1
    if hits >= 5:
        print(f"Segment table candidate at {i:04x}:")
        for j in range(hits):
            off = i + j * 6
            b0, b1, b2, b3, b4, b5 = com[off:off+6]
            addr = b2 | (b3 << 8)
            length = b4 | (b5 << 8)
            segtype_name = ['pcode', 'native', 'data', '?'][b1 if b1 <= 2 else 3]
            print(f"  [{j}] seg#{b0} type={b1}({segtype_name}) addr=${addr:04x} len={length} (end=${addr+length:04x})")
        print()
        break

# Let's also look for what might be native code segments
# Native code segments typically start with a standard prologue
# Common prologue: save registers, set up stack frame
print("\n=== Native code entry points (looking for segment start patterns) ===")
# In p-System IVA.1, native code segment starts with:
# SEGPROC = $C9 $xx $yy or similar?

# Let's look at "4C" (JMP) patterns that might be dispatch table entries
print("\n=== Dispatch table search (consecutive JMP/JSR instructions) ===")
i = 0
tables_found = 0
while i < len(com) - 6:
    if com[i] == 0x4C:  # JMP absolute
        n = 1
        while i + n * 3 < len(com) - 2 and com[i + n*3] == 0x4C:
            n += 1
        if n >= 8:
            print(f"\nJMP table at ${i:04x} ({n} entries):")
            for k in range(n):
                target = com[i+k*3+1] | (com[i+k*3+2] << 8)
                # Show some context bytes at target
                if target + 4 <= len(com):
                    ctx = ' '.join(f'{com[target+j]:02x}' for j in range(8))
                    print(f"  [{k:2d}] JMP ${target:04x}  ; {ctx}")
            tables_found += 1
            i += n * 3
            continue
    i += 1

if not tables_found:
    print("(none found)")

# Also look for 6502 native segments by their p-System segment header
# A native segment has a 6-byte header, then the code
# The header for a proc/program in IVA.1:
# segnum(1), segtype=1(1), addr(2), length(2)

print("\n=== Looking for native 6502 code via segment type markers ===")
# Native segments: look for sequences that start with a segment number
# followed by type=1 (native), then addr, then len
for i in range(len(com) - 8):
    if com[i+1] == 1:  # possible segtype = native
        seg_num = com[i]
        if 1 <= seg_num <= 64:
            addr = com[i+2] | (com[i+3] << 8)
            length = com[i+4] | (com[i+5] << 8)
            if addr + length <= len(com) and length >= 20:
                print(f"  Possibly at {i:04x}: seg#{seg_num} native addr=${addr:04x} len={length}")
                break  # just show first

print("\n=== Done ===")
