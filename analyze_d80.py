#!/usr/bin/env python3
"""Analyze a D80 disk image (Commodore 8050 drive)."""

DISK_PATH = "/root/ai/ucsd-c128/UTIL-D1.D80"

# Track layout: T1-39=29, T40-53=27, T54-64=25, T65-77=23
SECTORS_PER_TRACK = {}
for t in range(1, 78):
    if t <= 39:
        SECTORS_PER_TRACK[t] = 29
    elif t <= 53:
        SECTORS_PER_TRACK[t] = 27
    elif t <= 64:
        SECTORS_PER_TRACK[t] = 25
    else:
        SECTORS_PER_TRACK[t] = 23

TOTAL_SECTORS = sum(SECTORS_PER_TRACK.values())
TOTAL_BYTES = TOTAL_SECTORS * 256

# 8050 file types: 0=DEL, 1=SEQ, 2=PRG, 3=USR, 4=REL
FILETYPE_NAMES = {
    0x00: "DEL", 0x01: "SEQ", 0x02: "PRG",
    0x03: "USR", 0x04: "REL",
}


def track_sector_offset(track: int, sector: int) -> int | None:
    """Compute byte offset in the D80 image for a given track and sector."""
    if track < 1 or track > 77:
        return None
    nsec = SECTORS_PER_TRACK.get(track)
    if nsec is None or sector < 0 or sector >= nsec:
        return None
    offset = sum(SECTORS_PER_TRACK[t] for t in range(1, track)) * 256 + sector * 256
    return offset


def filetype_name(t: int) -> str:
    """Return the file type name from the type byte.
    8050 encoding: 0=DEL, 1=SEQ, 2=PRG, 3=USR, 4=REL
    Bit 7 set = closed/allocated.
    """
    base = t & 0x0f
    name = FILETYPE_NAMES.get(base, f"0x{base:02x}")
    if t & 0x80:
        name += "*"  # closed/allocated
    return name


def format_petscii(data: bytes) -> str:
    """Convert PETSCII bytes to a readable string.
    PETSCII uppercase A-Z = 0xC1-0xDA, digits = 0xB0-0xB9.
    Shift-space (0xA0) -> space. High-bit-set chars mask to ASCII.
    """
    result = []
    for b in data:
        if b == 0xa0:
            result.append(" ")
        elif 0xc1 <= b <= 0xda:  # uppercase A-Z (PETSCII)
            result.append(chr(b & 0x7f))
        elif 0xb0 <= b <= 0xb9:  # digits 0-9 (PETSCII)
            result.append(chr(b & 0x7f))
        elif 0x41 <= b <= 0x5a:  # uppercase A-Z (plain ASCII)
            result.append(chr(b))
        elif 0x30 <= b <= 0x39:  # digits 0-9 (plain ASCII)
            result.append(chr(b))
        elif 0x20 <= b <= 0x2f or 0x3a <= b <= 0x40 or 0x5b <= b <= 0x7e:
            result.append(chr(b))  # punctuation
        else:
            result.append(".")
    return "".join(result).rstrip()


