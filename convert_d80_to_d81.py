#!/usr/bin/env python3
"""Extract SYSTEM.COMODORE (15872-byte segment) from CBM 8096 D80 and write to D81 for C128."""

D80_PATH = "/root/ai/ucsd-c128/UTIL-D1.D80"
D81_PATH = "/root/ai/ucsd-c128/UCSD-PASCAL.D81"

COMODORE_SIZE = 15872  # bytes — real SYSTEM.COMODORE segment

# ── D80 (8050) geometry ───────────────────────────────────────────────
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

# ── D81 (1581) geometry ───────────────────────────────────────────────
D81_SPT = 20
D81_SEC = 512

def d81_off(t, s):
    return (t - 1) * D81_SPT * D81_SEC + s * D81_SEC

def read_sec(img, t, s):
    off = d81_off(t, s)
    return bytearray(img[off:off+D81_SEC])

def write_sec(img, t, s, data):
    off = d81_off(t, s)
    img[off:off+D81_SEC] = data[:D81_SEC]

def make_petscii(name, length=16):
    name = name.upper()
    result = bytearray()
    for c in name:
        if 'A' <= c <= 'Z':
            result.append(0xC1 + (ord(c) - ord('A')))
        elif '0' <= c <= '9':
            result.append(0xB0 + (ord(c) - ord('0')))
        elif c == '-':
            result.append(0x2D)
        elif c == '.':
            result.append(0x2E)
        else:
            result.append(ord(c) & 0x7F)
    while len(result) < length:
        result.append(0xA0)
    return bytes(result[:length])

def bam_sector_is_initialized(bam_sec):
    return any(b != 0 for b in bam_sec[2:8])

def bam_get_free_fc_bm(bam_sec, track):
    entry_off = 16 + (track - 1) * 6
    fc = bam_sec[entry_off]
    bm = int.from_bytes(bam_sec[entry_off+1:entry_off+6], 'little')
    initialized = bam_sector_is_initialized(bam_sec)
    if not initialized and fc == 0 and bm == 0:
        fc = 40
        bm = 0xFFFFFFFFFF
    return fc, bm

def bam_mark_used(bam_sec, track, sector):
    entry_off = 16 + (track - 1) * 6
    fc = bam_sec[entry_off]
    bm = int.from_bytes(bam_sec[entry_off+1:entry_off+6], 'little')
    initialized = bam_sector_is_initialized(bam_sec)
    if not initialized and fc == 0 and bm == 0:
        fc = 40
        bm = 0xFFFFFFFFFF
    for half in [sector * 2, sector * 2 + 1]:
        if bm & (1 << half):
            bm &= ~(1 << half)
            fc -= 1
    bam_sec[entry_off] = fc
    bam_sec[entry_off+1:entry_off+6] = bm.to_bytes(5, 'little')

def find_free_blocks(bam_s1, bam_s2, count):
    found = []
    for t in range(1, 81):
        if t in (39, 40):
            continue
        sec = bam_s1 if t <= 40 else bam_s2
        toff = t if t <= 40 else t - 40
        fc, bm = bam_get_free_fc_bm(sec, toff)
        for s in range(D81_SPT):
            if len(found) >= count:
                return found
            h1, h2 = s * 2, s * 2 + 1
            if (bm & (1 << h1)) and (bm & (1 << h2)):
                found.append((t, s))
    return found

def add_directory_entry(img, name, start_t, start_s, rec_len, num_blocks, filetype):
    seen = set()
    t, s = 40, 0
    while t != 0 and (t, s) not in seen:
        seen.add((t, s))
        sec = read_sec(img, t, s)
        nt, ns = sec[0], sec[1]
        if t == 40 and s == 0:
            t, s = nt, ns
            continue
        for i in range(8):
            entry_off = 2 + i * 32
            if sec[entry_off] == 0:
                ent = bytearray(32)
                ent[0] = filetype
                ent[1] = start_t
                ent[2] = start_s
                ent[3:19] = make_petscii(name, 16)
                ent[19] = start_t if filetype == 0x84 else 0
                ent[20] = start_s if filetype == 0x84 else 0
                ent[21] = rec_len if filetype == 0x84 else 0
                ent[28] = num_blocks & 0xFF
                ent[29] = (num_blocks >> 8) & 0xFF
                sec[entry_off:entry_off+32] = ent
                write_sec(img, t, s, sec)
                return True
        t, s = nt, ns
    return False

def main():
    print("Reading D80...")
    with open(D80_PATH, "rb") as f:
        d80 = f.read()

    print("Extracting PASCAL1...")
    p1 = extract_rel(d80, 38, 14)
    print(f"  {len(p1)} bytes")

    # Take only the first 15872 bytes = SYSTEM.COMODORE segment
    system_comodore = p1[:COMODORE_SIZE]
    print(f"SYSTEM.COMODORE segment: {len(system_comodore)} bytes")

    print(f"\nReading {D81_PATH}...")
    with open(D81_PATH, "rb") as f:
        d81 = bytearray(f.read())

    bam_s1 = read_sec(d81, 40, 1)
    bam_s2 = read_sec(d81, 40, 2)

    # Reserve system tracks 39 and 40 in BAM
    for t in [39, 40]:
        entry_off = 16 + (t - 1) * 6
        bam_s1[entry_off] = 0
        bam_s1[entry_off+1:entry_off+6] = b'\x00\x00\x00\x00\x00'

    data_blocks = (len(system_comodore) + D81_SEC - 1) // D81_SEC
    print(f"Need {data_blocks} data blocks (512-byte sectors)")

    fb = find_free_blocks(bam_s1, bam_s2, data_blocks)
    if len(fb) < data_blocks:
        print(f"ERROR: Only {len(fb)} free blocks, need {data_blocks}")
        return

    dblks = fb[:data_blocks]
    print(f"Writing {data_blocks} data blocks starting T{dblks[0][0]} S{dblks[0][1]}...")

    for i, (t, s) in enumerate(dblks):
        off = i * D81_SEC
        chunk = system_comodore[off:off + D81_SEC].ljust(D81_SEC, b'\x00')
        write_sec(d81, t, s, chunk)

    for t, s in dblks:
        bam = bam_s1 if t <= 40 else bam_s2
        toff = t if t <= 40 else t - 40
        bam_mark_used(bam, toff, s)

    for t in [39, 40]:
        max_s = 20
        for s in range(max_s):
            bam = bam_s1 if t <= 40 else bam_s2
            toff = t if t <= 40 else t - 40
            bam_mark_used(bam, toff, s)

    write_sec(d81, 40, 1, bam_s1)
    write_sec(d81, 40, 2, bam_s2)

    hdr = read_sec(d81, 40, 0)
    if hdr[0] == 40 and hdr[1] == 3:
        hdr[0] = 39
        hdr[1] = 0
        write_sec(d81, 40, 0, hdr)

    dir_sectors = []
    for s in range(5):
        sec = read_sec(d81, 39, s)
        if s < 4:
            sec[0] = 39
            sec[1] = s + 1
        else:
            sec[0] = 0
            sec[1] = 0
        write_sec(d81, 39, s, sec)

    ok = add_directory_entry(d81, "SYSTEM.COMODORE",
                             dblks[0][0], dblks[0][1],
                             0, data_blocks, 0x82)
    if ok:
        print("Directory entry added: SYSTEM.COMODORE (PRG)")
    else:
        print("ERROR: No directory slot!")

    print(f"\nWriting {D81_PATH}...")
    with open(D81_PATH, "wb") as f:
        f.write(d81)

    print("Done!")

if __name__ == "__main__":
    main()
