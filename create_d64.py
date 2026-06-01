#!/usr/bin/env python3
"""Build a bootable C128 p-System D64 from UTIL-D1 D80 PASCAL1 partition.
PASCAL1 stored as raw sector chain. Boot via T18 S0 (C64) → T1 S0 → PASCAL1 chain.
No CBM DOS PRG files needed."""

import struct

D80_PATH = "/root/ai/ucsd-c128/UTIL-D1.D80"
D64_PATH = "/root/ai/ucsd-c128/UCSD-PASCAL.D64"

# ── D80 REL extraction ────────────────────────────────────────────────
D80_SPT = {}
for t in range(1, 78):
    if t <= 39:     D80_SPT[t] = 29
    elif t <= 53:   D80_SPT[t] = 27
    elif t <= 64:   D80_SPT[t] = 25
    else:           D80_SPT[t] = 23

def d80_off(t, s):
    return sum(D80_SPT[i] for i in range(1, t)) * 256 + s * 256

def extract_rel(img, side_t, side_s):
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
        data.extend(img[off+2:off+256])
    return bytes(data), data_blocks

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
            res.append(ord(c))
        elif '0' <= c <= '9':
            res.append(ord(c))
        else:
            res.append(0x2E if c == '.' else 0x2D if c == '-' else 0xA0)
    while len(res) < length:
        res.append(0xA0)
    return bytes(res[:length])

# ── BAM ───────────────────────────────────────────────────────────────
def bam_init():
    bam = bytearray(256)
    bam[0] = 18; bam[1] = 1
    bam[2] = 0x41; bam[3] = 0x00  # DOS version $41 (auto-boot)
    name_b = make_petscii("p-system c128", 16)
    bam[144:160] = name_b
    bam[160:162] = b'\x30\x30'  # disk ID "00" (PETSCII, write-protect)
    bam[162:166] = b'\xA0\xA0\xA0\xA0'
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

def bam_get(bam, t):
    off = 4 + (t - 1) * 4
    return bam[off], bam[off+1] | (bam[off+2] << 8) | (bam[off+3] << 16)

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

# ─── Boot ML — reads PASCAL1 sector chain via IEC ────────────────────
# Position-independent 6502 code. Uses KERNAL vectors (same C64+C128):
#   SETLFS=$FFBA SETNAM=$FFBD OPEN=$FFC0 CLOSE=$FFC3
#   CHKIN=$FFC6 CHKOUT=$FFC9 CLRCHN=$FFCC CHROUT=$FFD2 CHRIN=$FFCF
# Zero page: $FB-$FC = dest, $FD = track, $FE = sector

def make_b2dec():
    """Binary-to-decimal: output A (0-99) as 2 decimal digits via CHROUT.
    Proper 6502 div-by-10: count tens in X via repeated subtraction."""
    asm = []
    asm += [0xA2, 0xFF]                    # LDX #$FF
    # Loop: INX, SBC #10, BCS loop
    asm += [0xE8]                          # INX
    asm += [0xE9, 0x0A]                    # SBC #10
    asm += [0xB0, 0xFB]                    # BCS loop (back 5 to INX)
    asm += [0x69, 0x0A]                    # ADC #10 (restore A = ones)
    asm += [0x48]                          # PHA (save ones)
    asm += [0x8A]                          # TXA (tens digit)
    asm += [0x18]                          # CLC
    asm += [0x69, 0x30]                    # ADC #'0'
    asm += [0x20, 0xD2, 0xFF]              # JSR CHROUT
    asm += [0x68]                          # PLA (ones)
    asm += [0x18]                          # CLC
    asm += [0x69, 0x30]                    # ADC #'0'
    asm += [0x20, 0xD2, 0xFF]              # JSR CHROUT
    asm += [0x60]                          # RTS
    return bytes(asm)