def main():
    with open(DISK_PATH, "rb") as f:
        img = f.read()

    print("=" * 70)
    print("D80 Disk Image Analysis")
    print("=" * 70)
    print(f"File: {DISK_PATH}")
    print(f"Size: {len(img)} bytes ({len(img) // 256} sectors)")
    print(f"Track layout: 77 tracks, variable sectors/track")
    print(f"  Tracks  1-39: 29 sectors/track")
    print(f"  Tracks 40-53: 27 sectors/track")
    print(f"  Tracks 54-64: 25 sectors/track")
    print(f"  Tracks 65-77: 23 sectors/track")
    print(f"Total capacity: {TOTAL_SECTORS} sectors = {TOTAL_BYTES} bytes")

    # ── Task 1: Offset calculation ──────────────────────────────────
    print("\n" + "=" * 70)
    print("TASK 1: Track/Sector Offset Calculation")
    print("=" * 70)
    for t, s in [(1, 0), (1, 28), (39, 0), (39, 1), (40, 0), (53, 26), (54, 0), (64, 24), (65, 0), (77, 22)]:
        off = track_sector_offset(t, s)
        if off is not None:
            print(f"  T{t:2d} S{s:2d} -> offset {off:7d} (0x{off:06x})")

    # ── Task 2: BAM (Block Availability Map) ────────────────────────
    print("\n" + "=" * 70)
    print("TASK 2 & 6: Block Availability Map (BAM)")
    print("=" * 70)
    print("BAM location: Track 38, sectors 0 and 3")
    print()

    for bam_track, bam_sector, label in [(38, 0, "BAM Sector 0 (tracks 1-50)"),
                                          (38, 3, "BAM Sector 1 (tracks 51-77)")]:
        off = track_sector_offset(bam_track, bam_sector)
        bam = img[off:off + 256]

        next_t = bam[0]
        next_s = bam[1]
        dos_ver = bam[2]
        low_track = bam[4]
        high_plus1 = bam[5]

        print(f"--- {label} ---")
        print(f"  Location: T{bam_track} S{bam_sector}")
        print(f"  Next link: T{next_t} S{next_s}")
        print(f"  DOS version: {dos_ver} (0x{dos_ver:02x} = '{chr(dos_ver) if 32 <= dos_ver < 127 else '?'}')")
        print(f"  Covers tracks: {low_track} to {high_plus1 - 1}")

        total_free = 0
        total_used = 0
        shown = 0
        full_skipped = 0
        for track in range(low_track, high_plus1):
            entry_ofs = 6 + (track - low_track) * 5
            if entry_ofs + 5 > 256:
                break
            free_cnt = bam[entry_ofs]
            bitmap_bytes = bam[entry_ofs + 1:entry_ofs + 5]
            bitmap = int.from_bytes(bitmap_bytes, "little")

            max_sectors = SECTORS_PER_TRACK.get(track, 0)
            used_sectors = [s for s in range(max_sectors) if not (bitmap & (1 << s))]
            total_free += free_cnt
            total_used += max_sectors - free_cnt

            is_interesting = (0 < free_cnt < max_sectors or track in (38, 39))
            if is_interesting:
                if full_skipped:
                    print(f"  ... ({full_skipped} full tracks omitted)")
                    full_skipped = 0
                print(f"  Track {track:2d} ({max_sectors:2d} sectors): "
                      f"{free_cnt:2d} free, bitmap=0x{bitmap:08x}", end="")
                if used_sectors and free_cnt != max_sectors:
                    s_list = ",".join(str(s) for s in used_sectors[:10])
                    if len(used_sectors) > 10:
                        s_list += f"... (+{len(used_sectors) - 10} more)"
                    print(f"  used sectors: [{s_list}]", end="")
                print()
                shown += 1
            else:
                full_skipped += 1

        if full_skipped:
            print(f"  ... ({full_skipped} full tracks omitted)")

        print(f"  Tracks shown: {shown}, Total free: {total_free}, "
              f"Total used: {total_used}")
        print()

    # ── Task 3 & 4: Directory Entries ───────────────────────────────
    print("=" * 70)
    print("TASK 3 & 4: Directory Entries")
    print("=" * 70)

    # Follow directory chain
    t, s = 39, 0  # start at directory header
    seen = set()
    all_entries = []

    while t != 0 and (t, s) not in seen:
        seen.add((t, s))
        off = track_sector_offset(t, s)
        if off is None:
            print(f"  Invalid chain link: T{t} S{s}")
            break
        data = img[off:off + 256]

        if t == 39 and s == 0:
            # Directory header
            header_next_t = data[0]
            header_next_s = data[1]
            dos_ver = data[2]
            disk_name_raw = bytes(data[6:22])
            disk_id_raw = bytes(data[24:26])
            dos_type = bytes(data[27:29])

            print(f"Directory header at T{t} S{s}:")
            print(f"  Chain to first BAM: T{data[0]} S{data[1]}")
            print(f"  DOS version: {dos_ver} (0x{dos_ver:02x} = '{chr(dos_ver) if 32 <= dos_ver < 127 else '?'}')")
            print(f"  Disk name: \"{format_petscii(disk_name_raw)}\"")
            print(f"  Disk ID: \"{format_petscii(disk_id_raw)}\"")
            print(f"  DOS type: \"{format_petscii(dos_type)}\"")
            t, s = header_next_t, header_next_s
            continue

        if off != track_sector_offset(38, 0) and off != track_sector_offset(38, 3):
            # This is a directory entry sector (not BAM, not header)
            next_t = data[0]
            next_s = data[1]
            print(f"\nDirectory sector at T{t} S{s} -> next: T{next_t} S{next_s}")

            for i in range(7):  # 7 entries per sector
                entry_ofs = 2 + i * 32
                entry = data[entry_ofs:entry_ofs + 32]
                if entry[0] == 0:
                    continue  # empty/unused entry

                filetype = entry[0]
                start_t = entry[1]
                start_s = entry[2]
                filename = bytes(entry[3:19])
                rel_t = entry[19]
                rel_s = entry[20]
                rec_len = entry[21]
                size = entry[28] + entry[29] * 256

                fname = format_petscii(filename)
                ftype_str = filetype_name(filetype)

                print(f"  File: \"{fname:16s}\"  type={ftype_str:4s}  "
                      f"start=T{start_t:2d} S{start_s:2d}  size={size:4d} blocks", end="")
                if filetype & 0x0f == 0x04:  # REL file
                    print(f"  REL: side=T{rel_t} S{rel_s}  rec_len={rec_len}", end="")
                print()

                all_entries.append({
                    "filename": fname,
                    "filetype": filetype,
                    "start_t": start_t,
                    "start_s": start_s,
                    "rel_t": rel_t,
                    "rel_s": rel_s,
                    "rec_len": rec_len,
                    "size": size,
                })
            t, s = next_t, next_s
        else:
            t, s = data[0], data[1]

    total_dir_blocks = sum(e["size"] for e in all_entries)
    print(f"\n  Total directory entries: {len(all_entries)}")
    print(f"  Total blocks used by files: {total_dir_blocks}")

    # ── Task 5: REL files ───────────────────────────────────────────
    print("\n" + "=" * 70)
    print("TASK 5: REL File Side Sector Chains")
    print("=" * 70)

    rel_files = [e for e in all_entries if (e["filetype"] & 0x0f) == 0x04]

    for rf in rel_files:
        print(f"\n--- REL file: \"{rf['filename']}\" ---")
        print(f"  First side sector: T{rf['rel_t']} S{rf['rel_s']}")
        print(f"  Record length: {rf['rec_len']}")
        print(f"  Size: {rf['size']} blocks = {rf['size'] * 256} bytes")

        # Follow the side sector chain
        side_t, side_s = rf["rel_t"], rf["rel_s"]
        side_num = 0
        total_data_pointers = 0
        seen_sides = set()

        while side_t != 0 and (side_t, side_s) not in seen_sides:
            seen_sides.add((side_t, side_s))
            off = track_sector_offset(side_t, side_s)
            if off is None:
                print(f"  ERROR: Invalid side sector T{side_t} S{side_s}")
                break
            data = img[off:off + 256]

            next_side_t = data[0]
            next_side_s = data[1]
            seq_num = data[2]
            rec_len_from_sector = data[3]

            pointers = []
            for j in range(4, 256, 2):
                pt = data[j]
                ps = data[j + 1]
                if pt == 0 and ps == 0:
                    break
                pointers.append((pt, ps))
            total_data_pointers += len(pointers)

            print(f"  Side sector {side_num} at T{side_t} S{side_s}:")
            print(f"    Next side: T{next_side_t} S{next_side_s}")
            print(f"    Sequence: {seq_num}, Record length: {rec_len_from_sector}")
            print(f"    Data block pointers: {len(pointers)}")
            # Show first few data pointers
            if pointers:
                first_few = pointers[:6]
                print(f"    First 6 pointers: {', '.join(f'T{p[0]} S{p[1]}' for p in first_few)}", end="")
                if len(pointers) > 6:
                    print(f" ... (+{len(pointers) - 6} more)", end="")
                print()
                if side_num == 0:
                    print("    (Note: first 6 pointers are side sector chain references, "
                          "not data blocks)")

            side_t, side_s = next_side_t, next_side_s
            side_num += 1

        print(f"  Total side sectors: {side_num}")
        print(f"  Total data block pointers across all side sectors: {total_data_pointers}")
        print(f"  File claims {rf['size']} blocks; side sectors reference {total_data_pointers} data blocks")

        # Verify: follow the actual data chain from the first start track/sector
        data_t, data_s = rf["start_t"], rf["start_s"]
        if data_t != 0:
            chain_len = 0
            seen_chain = set()
            while data_t != 0 and (data_t, data_s) not in seen_chain:
                seen_chain.add((data_t, data_s))
                off = track_sector_offset(data_t, data_s)
                if off is None:
                    break
                d = img[off:off + 256]
                data_t, data_s = d[0], d[1]
                chain_len += 1
                if chain_len > rf["size"]:
                    break
            print(f"  Data chain length from start block: {chain_len} blocks "
                  f"(expected {rf['size']})")


if __name__ == "__main__":
    main()
