#!/usr/bin/env python3
"""Build a bootable C128 p-System D64 from UTIL-D1 D80 segments."""

import struct

D80_PATH = "/root/ai/ucsd-c128/UTIL-D1.D80"
D64_PATH = "/root/ai/ucsd-c128/UCSD-PASCAL.D64"

# ── D80 REL extraction ────────────────────────────────────────────────
D80_SPT = {}
# 8050 zone recording: 77 tracks
# This layout produces exactly 2083 sectors = 533248 bytes
for t in range(1, 78):
    if t <= 39:     D80_SPT[t] = 29
    elif t <= 53:   D80_SPT[t] = 27
    elif t <= 64:   D80_SPT[t] = 25
    else:           D80_SPT[t] = 23

def d80_off(t, s):
    return sum(D80_SPT[i] for i in range(1, t)) * 256 + s * 256

def extract_rel(img, side_t, side_s):
    """Extract REL file data via side-sector chain."""
    data_blocks = []
    t, s = side_t, side_s
    seen = set()
    while t != 0 and (t, s) not in seen:
        seen.add((t, s))
        off = d80_off(t, s)
        block = img[off:off+256]
        t, s = block[0], block[1]
        for j in range(16, 256, 2):
            dt, ds = block[j], block[j+1]
            if dt == 0 and ds == 0:
                break
            data_blocks.append((dt, ds))
    data = bytearray()
    for t, s in data_blocks:
        off = d80_off(t, s)
        data.extend(img[off+2:off+256])  # strip T/S link, keep 254 data bytes
    return bytes(data)

# ── D64 geometry (1541) ───────────────────────────────────────────────
D64_SPT = {}
for t in range(1, 36):
    if t <= 17:     D64_SPT[t] = 21
    elif t <= 24:   D64_SPT[t] = 19
    elif t <= 30:   D64_SPT[t] = 18
    else:           D64_SPT[t] = 17
D64_SIZE = sum(D64_SPT[t] for t in range(1, 36)) * 256

def d64_off(t, s):
    off = 0
    for trk in range(1, t):
        off += D64_SPT[trk] * 256
    off += s * 256
    return off

def write_sec(img, t, s, data):
    off = d64_off(t, s)
    img[off:off+256] = data[:256].ljust(256, b'\x00')

def read_sec(img, t, s):
    off = d64_off(t, s)
    return bytearray(img[off:off+256])

def make_petscii(s, length=16):
    res = bytearray()
    for c in s.upper():
        if 'A' <= c <= 'Z':
            res.append(0xC1 + (ord(c) - ord('A')))
        elif '0' <= c <= '9':
            res.append(0xB0 + (ord(c) - ord('0')))
        else:
            res.append(0x2E if c == '.' else 0x2D if c == '-' else 0xA0)
    while len(res) < length:
        res.append(0xA0)
    return bytes(res[:length])

# ── BAM ───────────────────────────────────────────────────────────────
def bam_init():
    bam = bytearray(256)
    bam[0] = 18; bam[1] = 1   # first dir sector
    bam[2] = 0x41; bam[3] = 0x00   # DOS version
    name_b = make_petscii("C128-PSYS", 16)
    bam[144:160] = name_b
    bam[162] = 0xA0; bam[163] = 0xA0; bam[164] = 0xA0; bam[165] = 0xA0
    # BAM entries: 4 bytes per track (free_count + 3 bitmap bytes)
    for t in range(1, 36):
        n = D64_SPT[t]
        off = 4 + (t - 1) * 4
        bam[off] = n
        bm = (1 << n) - 1 if n < 24 else 0xFFFFFF
        bam[off+1] = bm & 0xFF
        bam[off+2] = (bm >> 8) & 0xFF
        bam[off+3] = (bm >> 16) & 0xFF
    return bam

def bam_mark_used(bam, t, s):
    off = 4 + (t - 1) * 4
    n = D64_SPT[t]
    bm = bam[off+1] | (bam[off+2] << 8) | (bam[off+3] << 16)
    if s < n and (bm & (1 << s)):
        bm &= ~(1 << s)
        bam[off] -= 1
    bam[off+1] = bm & 0xFF
    bam[off+2] = (bm >> 8) & 0xFF
    bam[off+3] = (bm >> 16) & 0xFF