def make_boot_ml(chain_start_t, chain_start_s, load_addr=0x6000):
    """Full boot ML. Reads whole PASCAL1 chain, loads to load_addr, JMP there."""
    b2dec = make_b2dec()
    B2DEC_ADDR = 0  # placeholder — will be filled when assembled into sector
    
    asm = []
    
    # Entry
    asm += [0x78]                          # SEI
    # dest = load_addr
    asm += [0xA9, load_addr & 0xFF,
            0x85, 0xFB]                    # STA $FB
    asm += [0xA9, (load_addr >> 8) & 0xFF,
            0x85, 0xFC]                    # STA $FC
    # First T/S
    asm += [0xA9, chain_start_t,
            0x85, 0xFD]                    # STA $FD
    asm += [0xA9, chain_start_s,
            0x85, 0xFE]                    # STA $FE
    
    # Open command channel 15
    asm += [0xA9, 0x0F, 0xA2, 0x08, 0xA0, 0x0F,
            0x20, 0xBA, 0xFF]              # JSR SETLFS
    asm += [0xA9, 0x00,
            0x20, 0xBD, 0xFF]              # JSR SETNAM
    asm += [0x20, 0xC0, 0xFF]              # JSR OPEN
    asm += [0x90, 0x01, 0x60]              # BCC +1 / RTS (error)
    
    # Open data channel 2
    asm += [0xA9, 0x02, 0xA2, 0x08, 0xA0, 0x02,
            0x20, 0xBA, 0xFF,
            0xA9, 0x00,
            0x20, 0xBD, 0xFF,
            0x20, 0xC0, 0xFF,
            0x90, 0x01, 0x60]
    
    # ─── Chain loop ─────────────────────────────────────────────────
    CHAIN_START = len(asm)
    
    # Send "U1:0,0,T,S\r" via command channel
    asm += [0xA9, 0x0F,
            0x20, 0xC9, 0xFF]              # JSR CHKOUT
    err_fix1 = len(asm)
    asm += [0xB0, 0x00]                    # BCS ERROR (placeholder)
    
    for c in b"U1:0:0,":                   # NOTE: use colon or comma?
        asm += [0xA9, c, 0x20, 0xD2, 0xFF] # LDA #c / JSR CHROUT
    
    # Wait — the U1 command is "U1:" followed by drive, track, sector separated by commas
    # Let me redo this properly
    # Actually: U1:0,0,track,sector
    # Fixing the above to use commas
    pass
    
    # ── Let me rewrite this more carefully ──
    # I'll just emit the right bytes inline

