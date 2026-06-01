"""Analyze SYSTEM.COMODORE structure and find CBM 8096 native I/O code."""

import struct

with open('pascal1.bin', 'rb') as f:
    p1 = f.read()

# SYSTEM.COMODORE is at offset 0, 15872 bytes
com = p1[:15872]

print(f"SYSTEM.COMODORE: {len(com)} bytes")
print()

# First bytes as header dump
print("=== Header (first 64 bytes) ===")
for i in range(0, 64, 16):
    hex_str = ' '.join(f'{com[i+j]:02x}' for j in range(16))
    print(f'{i:04x}: {hex_str}')

# Look for the name string
name_off = com.find(b'SYSTEM.COMODORE')
if name_off >= 0:
    print(f"\nName found at offset {name_off}: {com[name_off:name_off+16]}")

# The p-System codefile segment format:
# Offset 0-1: segment type/length
# Looking for the segment dictionary

# Check what the 6502 code looks like - search for common opcode sequences
# A p-System code file has segments with segtype, length, and then the actual code

print("\n=== Searching for CBM 8096 I/O addresses ===")
# $E8xx - PIA/ACIA (keyboard, RS-232, IEEE-488)
# $D0xx - VIC/video
# $D5xx - SID/sound
# $D8xx - CIA1
# $DCxx - CIA2
# $Fxxx - ROM routines

import re
addrs = {}
for addr_hi in [0xE8, 0xE8, 0xD0, 0xD5, 0xD8, 0xDC, 0xF0, 0xF1, 0xF2, 0xF3, 0xF4, 0xF5, 0xF6, 0xF7, 0xF8, 0xF9, 0xFA, 0xFB, 0xFC, 0xFD, 0xFE, 0xFF]:
    prefix = addr_hi.to_bytes(1, 'little')
    for i in range(len(com) - 2):
        # 6502 absolute addressing: opcode + lo + hi
        if com[i+2] == addr_hi and com[i] not in (0x4C, 0x20):  # skip JMP/JSR targets (usually code)
            pass
        # count absolute addr references
        addr = com[i] | (com[i+1] << 8)
        if 0xE800 <= addr <= 0xE8FF:
            # Find the instruction context
            ctx = com[max(0,i-3):i+3]
            addrs.setdefault(addr, 0)
            addrs[addr] += 1

# Show all $E8xx and $Dxxx addresses referenced
print("\n$E8xx references (PIA/ACIA/IEEE):")
for addr in sorted(addrs.keys()):
    if 0xE800 <= addr <= 0xE8FF and addrs[addr] >= 1:
        print(f"  ${addr:04x}: {addrs[addr]} references")

addrs_d = {}
for i in range(len(com) - 2):
    addr = com[i] | (com[i+1] << 8)
    if 0xD000 <= addr <= 0xDFFF:
        addrs_d.setdefault(addr, 0)
        addrs_d[addr] += 1

# Skip zero-page addresses ($D0xx would be at page $00 in ZP, unlikely)
addrs_d = {k: v for k, v in addrs_d.items() if v >= 2 and k >= 0xD000}

print("\n$Dxxx references (CIA/VIC/etc):")
for addr in sorted(addrs_d.keys()):
    print(f"  ${addr:04x}: {addrs_d[addr]} references")

addrs_f = {}
for i in range(len(com) - 2):
    addr = com[i] | (com[i+1] << 8)
    if 0xF000 <= addr <= 0xFFFF:
        addrs_f.setdefault(addr, 0)
        addrs_f[addr] += 1

# Filter for significant refs
addrs_f = {k: v for k, v in addrs_f.items() if v >= 1 and k >= 0xF000}

print("\n$Fxxx references (ROM routines):")
for addr in sorted(addrs_f.keys()):
    if addrs_f[addr] >= 1:
        print(f"  ${addr:04x}: {addrs_f[addr]} references")

# Look for 6502 native code segments
# The segment type for native code in p-System is typically:
# SegType 0 = p-code, 1 = 6502 native
# Look for the segment dictionary

print("\n=== Segment structure ===")
# Look for segment table (typically at start of codefile)
# p-System codefile: global dictionary then segment dictionary
# Each segment entry: 2 bytes offset + 2 bytes length + ...? 
# Actually the format varies by p-System version

# Let's look for what appears to be native code - look for SEI, CLI, etc.
# Find all occurrences of SEI (0x78), CLI (0x58), RTI (0x40)

native_markers = []
for i in range(len(com) - 1):
    if com[i] == 0x78 and com[i+1] != 0x78:  # SEI followed by non-SEI
        native_markers.append(i)
    elif com[i] == 0x58:  # CLI
        native_markers.append(i)
    elif com[i] == 0x40:  # RTI
        native_markers.append(i)
    elif com[i] == 0x00 and com[i+1] == 0x00 and i < len(com)-5:
        if com[i+2] == 0x00 and com[i+3] == 0x00:  # multiple zeros = data
            pass

# Remove duplicates and sort
native_markers = sorted(set(native_markers))
print(f"Found {len(native_markers)} native code markers")
print(f"First few: {native_markers[:20]}")

# Find the jump table for system entry points
# In the p-System, SYSTEM.COMODORE has a table of calls at known offsets
# Call table for p-System I/O calls (CHART, READ, WRITE, etc.)

print("\n=== Looking for procedure/call tables ===")
# The 6502 code typically has jump tables at known offsets
# Look for patterns like: JMP ($xxxx) or JMP xxxx sequences

# Find consecutive JMP instructions (jump table)
i = 0
while i < len(com) - 2:
    if com[i] == 0x4C:  # JMP
        j = i + 3
        count = 0
        while j < len(com) - 2 and com[j] == 0x4C:
            count += 1
            j += 3
        if count >= 5:
            print(f"Jump table at {i:04x} with {count+1} entries:")
            for k in range(count + 1):
                off = i + k * 3
                target = com[off+1] | (com[off+2] << 8)
                print(f"  [{k}] JMP ${target:04x}")
            print()
        if count >= 2:
            i = j
        else:
            i += 1
    else:
        i += 1

print("=== End of analysis ===")
