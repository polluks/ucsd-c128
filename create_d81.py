#!/usr/bin/env python3
"""Create a clean D81 image with PRIBOOT and SYSTEM.COMODORE (15872B segment)."""

import struct

D80_PATH = "/root/ai/ucsd-c128/UTIL-D1.D80"
PRIBOOT_PATH = "/root/ai/ucsd-c128/priboot"
D81_PATH = "/root/ai/ucsd-c128/UCSD-PASCAL.D81"

COMODORE_SIZE = 15872  # bytes

# ── D80 REL extraction ────────────────────────────────────────────────
D80_SPT = {}
for t in range(1, 78):
    if t <= 39: D80_SPT[t] = 29
    elif t <= 53: D80_SPT[t] = 27
    elif t <= 64: D80_SPT[t] = 25
    else: D80_SPT[t] = 23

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
        data.extend(img[off:off+256])
    return bytes(data)

# ── D81 helpers ───────────────────────────────────────────────────────
D81_TRACKS = 80
D81_SPT = 20
D81_SEC = 512
D81_SIZE = D81_TRACKS * D81_SPT * D81_SEC  # 819200

def d81_off(t, s):
    return (t - 1) * D81_SPT * D81_SEC + s * D81_SEC

def write_sec(img, t, s, data):
    off = d81_off(t, s)
    img[off:off + D81_SEC] = data[:D81_SEC].ljust(D81_SEC, b'\x00')

def make_petscii(s, length=16):
    result = bytearray()
    for c in s.upper():
        if 'A' <= c <= 'Z': result.append(0xC1 + (ord(c) - ord('A')))
        elif '0' <= c <= '9': result.append(0xB0 + (ord(c) - ord('0')))
        elif c == '-': result.append(0x2E)
        elif c == '.': result.append(0x2E)
        elif c == ' ': result.append(0x20)
        else: result.append(ord(c) & 0x7F)
    while len(result) < length:
        result.append(0xA0)
    return bytes(result[:length])

# ── BAM ───────────────────────────────────────────────────────────────
def bam_init():
    """Return (bam1, bam2) as bytearrays for D81 BAM sectors."""
    bam1 = bytearray(D81_SEC)
    bam2 = bytearray(D81_SEC)
    # Each BAM sector: track entries at offset 16
    # Each entry: 1 byte free count + 5 bytes bitmap (40 bits, sector 0 = bit 0 of byte 1)
    for t in range(1, 41):
        bam1[16 + (t - 1) * 6] = D81_SPT
        bam1[16 + (t - 1) * 6 + 1:16 + (t - 1) * 6 + 6] = (0xFFFFF).to_bytes(5, 'little')
    for t in range(1, 41):
        bam2[16 + (t - 1) * 6] = D81_SPT
        bam2[16 + (t - 1) * 6 + 1:16 + (t - 1) * 6 + 6] = (0xFFFFF).to_bytes(5, 'little')
    return bam1, bam2

def bam_get_entry(bam, track):
    off = 16 + (track - 1) * 6
    fc = bam[off]
    bm = int.from_bytes(bam[off + 1:off + 6], 'little')
    return fc, bm

def bam_set_entry(bam, track, fc, bm):
    off = 16 + (track - 1) * 6
    bam[off] = fc
    bam[off + 1:off + 6] = bm.to_bytes(5, 'little')

def bam_mark_used(bam, track, sector):
    fc, bm = bam_get_entry(bam, track)
    if sector < 0 or sector >= D81_SPT:
        return
    bit = 1 << sector
    if bm & bit:
        bm &= ~bit
        fc -= 1
    bam_set_entry(bam, track, fc, bm)

def bam_alloc_sectors(bam1, bam2, count, exclude_tracks=None):
    """Allocate contiguous sectors. Returns list of (t,s)."""
    if exclude_tracks is None:
        exclude_tracks = {40}
    found = []
    for t in range(1, D81_TRACKS + 1):
        if t in exclude_tracks:
            continue
        bam = bam1 if t <= 40 else bam2
        fc, bm = bam_get_entry(bam, t if t <= 40 else t - 40)
        for s in range(D81_SPT):
            if len(found) >= count:
                return found
            if bm & (1 << s):
                found.append((t, s))
                bam_mark_used(bam, t if t <= 40 else t - 40, s)
    return found

# ── Directory ─────────────────────────────────────────────────────────
def init_directory(img, bam1):
    """Initialize directory on T40 S3+ with chain links, mark used in BAM."""
    # T40 S0: disk header
    hdr = bytearray(D81_SEC)
    hdr[0] = 40  # first directory sector track
    hdr[1] = 3   # first directory sector sector
    hdr[2:18] = make_petscii("UCSD-PASCAL")
    hdr[18:20] = b'\xa0\xa0'  # disk ID (use spaces)
    hdr[20:22] = b'3D'  # DOS type
    write_sec(img, 40, 0, hdr)
    bam_mark_used(bam1, 40, 0)
    bam_mark_used(bam1, 40, 3)  # first dir sector

    # 5 directory sectors at T40 S3-S7
    for i in range(5):
        sec = bytearray(D81_SEC)
        s = 3 + i
        if s < 7:
            sec[0] = 40
            sec[1] = s + 1
        else:
            sec[0] = 0
            sec[1] = 0
        write_sec(img, 40, s, sec)
        bam_mark_used(bam1, 40, s)

    # Mark BAM sectors themselves
    bam_mark_used(bam1, 40, 1)
    bam_mark_used(bam1, 40, 2)