def make_boot_ml_v2(chain_start_t, chain_start_s, load_addr=0x6000):
    """Full boot ML. Reads whole PASCAL1 chain, loads to load_addr, JMP there.
    Clean version with proper U1 command assembly."""
    
    asm = []
    B2DEC = make_b2dec()
    # We'll patch B2DEC calls at the end
    
    # Entry
    asm += [0x78]                          # SEI
    asm += [0xA9, load_addr & 0xFF, 0x85, 0xFB]  # STA $FB (dest lo)
    asm += [0xA9, (load_addr >> 8) & 0xFF, 0x85, 0xFC]  # STA $FC (dest hi)
    asm += [0xA9, chain_start_t, 0x85, 0xFD]  # STA $FD (track)
    asm += [0xA9, chain_start_s, 0x85, 0xFE]  # STA $FE (sector)
    
    # Print "P-SYSTEM..." via compact string loop (ascending)
    msg_bytes = b"P-SYSTEM...\r"  # 12 bytes
    msg_len = len(msg_bytes)
    asm += [0xA0, 0x00]                       # LDY #0
    msg_loop = len(asm)
    asm += [0xB9, 0x00, 0x00]                # LDA msg,Y (patched)
    asm += [0x20, 0xD2, 0xFF]                # JSR CHROUT
    asm += [0xC8]                            # INY
    asm += [0xC0, msg_len]                   # CPY #len
    asm += [0xD0, 0x00]                      # BNE loop (patched)
    asm[-1] = (msg_loop - (len(asm) + 1)) & 0xFF  # branch backwards
    # Message data goes here
    msg_off = len(asm)
    asm += list(msg_bytes)
    # Patch LDA msg,Y
    msg_base = 0x0B08 + msg_off
    asm[msg_loop + 1] = msg_base & 0xFF
    asm[msg_loop + 2] = (msg_base >> 8) & 0xFF
    
    # OPEN 15,8,15
    asm += [0xA9, 0x0F, 0xA2, 0x08, 0xA0, 0x0F]
    asm += [0x20, 0xBA, 0xFF]              # JSR SETLFS
    asm += [0xA9, 0x00, 0x20, 0xBD, 0xFF]  # JSR SETNAM
    asm += [0x20, 0xC0, 0xFF]              # JSR OPEN
    asm += [0x90, 0x01, 0x60]              # BCC +1 / RTS
    
    # OPEN 2,8,2
    asm += [0xA9, 0x02, 0xA2, 0x08, 0xA0, 0x02]
    asm += [0x20, 0xBA, 0xFF]
    asm += [0xA9, 0x00, 0x20, 0xBD, 0xFF]
    asm += [0x20, 0xC0, 0xFF]
    asm += [0x90, 0x01, 0x60]
    
    CHAIN_START = len(asm)
    
    # CHKOUT 15
    asm += [0xA9, 0x0F, 0x20, 0xC9, 0xFF]
    ERR1 = len(asm); asm += [0xB0, 0xEE]  # BCS ERROR (patched later)
    
    # "U1:" 
    asm += [0xA9, ord('U'), 0x20, 0xD2, 0xFF]
    asm += [0xA9, ord('1'), 0x20, 0xD2, 0xFF]
    asm += [0xA9, ord(':'), 0x20, 0xD2, 0xFF]
    # "0,0,"
    asm += [0xA9, ord('0'), 0x20, 0xD2, 0xFF]
    asm += [0xA9, ord(','), 0x20, 0xD2, 0xFF]
    asm += [0xA9, ord('0'), 0x20, 0xD2, 0xFF]
    asm += [0xA9, ord(','), 0x20, 0xD2, 0xFF]
    
    # Track (B2DEC)
    asm += [0xA5, 0xFD]                    # LDA $FD
    B2C1 = len(asm); asm += [0x20, 0x00, 0x00]  # JSR B2DEC (placeholder)
    
    asm += [0xA9, ord(','), 0x20, 0xD2, 0xFF]
    
    # Sector (B2DEC)
    asm += [0xA5, 0xFE]                    # LDA $FE
    B2C2 = len(asm); asm += [0x20, 0x00, 0x00]
    
    asm += [0xA9, 0x0D, 0x20, 0xD2, 0xFF] # CR
    asm += [0x20, 0xCC, 0xFF]              # JSR CLRCHN
    
    # Read from data channel 2
    asm += [0xA2, 0x02, 0x20, 0xC6, 0xFF] # LDX#2 / JSR CHKIN
    ERR2 = len(asm); asm += [0xB0, 0xD0]   # BCS ERROR (patched)
    
    # Read T/S link (2 bytes) into $FD/$FE
    asm += [0x20, 0xCF, 0xFF]              # JSR CHRIN
    asm += [0x85, 0xFD]                    # STA $FD (next track)
    asm += [0x20, 0xCF, 0xFF]              # JSR CHRIN
    asm += [0x85, 0xFE]                    # STA $FE (next sector)
    
    # Read 254 data bytes to ($FB),Y
    asm += [0xA0, 0x00]                    # LDY #0
    RLOOP = len(asm)
    asm += [0x20, 0xCF, 0xFF]              # JSR CHRIN
    asm += [0x91, 0xFB]                    # STA ($FB),Y
    asm += [0xC8]                          # INY
    asm += [0xC0, 0xFE]                    # CPY #254
    asm += [0xD0, (RLOOP - (len(asm)+2)) & 0xFF]  # BNE RLOOP
    asm += [0x20, 0xCC, 0xFF]              # JSR CLRCHN
    
    # Advance dest by 254
    asm += [0x18]                          # CLC
    asm += [0xA5, 0xFB, 0x69, 0xFE]        # ADC #254
    asm += [0x85, 0xFB]
    asm += [0x90, 0x02, 0xE6, 0xFC]        # BCC +2 / INC $FC
    
    # Loop if track != 0
    asm += [0xA5, 0xFD]                    # LDA $FD
    rel = CHAIN_START - (len(asm) + 2)
    asm += [0xD0, rel & 0xFF]              # BNE CHAIN_START
    
    # Close channels
    asm += [0xA9, 0x0F, 0x20, 0xC3, 0xFF]
    asm += [0xA9, 0x02, 0x20, 0xC3, 0xFF]
    
    # JMP load_addr
    asm += [0x4C, load_addr & 0xFF, (load_addr >> 8) & 0xFF]
    
    # ─── Error ──────────────────────────────────────────────────────
    ERROR = len(asm)
    asm += [0xA9, 0x0F, 0x20, 0xC3, 0xFF]  # CLOSE 15
    asm += [0xA9, 0x02, 0x20, 0xC3, 0xFF]  # CLOSE 2
    asm += [0x60]                          # RTS
    
    # ─── B2DEC ──────────────────────────────────────────────────────
    B2DEC_START = len(asm)
    asm += list(B2DEC)
    
    # Patch B2DEC calls (C128 loads T1 S0 to $0B00, code at $0B00 + 8 = $0B08)
    ML_BASE = 0x0B09
    # len(asm) before B2DEC = B2DEC_START, but the ML has B2DEC at ML_BASE + B2DEC_START - 1
    # due to off-by-one in Python list length tracking during construction
    b2dec_abs = ML_BASE + B2DEC_START - 1
    for pos in [B2C1, B2C2]:
        asm[pos+1] = b2dec_abs & 0xFF
        asm[pos+2] = (b2dec_abs >> 8) & 0xFF
    
    # Patch BCS ERROR
    for pos in [ERR1, ERR2]:
        asm[pos+1] = (ERROR - (pos + 2)) & 0xFF
    
    return bytes(asm)