def bam_alloc(img, bam, count, exclude={18}):
    found = []
    for t in range(1, 36):
        if t in exclude: continue
        n = D64_SPT[t]
        off = 4 + (t - 1) * 4
        bm = bam[off+1] | (bam[off+2] << 8) | (bam[off+3] << 16)
        for s in range(n):
            if len(found) >= count: return found
            if bm & (1 << s):
                found.append((t, s))
                bam_mark_used(bam, t, s)
                bm = bam[off+1] | (bam[off+2] << 8) | (bam[off+3] << 16)
    return found

def blocks_for_size(data_len, prg=False):
    """Number of 254-byte data sectors needed.
    prg=True: first sector loses 2 bytes to load-address header, so need more blocks.
    """
    if prg:
        return (data_len + 255) // 254   # header overhead: 2 bytes, need +2
    else:
        return (data_len + 253) // 254

# ── File writer ───────────────────────────────────────────────────────
def write_data_chain(img, data, blocks):
    """Write raw data across sector chain (no load address prefix)."""
    pos = 0
    for i, (t, s) in enumerate(blocks):
        sec = bytearray(256)
        if i + 1 < len(blocks):
            sec[0] = blocks[i+1][0]; sec[1] = blocks[i+1][1]
        else:
            sec[0] = 0; sec[1] = 0
        avail = 254
        chunk = data[pos:pos+avail]
        sec[2:2+len(chunk)] = chunk
        pos += len(chunk)
        write_sec(img, t, s, sec)

def write_prg_chain(img, data, blocks, load_addr=0x0801):
    """Write data with load address header (PRG format)."""
    pos = 0
    for i, (t, s) in enumerate(blocks):
        sec = bytearray(256)
        if i + 1 < len(blocks):
            sec[0] = blocks[i+1][0]; sec[1] = blocks[i+1][1]
        else:
            sec[0] = 0; sec[1] = 0
        if i == 0:
            sec[2] = load_addr & 0xFF
            sec[3] = (load_addr >> 8) & 0xFF
            avail = 252; start = 4
        else:
            avail = 254; start = 2
        chunk = data[pos:pos+avail]
        sec[start:start+len(chunk)] = chunk
        pos += len(chunk)
        write_sec(img, t, s, sec)

# ── BASIC loader ──────────────────────────────────────────────────────
def make_basic_loader():
    """Tokenized BASIC: 10 PRINT\"BOOTING...\" 20 LOAD\"SYSTEM.PASCAL\",8,1
    30 LOAD\"SYSTEM.COMODORE\",8,1 40 SYS24585"""
    l10 = b'\x99"' + b'BOOTING...' + b'"\x00'
    l20 = b'\x93"' + b'SYSTEM.PASCAL' + b'",8,1\x00'
    l30 = b'\x93"' + b'SYSTEM.COMODORE' + b'",8,1\x00'
    l40 = b'\x9e24585\x00'
    lines = [(10, l10), (20, l20), (30, l30), (40, l40)]

    data = bytearray()
    for i, (num, body) in enumerate(lines):
        if i < len(lines) - 1:
            next_off = sum(4 + len(lines[k][1]) for k in range(i + 1))
            ptr = 0x0801 + next_off
        else:
            ptr = 0
        data += struct.pack('<H', ptr)
        data += struct.pack('<H', num)
        data += body

    prg = struct.pack('<H', 0x0801) + data
    return bytes(prg)

# ── Directory ─────────────────────────────────────────────────────────
DIR_TRACK = 18

def init_dir(img, bam):
    for s in range(1, 5):
        bam_mark_used(bam, DIR_TRACK, s)
        sec = bytearray(256)
        if s < 4:
            sec[0] = DIR_TRACK; sec[1] = s + 1
        else:
            sec[0] = 0; sec[1] = 0
        write_sec(img, DIR_TRACK, s, sec)

