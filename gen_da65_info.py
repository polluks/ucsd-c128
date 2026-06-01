#!/usr/bin/env python3
"""Auto-detect native 6502 code regions in SYSTEM.COMODORE and generate da65 .info.

Strategy:
1. Find all SEI (0x78), CLI (0x58), RTI (0x40) markers - definite native code indicators
2. For each marker, trace backward to find function start (RTS/RTL at 0x60, or prior JMP target)
3. Walk forward to find function end (next RTS)
4. Merge overlapping regions
5. Also include serial I/O driver (file $021F-$02FF) since we already know it's native code
6. Mark everything else as ByteTable
"""

with open('/root/ai/ucsd-c128/SYSTEM.COMODORE', 'rb') as f:
    com = f.read()

BASE = 0x6009
end_addr = BASE + len(com)

def find_function_start(data, start, max_back=200):
    """Walk backward from 'start' to find function start (RTS or label boundary)."""
    i = start
    while i > 0 and (start - i) < max_back:
        i -= 1
        if data[i] == 0x60:  # RTS marks end of previous function
            return i + 1
        # JMP (0x4C) with absolute address could be a branch to a new function
        if data[i] == 0x4C and i + 2 < len(data):
            return i  # JMP table entry
    return max(0, start - 50)  # fallback: 50 bytes back

def find_function_end(data, start, max_forward=500):
    """Walk forward from 'start' to find RTS (function end)."""
    i = start
    while i < len(data) and (i - start) < max_forward:
        if data[i] == 0x60:  # RTS = function end
            return i
        i += 1
    return min(len(data) - 1, start + max_forward)

# Native code markers
markers = [0x78, 0x58, 0x40]  # SEI, CLI, RTI
native_regions = []

# First, add the known serial I/O driver
native_regions.append((0x021F, 0x02FF))

# Find all marker positions
for m in markers:
    i = 0x0024  # skip header
    while i < len(com):
        if com[i] == m:
            # Check context: is this really code? (look for valid 6502 bytes nearby)
            start = find_function_start(com, i)
            end = find_function_end(com, start)
            native_regions.append((start, end))
            i = end + 1
            continue
        i += 1

# Merge overlapping/adjacent regions
native_regions.sort()
merged = []
for r in native_regions:
    if merged and r[0] <= merged[-1][1] + 10:  # within 10 bytes = merge
        merged[-1] = (merged[-1][0], max(merged[-1][1], r[1]))
    else:
        merged.append(r)

print(f"Found {len(merged)} native code regions:")
for s, e in merged:
    mem_s = BASE + s
    mem_e = BASE + e
    print(f"  file \${s:04X}-\${e:04X} ({e-s+1:4d} bytes)  mem \${mem_s:04X}-\${mem_e:04X}")

# Now generate the info file
lines = []
L = lambda s: lines.append(s)

L("# da65 info file for SYSTEM.COMODORE (auto-detected native code regions)")
L("# Base: ${:04X}  Size: {} bytes  Native regions: {}".format(BASE, len(com), len(merged)))
L("")
L("GLOBAL {")
L("    STARTADDR       ${:04X};".format(BASE))
L("    PAGELENGTH      0;")
L('    CPU             "6502";')
L("};")
L("")
L("SEGMENT {")
L("    START   ${:04X};".format(BASE))
L("    END     ${:04X};".format(end_addr))
L('    NAME    "comodore";')
L("};")
L("")

# Header as ByteTable
L("# File header (codefile metadata)")
L("RANGE {{ START ${:04X}; END ${:04X}; TYPE ByteTable; }};".format(BASE, BASE + 0x0023))
L("")

# Each native region as Code
for i, (s, e) in enumerate(merged):
    L("# Native code region {} (file ${:04X}-${:04X})".format(i, s, e))
    L("RANGE {{ START ${:04X}; END ${:04X}; TYPE Code; }};".format(BASE + s, BASE + e))
    L("")

