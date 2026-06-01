# AGENTS.md — Session Context

## Goal
Create a bootable C128 p-System D64 from UTIL-D1.D80 PASCAL1 partition source, using direct raw sectors (no CBM DOS file overhead) for the UCSD volume data.

## Key Decisions
- **Storage of PASCAL1**: Raw sector chain on D64, 256 bytes/sector with 2-byte T/S link (254 data bytes/sector). No CBM DOS directory entry, no REL/PRG/SEQ overhead.
- **Boot sector**: T18 S0 contains BAM + boot ML code (adapted from PRIBOOT). T1 S0 gets a copy with CBM magic for C128 `BOOT` command.
- **First PRG file**: "LOADER" at $0801, BASIC + embedded ML. x64 `-autostart` loads this and RUNs it. ML reads PASCAL1 raw chain.
- **x128 compatibility**: T1 S0 has CBM magic header. C128 `BOOT` command loads it, stage-2 code reads PASCAL1 same as ML.
- **PASCAL1 data**: 171704 bytes, 676 sectors needed (171704/254). Stored as a sector chain starting at a known T/S, following T/S links.
- **Directory**: Contains only "LOADER" PRG entry. No SYSTEM.* PRG files (those belong inside the PASCAL1 volume, not CBM DOS).
- **PETSCII encoding**: Directory uses ASCII $41-$5A (letters), $30-$39 (digits), $A0 padding. Confirmed by c1541 reference.
- **PASCAL2/PASCAL3 IGNORED**: Only PASCAL1 is relevant. PASCAL2/PASCAL3 are separate 8050 partitions not needed for D64.

## Architecture
```
x64 -autostart:  LOADER PRG ($0801) → BASIC → SYS → ML code → read PASCAL1 chain → JMP $6000
x128 BOOT:       T1 S0 ($0700) → CBM magic → stage-2 code → read PASCAL1 chain → JMP $6000
C64 BOOT:        T18 S0 → stage-1 (90 bytes) → loads T1 S0 → stage-2 → read PASCAL1 → JMP $6000
```

## Memory Layout
- PASCAL1 loaded at $6000 (confirmed by PRIBOOT: `JMP $6000`)
- Entry point: $6000 contains `JMP $63A3` — offset $03A3 into volume, $39A into COMODORE file
- COMODORE base: $6009 (da65 info), size 15872 bytes ($3E00)
- Boot ML position-independent: uses only KERNAL vectors + zero page ($FB-$FE)

## Layout
- T1 S0: Boot sector copy (CBM magic for C128 + stage-2 ML code)
- T18 S0: BAM header + stage-1 boot ML (90 bytes at $08A5-$09FE)
- T18 S1: Directory (LOADER PRG entry only)
- T2 S0+: PASCAL1 raw data sector chain (676 sectors)

## PASCAL1 Structure
- First 4 bytes: `4c a3 63 03` — JMP $63A3 at offset 0 (boot entry into COMODORE)
- SYSTEM.COMODORE found at offset 7 within the volume
- SYSTEM.PASCAL, SYSTEM.COMPILER, etc. are inside the UCSD volume directory (not CBM DOS)
- 512-byte UCSD p-System volume blocks, 254-byte REL sectors from D80

## Boot ML Code Design
- Uses KERNAL SETNAM/SETLFS/OPEN/CLOSE/CHKIN/CHKOUT/CLRCHN/CHROUT/CHRIN (same on C64 and C128)
- For each sector in chain:
  1. Send "U1:0,0,track,sector" via CHROUT to command channel (SA=15)
  2. Read 2 bytes (T/S link) + 254 bytes (data) via CHRIN from data channel (SA=2)
  3. Store 254 bytes at destination ($6000+), advance pointer
- Zero page: $FB-$FC = dest ptr, $FD = current track, $FE = current sector
- B2DEC: binary-to-decimal conversion for track/sector U1 command

## Original D80 References
- D80 has PRIBOOT as BASIC at $0401: `OPEN 1,8,2,"0:PASCAL1,L,254"` then `SYS(1072)`
- ML at $0430 reads the REL file into memory via CBM DOS channel
- PASCAL1 is a REL file with side-sector chain starting at T38 S14, 676 data blocks
- PRIBOOT logic (open file, read records, load memory, jump entry) should go in boot sector
- PASCAL2 (T40 S0) and PASCAL3 (T15 S8) are separate 8050 partitions — IGNORED
- Entry: `JMP $6000` in PRIBOOT ML code loads PASCAL1 at $6000

## TODO
- Write boot ML: sector chain reader via IEC (reusable blob)
- Write PRG "LOADER": BASIC SYS wrapper + embedded ML
- Write T18 S0 boot sector: BAM + stage-1 boot
- Write T1 S0 boot sector: CBM magic + stage-2
- Allocate PASCAL1 chain sectors on D64
- Verify integrity against D80 source