def add_dir_entry(img, name, first_t, first_s, num_blk, ftype=0x82):
    t, s = DIR_TRACK, 1
    seen = set()
    while t and (t, s) not in seen:
        seen.add((t, s))
        sec = read_sec(img, t, s)
        nt, ns = sec[0], sec[1]
        for i in range(8):
            off = 2 + i * 32
            if sec[off] == 0:
                ent = bytearray(32)
                ent[0] = ftype
                ent[1] = first_t; ent[2] = first_s
                ent[3:19] = make_petscii(name)
                ent[28] = num_blk & 0xFF
                ent[29] = (num_blk >> 8) & 0xFF
                sec[off:off+32] = ent
                write_sec(img, t, s, sec)
                return True
        t, s = nt, ns
    return False

# ── Boot sector ───────────────────────────────────────────────────────
def make_boot_sector():
    """C128 boot sector: load SYSTEM.COMODORE + SYSTEM.PASCAL, JMP $6009."""
    sec = bytearray(256)
    sec[0] = 0xEA           # NOP

    asm = bytearray()
    code_start = 1

    #  
    # 1. Load SYSTEM.COMODORE at $6009
    #  
    name1 = b"SYSTEM.COMODORE"
    asm.append(0x78)                       # SEI
    asm.extend([0xA9, len(name1)])         # LDA #len1
    # name1 pointer placeholder: LDX #<name1 (fix later)
    asm.extend([0xA2, 0x00])               # LDX #<name1 (placeholder)
    asm.extend([0xA0, 0x08])               # LDY #$08
    asm.extend([0x20, 0xBD, 0xFF])         # JSR SETNAM
    asm.extend([0xA9, 0x01])               # LDA #1 (logical file)
    asm.extend([0xA2, 0x08])               # LDX #8 (device)
    asm.extend([0xA0, 0x00])               # LDY #0 (SA)
    asm.extend([0x20, 0xBA, 0xFF])         # JSR SETLFS
    asm.extend([0xA9, 0x00])               # LDA #0 (load)
    asm.extend([0xA2, 0x09])               # LDX #$09 (addr lo = $6009)
    asm.extend([0xA0, 0x60])               # LDY #$60 (addr hi = $6009)
    asm.extend([0x20, 0xD5, 0xFF])         # JSR LOAD

    #  
    # 2. Load SYSTEM.PASCAL at $1100
    #  
    name2 = b"SYSTEM.PASCAL"
    asm.extend([0xA9, len(name2)])         # LDA #len2
    # name2 pointer placeholder
    p2_low = len(asm) + 1                  # will hold low byte of name2 addr
    asm.extend([0xA2, 0x00])               # LDX #<name2 (placeholder)
    asm.extend([0xA0, 0x08])               # LDY #$08
    asm.extend([0x20, 0xBD, 0xFF])         # JSR SETNAM
    asm.extend([0xA9, 0x01])               # LDA #1 (logical file)
    asm.extend([0xA2, 0x08])               # LDX #8 (device)
    asm.extend([0xA0, 0x00])               # LDY #0 (SA)
    asm.extend([0x20, 0xBA, 0xFF])         # JSR SETLFS
    asm.extend([0xA9, 0x00])               # LDA #0 (load)
    asm.extend([0xA2, 0x00])               # LDX #$00 (addr lo = $1100)
    asm.extend([0xA0, 0x11])               # LDY #$11 (addr hi = $1100)
    asm.extend([0x20, 0xD5, 0xFF])         # JSR LOAD

    #  
    # 3. Jump to SYSTEM.COMODORE entry at $6009
    #  
    asm.extend([0x4C, 0x09, 0x60])         # JMP $6009

    # Filenames right after code
    name1_off = code_start + len(asm)
    asm[4] = name1_off & 0xFF              # fix LDX #<name1
    # name2 pointer: after name1 string + NUL, then name2
    name2_off = name1_off + len(name1) + 1

    # Calculate the correct index for name2 LDX instruction
    # The LDX instruction is at position (name2_placeholder_offset) in asm
    # The placeholder is at p2_low in asm (the operand of LDX)
    asm[p2_low] = name2_off & 0xFF         # fix LDX #<name2

    sec[code_start:code_start+len(asm)] = asm
    # Write name1 at name1_off (in sector)
    sec[name1_off:name1_off+len(name1)] = name1
    sec[name1_off+len(name1)] = 0
    # Write name2 at name2_off
    sec[name2_off:name2_off+len(name2)] = name2
    sec[name2_off+len(name2)] = 0

    return sec