# Everything else as ByteTable
# We need to fill gaps between merged regions
prev_end = 0x0024  # after header
for s, e in merged:
    if s > prev_end:
        L("# Data/p-code (file ${:04X}-${:04X})".format(prev_end, s - 1))
        L("RANGE {{ START ${:04X}; END ${:04X}; TYPE ByteTable; }};".format(BASE + prev_end, BASE + s - 1))
        L("")
    prev_end = max(prev_end, e + 1)

# Final gap to end of file
if prev_end < len(com):
    L("# Data/p-code (file ${:04X}-${:04X})".format(prev_end, len(com) - 1))
    L("RANGE {{ START ${:04X}; END ${:04X}; TYPE ByteTable; }};".format(BASE + prev_end, end_addr - 1))
    L("")

# Function labels
funcs = [
    (0x0024, "init_segptr_setup"), (0x00A0, "init_copy_global"),
    (0x0122, "func_0122"), (0x01B3, "func_01B3"),
    (0x021F, "ser_output"), (0x0257, "ser_input_bit"),
    (0x028F, "ser_control"), (0x02BF, "ser_input"), (0x02F6, "ser_close"),
]
L("# Function entry points")
for fs, name in funcs:
    L('LABEL {{ NAME "{}"; ADDR ${:04X}; }};'.format(name, BASE + fs))
L("")

# I/O labels
io_labels = [
    (0xE810, "PIA_DDRA"), (0xE811, "PIA_PRA"), (0xE820, "VIA1_PRA"),
    (0xE821, "VIA1_PRB"), (0xE822, "VIA1_DDRA"), (0xE823, "VIA1_DDRB"),
    (0xE837, "VIA1_ACR"), (0xE840, "PIA_DATA"), (0xE845, "VIA2_PRB"),
    (0xE84D, "VIA2_PCR"), (0xE8F0, "VIA2_DDRA"),
]
L("# CBM 8096 I/O registers")
for a, n in io_labels:
    L('LABEL {{ NAME "{}"; ADDR ${:04X}; }};'.format(n, a))
L("")

# C128 KERNAL labels
kernal_labels = [
    (0xFFDE, "KRN_ACPTR"), (0xFFE1, "KRN_CIOUT"), (0xFFE4, "KRN_UNLSN"),
    (0xFFE7, "KRN_UNTLK"), (0xFFEA, "KRN_LISTN"), (0xFFED, "KRN_TALK"),
    (0xFFDB, "KRN_SETTMO"), (0xFFB7, "KRN_READST"), (0xFFD2, "KRN_CHROUT"),
    (0xFFCF, "KRN_CHRIN"), (0xFF9F, "KRN_SCNKEY"), (0xFFF0, "KRN_PLOT"),
]
L("# C128 KERNAL routines")
for a, n in kernal_labels:
    L('LABEL {{ NAME "{}"; ADDR ${:04X}; }};'.format(n, a))
L("")

# Zero-page labels
zp_labels = [
    (0x0A, "zp_0A"), (0x0B, "zp_0B"), (0x13, "zp_13"), (0x14, "zp_14"),
    (0x15, "zp_15"), (0x31, "zp_31"), (0x32, "zp_32"), (0x37, "zp_37"),
    (0x38, "zp_38"), (0x39, "zp_39"), (0x3A, "zp_3A"), (0x3D, "zp_3D"),
    (0x3E, "zp_3E"), (0xA1, "zp_a1"), (0xA2, "zp_a2"), (0xA3, "zp_a3"),
    (0xA4, "zp_a4"), (0xA5, "zp_a5"), (0xA6, "zp_a6"), (0xA7, "zp_a7"),
    (0xA8, "zp_a8"),
]
L("# Zero-page variables")
for a, n in zp_labels:
    L('LABEL {{ NAME "{}"; ADDR ${:04X}; }};'.format(n, a))
L("")

with open('/root/ai/ucsd-c128/comodore.info', 'w') as f:
    f.write('\n'.join(lines) + '\n')

print(f"\nGenerated comodore.info with {len(merged)} native code regions")