def add_dir_entry(img, name, start_t, start_s, num_blocks, filetype=0x82):
    """Add a directory entry. filetype: 0x82=PRG (closed)."""
    t, s = 40, 3  # first dir sector
    seen = set()
    while t and (t, s) not in seen:
        seen.add((t, s))
        sec = bytearray(img[d81_off(t, s):d81_off(t, s) + D81_SEC])
        for i in range(16):
            off = 2 + i * 32
            if sec[off] == 0:  # empty slot
                ent = bytearray(32)
                ent[0] = filetype  # closed PRG
                ent[1] = start_t
                ent[2] = start_s
                ent[3:19] = make_petscii(name)
                ent[28] = num_blocks & 0xFF
                ent[29] = (num_blocks >> 8) & 0xFF
                sec[off:off + 32] = ent
                write_sec(img, t, s, sec)
                return True
        t, s = sec[0], sec[1]
    return False

# ── Main ──────────────────────────────────────────────────────────────
def main():
    # Read D80 and extract SYSTEM.COMODORE
    print("Reading D80...")
    with open(D80_PATH, "rb") as f:
        d80 = f.read()

    print("Extracting PASCAL1...")
    p1 = extract_rel(d80, 38, 14)
    print(f"  {len(p1)} bytes")

    comodore_data = p1[:COMODORE_SIZE]
    print(f"SYSTEM.COMODORE: {len(comodore_data)} bytes")

    # Read PRIBOOT
    with open(PRIBOOT_PATH, "rb") as f:
        raw_priboot = f.read()
    # PRG: first 2 bytes are load address, rest is file data
    priboot_data = raw_priboot[2:]
    print(f"PRIBOOT: {len(priboot_data)} bytes data ({len(raw_priboot)} raw)")

    # Create empty D81 image
    img = bytearray(D81_SIZE)

    # Initialize BAM
    bam1, bam2 = bam_init()

    # Write BAM sectors (will update allocation later)
    write_sec(img, 40, 1, bam1)
    write_sec(img, 40, 2, bam2)

    # Initialize directory
    init_directory(img, bam1)

    # Write PRIBOOT data (no load addr prefix)
    priboot_blocks = bam_alloc_sectors(bam1, bam2, (len(priboot_data) + D81_SEC - 1) // D81_SEC)
    write_prg_file(img, priboot_data, priboot_blocks)

    # Write SYSTEM.COMODORE data
    comodore_blocks = bam_alloc_sectors(bam1, bam2, (len(comodore_data) + D81_SEC - 1) // D81_SEC)
    write_prg_file(img, comodore_data, comodore_blocks)

    # Add directory entries
    add_dir_entry(img, "PRIBOOT", priboot_blocks[0][0], priboot_blocks[0][1],
                  len(priboot_blocks), 0x82)
    add_dir_entry(img, "SYSTEM.COMODORE", comodore_blocks[0][0], comodore_blocks[0][1],
                  len(comodore_blocks), 0x82)

    # Update BAM sectors with final allocation
    write_sec(img, 40, 1, bam1)
    write_sec(img, 40, 2, bam2)

    print(f"PRIBOOT: {len(priboot_blocks)} blocks starting T{priboot_blocks[0][0]} S{priboot_blocks[0][1]}")
    print(f"SYSTEM.COMODORE: {len(comodore_blocks)} blocks starting T{comodore_blocks[0][0]} S{comodore_blocks[0][1]}")

    # Write image
    with open(D81_PATH, "wb") as f:
        f.write(img)

    print(f"Written {D81_PATH}")
    print(f"D81: {1640 - (sum(bam1[16 + i*6] for i in range(40)) + sum(bam2[16 + i*6] for i in range(40)))} blocks used, "
          f"{sum(bam1[16 + i*6] for i in range(40)) + sum(bam2[16 + i*6] for i in range(40))} free")

def write_prg_file(img, data, blocks):
    """Write data into allocated blocks. First block uses offset 0 (no load addr header)."""
    # D81: each sector (512 bytes) is linked via the last 2 bytes of the sector
    # Next track at offset 0x1FE, next sector at 0x1FF
    for i, (t, s) in enumerate(blocks):
        off = i * D81_SEC
        chunk = data[off:off + D81_SEC]
        sec = bytearray(chunk)
        if len(chunk) < D81_SEC:
            sec = bytearray(chunk) + b'\x00' * (D81_SEC - len(chunk))
        # Set next track/sector pointer (last 2 bytes)
        if i < len(blocks) - 1:
            nt, ns = blocks[i + 1]
            sec[0x1FE] = nt
            sec[0x1FF] = ns
        else:
            sec[0x1FE] = 0
            sec[0x1FF] = 0
        write_sec(img, t, s, sec)

if __name__ == "__main__":
    main()