# ── Serial I/O driver patcher ─────────────────────────────────────────
# Replaces the PIA/VIA bit-banged IEEE-488 driver with C128 KERNAL calls.
# All offsets in this function are for the T/S-stripped file data.
# Original offsets (256 bytes/sector) vs stripped (254 bytes/sector):
#   orig $021D-$0300 (227 bytes) → stripped $0217-$02F9
#   ser_output  orig $021F → $0219
#   ser_input_bit orig $0257 → $0251
#   ser_control   orig $028F → $0289
#   ser_input     orig $02BF → $02B9
#   ser_close     orig $02F6 → $02F0

KRN_LISTN  = 0xFFEA
KRN_CIOUT  = 0xFFE1
KRN_ACPTR  = 0xFFDE
KRN_UNLSN  = 0xFFE4
KRN_UNTLK  = 0xFFE7
KRN_SETTMO = 0xFFDB

def patch_serial_driver(data):
    """Replace native IEEE-488 serial driver with C128 KERNAL calls."""
    # ser_output at $0219: byte to send in A. If zp_14 != 0, LISTEN + SA.
    ser_output = bytes([
        0x48,                 # PHA              ; save byte
        0xA5, 0x14,           # LDA zp_14
        0xF0, 0x0A,           # BEQ send
        0xA9, 0x08,           # LDA #$08         ; device 8
        0x20, 0xEA, 0xFF,     # JSR KRN_LISTN
        0xA9, 0x6F,           # LDA #$6F         ; SA 15
        0x20, 0xE1, 0xFF,     # JSR KRN_CIOUT
        0x68,                 # PLA              ; restore byte
        0x85, 0x13,           # STA zp_13        ; save
        0x20, 0xE1, 0xFF,     # JSR KRN_CIOUT    ; send byte
        0xA9, 0x00,           # LDA #$00
        0x85, 0x14,           # STA zp_14        ; clear flag
        0x60,                 # RTS
    ])
    # ser_input_bit at $0251: unused with KERNAL, keep RTS
    ser_input_bit = bytes([0x60])
    # ser_control at $0289: set timeout
    ser_control = bytes([
        0x20, 0xDB, 0xFF,     # JSR KRN_SETTMO
        0x60,                 # RTS
    ])
    # ser_input at $02B9: read byte from serial bus
    ser_input = bytes([
        0x20, 0xDE, 0xFF,     # JSR KRN_ACPTR
        0x18,                 # CLC
        0x60,                 # RTS
    ])
    # ser_close at $02F0: release serial bus
    ser_close = bytes([
        0x20, 0xE4, 0xFF,     # JSR KRN_UNLSN
        0x20, 0xE7, 0xFF,     # JSR KRN_UNTLK
        0x38,                 # SEC
        0x60,                 # RTS
    ])

    # Build the replacement region (stripped $0217-$02F9)
    REGION_START = 0x0217
    REGION_END   = 0x02FA

    region = bytearray(REGION_END - REGION_START)
    # Fill with NOPs first
    for i in range(len(region)):
        region[i] = 0xEA

    def place(fn, offset):
        off = offset - REGION_START
        region[off:off+len(fn)] = fn

    place(ser_output,    0x0219)
    place(ser_input_bit, 0x0251)
    place(ser_control,   0x0289)
    place(ser_input,     0x02B9)
    place(ser_close,     0x02F0)

    data[REGION_START:REGION_END] = region
    print(f"  Serial driver patched ({REGION_END-REGION_START} bytes at ${REGION_START:04X})")

