# AGENTS.md — Session Context

## Goal
Create a bootable C128 p-System D64 from UTIL-D1.D80 PASCAL1 partition source, using direct raw sectors (no CBM DOS file overhead) for the UCSD volume data.

## Key Decisions
- **Storage of PASCAL1**: Raw sector chain on D64, 256 bytes/sector with 2-byte T/S link (254 data bytes/sector). No CBM DOS directory entry.
- **Boot mechanism**: C128 `BOOT` command only (T1 S0 with CBM magic). C64 auto-boot disabled (DOS version $00).
- **No PRG files**: Raw chain has no CBM DOS file overhead. No LOADER PRG, no directory entries.
- **PASCAL1 data**: 171704 bytes, 676 sectors (254 bytes/sector). Stored as sector chain at T1 S1+.
- **PASCAL2/PASCAL3 IGNORED**: Separate 8050 partitions, not relevant for D64.
- **BAM**: DOS version $41 (auto-boot), disk ID "00" (write-protect), disk label "p-system c128".

## Architecture
```
x128 BOOT:  T1 S0 ($0B00) → CBM magic → boot ML → read PASCAL1 chain → JMP $6000
C64:        BAM has auto-boot bit ($41) but no stage-1 code — likely crashes
```

## Memory Layout
- PASCAL1 loaded at $6000 (confirmed by PRIBOOT: `JMP $6000`)
- Entry point: $6000 contains `JMP $63A3` — offset $03A3 into volume, $39A into COMODORE
- COMODORE base: $6009 (da65 info), size 15872 bytes ($3E00)
- Boot ML runs at $0B14 (T1 S0 offset 20, C128 loads to $0B00)
- Zero page: $FB-$FC = dest ptr, $FD = track, $FE = sector

## Disk Layout
- T1 S0: C128 boot sector (CBM magic + boot ML, 218 bytes)
- T18 S0: BAM (DOS version $41, disk ID "00", disk label "p-system c128")
- T18 S1-S4: Empty directory chain
- T1 S1+: PASCAL1 raw data sector chain (676 sectors)

## Boot ML (218 bytes at T1 S0 offset 8)
- Uses KERNAL at standard C64/C128 vectors: SETLFS=$FFBA, OPEN=$FFC0, CHKOUT=$FFC9, CHROUT=$FFD2, CLRCHN=$FFCC, CHKIN=$FFC6, CHRIN=$FFCF, CLOSE=$FFC3
- OPEN 15,8,15 (command channel) + OPEN 2,8,2 (data channel)
- Sector loop:
  1. CHKOUT 15, send "U1:0,0," + B2DEC(track) + "," + B2DEC(sector) + CR, CLRCHN
  2. CHKIN 2, read T/S link (2 bytes) into $FD/$FE, read 254 data bytes to dest
  3. Advance dest by 254, loop if track != 0
  4. CLOSE 15, CLOSE 2, JMP $6000
- B2DEC: 6502 div-by-10 via repeated subtraction (25 bytes)
- Error handler: CLOSE both channels, RTS (back to BASIC)

## Fixed Bugs
- **C128 load address**: Boot ML was assembled for $0700, but C128 loads T1 S0 to $0B00. Changed ML_BASE from 0x071A to 0x0B09.
- **B2DEC JSR targets**: Needed absolute address ($071A + offset), not blob offset (was JSR $00C1, fixed to JSR $07DA, then $0BDA, now $0BC9)
- **BNE read loop**: Off-by-one in branch offset formula (was `len+1`, fixed to `len+2`)
- **ROM filename scan**: C128 KERNAL `BOOT` routine scans from byte after message null for
  a null-terminated filename. If found (ptr2 > 0), it tries to `LOAD` that file from disk.
  Our boot ML started immediately after the message null, so the ROM scanned through our
  code looking for a null (found `load_addr & 0xFF = $00`), then tried to LOAD gibberish.
  Fix: put TWO null bytes after the sector message — first ends message print, second
  makes the filename scan find EOF immediately (ptr2 = 0), skipping LOAD. code_start = 20.

## PASCAL1 Structure
- First 3 bytes: `4c a3 63` = JMP $63A3 (boot entry into COMODORE)
- SYSTEM.COMODORE starts at volume offset 7
- 512-byte UCSD p-System volume blocks from 254-byte REL sectors

## COMODORE (comodore.info)
- 17 native code regions (serial I/O, p-code interpreter, memory mgmt, disk I/O, etc.)
- 17 p-code/data segments
- Entry at $63A3 (offset $39A from $6009 base)
- Labels for serial I/O functions, CBM 8096 HW regs, C128 KERNAL vectors, zero-page vars

## TODO
- [x] Extract PASCAL1 REL data from D80 (171704 bytes, 676 sectors)
- [x] Build boot ML: KERNAL-based sector chain reader via IEC
- [x] Build C128 boot sector (T1 S0) with CBM magic
- [x] Build BAM sector (T18 S0) with DOS version $00
- [x] Allocate PASCAL1 sector chain (T1 S1+, 676 sectors)
- [x] Verify PASCAL1 data integrity (pass)
- [x] Fix B2DEC JSR and BNE off-by-one bugs in boot ML
- [ ] Test on x128 emulator (BOOT command) — currently returns READY