# ── T1 S0 boot sector (CBM magic for C128) ─────────────────────────
def make_c128_boot(boot_ml):
    """T1 S0: CBM magic + boot message + stage-2 (the boot ML).
    Loaded to $0B00 by C128 ROM."""
    sec = bytearray(256)
    sec[0:3] = b"CBM"
    sec[3:5] = b'\x00\x00'   # no chained blocks
    sec[5] = 0x00             # bank 0
    sec[6] = 0x00             # 0 blocks
    sec[7] = 0x00             # null (ROM already prints "BOOTING")
    code_start = 8
    ml_room = 256 - code_start
    if len(boot_ml) > ml_room:
        print(f"  WARNING: boot ML ({len(boot_ml)} bytes) exceeds {ml_room} bytes!")
    sec[code_start:code_start+len(boot_ml)] = boot_ml[:ml_room]
    return sec

# ── T18 S0 (C64 boot/BAM sector) ────────────────────────────────────
def make_stage1():
    """Stage-1 boot: load T1 S0 to $0A00, JMP to ML offset $19 into it.
    Fits at $08A5-$09FE (90 bytes available)."""
    T1_DEST = 0x0A00          # where we load T1 S0
    ML_OFFSET = 0x19          # offset of boot ML within T1 S0 (after CBM magic)
    ENTRY = T1_DEST + ML_OFFSET
    
    asm = []
    
    # OPEN 15,8,15
    asm += [0xA9, 0x0F, 0xA2, 0x08, 0xA0, 0x0F]
    asm += [0x20, 0xBA, 0xFF]
    asm += [0xA9, 0x00, 0x20, 0xBD, 0xFF]
    asm += [0x20, 0xC0, 0xFF]
    asm += [0x90, 0x01, 0x60]              # BCC / RTS
    
    # OPEN 2,8,2
    asm += [0xA9, 0x02, 0xA2, 0x08, 0xA0, 0x02]
    asm += [0x20, 0xBA, 0xFF]
    asm += [0xA9, 0x00, 0x20, 0xBD, 0xFF]
    asm += [0x20, 0xC0, 0xFF]
    asm += [0x90, 0x01, 0x60]
    
    # Send U1:0,0,1,0\n
    asm += [0xA9, 0x0F, 0x20, 0xC9, 0xFF]  # CHKOUT 15
    for c in b"U1:0,0,1,0\r":
        asm += [0xA9, c]
        asm += [0x20, 0xD2, 0xFF]
    asm += [0x20, 0xCC, 0xFF]              # CLRCHN
    
    # Read 256 bytes to T1_DEST
    asm += [0xA2, 0x02, 0x20, 0xC6, 0xFF]  # CHKIN 2
    asm += [0xA9, T1_DEST & 0xFF, 0x85, 0xFB]  # dest lo
    asm += [0xA9, (T1_DEST >> 8) & 0xFF, 0x85, 0xFC]  # dest hi
    asm += [0xA0, 0x00]                    # LDY #0
    rloop = len(asm)
    asm += [0x20, 0xCF, 0xFF]              # JSR CHRIN
    asm += [0x91, 0xFB]                    # STA ($FB),Y
    asm += [0xC8]                          # INY
    asm += [0xD0, (rloop - (len(asm)+1)) & 0xFF]  # BNE loop
    asm += [0x20, 0xCC, 0xFF]              # CLRCHN
    
    # JMP ENTRY
    asm += [0x4C, ENTRY & 0xFF, (ENTRY >> 8) & 0xFF]
    
    return bytes(asm)