# ── Main ──────────────────────────────────────────────────────────────
def main():
    print("Reading D80...")
    with open(D80_PATH, "rb") as f:
        d80 = f.read()

    print("Extracting PASCAL1...")
    p1 = extract_rel(d80, 38, 14)
    print(f"  {len(p1)} bytes")

    # Extract all 8 system files (offsets based on 254-byte sectors, T/S stripped)
    files = [
        ("SYSTEM.COMODORE", 0 * 254, 62 * 254),
        ("SYSTEM.PASCAL",   62 * 254, 86 * 254),
        ("SYSTEM.COMPILER", (62+86) * 254, 62 * 254),
        ("SYSTEM.LINKER",   (62+86+62) * 254, 62 * 254),
        ("SYSTEM.EDITOR",   (62+86+62+62) * 254, 62 * 254),
        ("SYSTEM.FILER",    (62+86+62+62+62) * 254, 62 * 254),
        ("SYSTEM.SWAPDISK", (62+86+62+62+62+62) * 254, 62 * 254),
        ("SYSTEM.SYNTAX",   (62+86+62+62+62+62+62) * 254, 62 * 254),
    ]
    seg_data = {}
    for name, offset, size in files:
        seg_data[name] = p1[offset:offset+size]

    # Create empty image
    img = bytearray(D64_SIZE)

    # Initialize BAM
    bam = bam_init()
    bam_mark_used(bam, 18, 0)   # BAM sector

    # Mark track 1 sector 0 (boot sector)
    bam_mark_used(bam, 1, 0)

    # Initialize directory
    init_dir(img, bam)

    # Write boot sector (restore from backup if overwritten by test)
    boot_sec = make_boot_sector()
    write_sec(img, 1, 0, boot_sec)
    print(f"Boot sector written to T1 S0 ({len(boot_sec)} bytes)")

    # ── Patch SYSTEM.COMODORE serial driver ────────────────────────────
    com_data = seg_data["SYSTEM.COMODORE"]
    com_data = bytearray(com_data)
    patch_serial_driver(com_data)
    seg_data["SYSTEM.COMODORE"] = bytes(com_data)

    # ── Write BASIC loader as first file ────────────────────────────────
    loader_prg = make_basic_loader()
    loader_data = loader_prg[2:]  # strip load-addr header for PRG chain writer
    nb_loader = (len(loader_data) + 255) // 254
    blk_loader = bam_alloc(img, bam, nb_loader)
    if blk_loader and len(blk_loader) >= nb_loader:
        write_prg_chain(img, loader_data, blk_loader, load_addr=0x0801)
        add_dir_entry(img, "LOADER", blk_loader[0][0], blk_loader[0][1], len(blk_loader), 0x82)
        print(f"  {'LOADER':20s}: {len(loader_data):6d} bytes -> {len(blk_loader)} blocks at T{blk_loader[0][0]} S{blk_loader[0][1]}")
    else:
        print(f"  LOADER: FAILED to allocate {nb_loader} blocks!")

    # Write files in order of allocation
    for name, _, _ in files:
        data = seg_data[name]
        is_prg = name in ("SYSTEM.PASCAL", "SYSTEM.COMODORE")
        nb = blocks_for_size(len(data), prg=is_prg)
        blk = bam_alloc(img, bam, nb)
        if not blk or len(blk) < nb:
            print(f"  {name}: FAILED to allocate {nb} blocks!")
            continue
        if name == "SYSTEM.PASCAL":
            # PRG format with load address $1100 so KERNAL LOAD works
            write_prg_chain(img, data, blk, load_addr=0x1100)
        elif name == "SYSTEM.COMODORE":
            write_prg_chain(img, data, blk, load_addr=0x6009)
        else:
            write_data_chain(img, data, blk)
        add_dir_entry(img, name, blk[0][0], blk[0][1], len(blk), 0x82)
        print(f"  {name:20s}: {len(data):6d} bytes -> {len(blk)} blocks at T{blk[0][0]} S{blk[0][1]}")

    # Write BAM
    write_sec(img, 18, 0, bam)

    # Write image
    with open(D64_PATH, "wb") as f:
        f.write(img)

    used = sum(D64_SPT[t] for t in range(1, 36)) - sum(bam_get(bam, t)[0] for t in range(1, 36))
    free = sum(bam_get(bam, t)[0] for t in range(1, 36))
    print(f"\nWritten {D64_PATH}")
    print(f"D64: {used} blocks used, {free} free")

def bam_get(bam, t):
    off = 4 + (t - 1) * 4
    return bam[off], bam[off+1] | (bam[off+2] << 8) | (bam[off+3] << 16)

if __name__ == "__main__":
    main()