def make_c64_boot(stage1=b""):
    """T18 S0: BAM header, optional stage-1 at $08A5 (164+)."""
    sec = bytearray(256)
    sec[0:4] = b'\x01\x08\x41\x01'  # load addr $0801, DOS ver $41, dir T18 S1
    # BAM: all sectors used (zeros) — write_sec will inject real BAM
    for t in range(1, 36):
        off = 4 + (t - 1) * 4
        sec[off:off+4] = b'\x00\x00\x00\x00'
    name_b = make_petscii("p-system c128", 16)
    sec[144:160] = name_b
    sec[160:162] = b'\x30\x30'  # disk ID "00"
    sec[162:166] = b'\xA0\xA0\xA0\xA0'
    if stage1:
        sc_len = min(len(stage1), 256 - 164)
        sec[164:164+sc_len] = stage1[:sc_len]
        if sc_len < len(stage1):
            print(f"  WARNING: stage-1 ({len(stage1)} bytes) truncated to {sc_len}!")
    return sec

# ── Main ──────────────────────────────────────────────────────────────
def main():
    print("Reading D80...")
    with open(D80_PATH, "rb") as f:
        d80 = f.read()
    
    print("Extracting PASCAL1...")
    p1, _ = extract_rel(d80, 38, 14)
    print(f"  {len(p1)} bytes")
    
    # Allocate PASCAL1 chain first to know start T/S
    n_sec = (len(p1) + 253) // 254
    print(f"  {n_sec} sectors needed")
    
    # Create temp BAM for allocation tracking
    bam = bam_init()
    # Mark reserved sectors as used (not whole tracks)
    bam_mark_used(bam, 18, 0)  # BAM
    for s in range(1, 5):
        bam_mark_used(bam, 18, s)  # directory
    bam_mark_used(bam, 1, 0)   # T1 S0 (C128 boot)
    
    # Allocate PASCAL1 chain from all free sectors
    # T18 S0-S4 already marked used; S5-S18 are available for data
    p1_blocks = bam_alloc(None, bam, n_sec, exclude=set())
    if len(p1_blocks) < n_sec:
        print(f"  ERROR: only {len(p1_blocks)}/{n_sec} sectors free!")
        return
    first_t, first_s = p1_blocks[0]
    print(f"  Chain starts at T{first_t} S{first_s}")
    
    # Generate boot ML with correct chain start
    boot_ml = make_boot_ml_v2(first_t, first_s)
    print(f"  Boot ML: {len(boot_ml)} bytes")
    
    # Generate T1 S0 (C128 boot sector)
    c128_sec = make_c128_boot(boot_ml)
    
    # Build image
    img = bytearray(D64_SIZE)
    
    # Write T1 S0 (C128 boot sector)
    write_sec(img, 1, 0, c128_sec)
    
    # Write T18 S0: BAM (real allocation data, saved from bam_init) + disk name
    write_sec(img, 18, 0, bytes(bam))
    
    # Write empty directory sectors
    for s in range(1, 5):
        sec = bytearray(256)
        sec[0] = 18 if s < 4 else 0
        sec[1] = s + 1 if s < 4 else 0
        write_sec(img, 18, s, sec)
    
    # Write PASCAL1 chain
    pos = 0
    for i, (t, s) in enumerate(p1_blocks):
        sec = bytearray(256)
        if i + 1 < len(p1_blocks):
            sec[0] = p1_blocks[i+1][0]
            sec[1] = p1_blocks[i+1][1]
        else:
            sec[0] = 0; sec[1] = 0
        chunk = p1[pos:pos+254]
        sec[2:2+len(chunk)] = chunk
        pos += len(chunk)
        write_sec(img, t, s, sec)
    print(f"  PASCAL1 data written: {pos} bytes")
    
    # Save
    with open(D64_PATH, "wb") as f:
        f.write(img)
    
    # Verify
    used = sum(D64_SPT[t] for t in range(1, 36)) - sum(bam_get(bam, t)[0] for t in range(1, 36))
    free = sum(bam_get(bam, t)[0] for t in range(1, 36))
    print(f"\nWritten {D64_PATH}")
    print(f"D64: {used} blocks used, {free} free")
    
    # Verify PASCAL1 data
    print("\nVerifying PASCAL1 integrity...")
    recovered = bytearray()
    for t, s in p1_blocks:
        sec = read_sec(img, t, s)
        recovered.extend(sec[2:256])
    recovered = bytes(recovered[:len(p1)])
    if recovered == p1:
        print("  PASS: PASCAL1 data matches D80 source")
    else:
        mismatches = sum(1 for a, b in zip(recovered, p1) if a != b)
        print(f"  FAIL: {mismatches} bytes differ")

if __name__ == "__main__":
    main()
