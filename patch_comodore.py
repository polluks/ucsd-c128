#!/usr/bin/env python3
"""Patch SYSTEM.COMODORE serial I/O driver for C128 KERNAL compatibility.

Replaces the bit-banged IEEE-488 PIA/VIA serial driver at $021D-$02FF
with C128 KERNAL vector calls (CIOUT, ACPTR, LISTN, UNLSN, UNTLK, SETTMO).
"""

import struct

with open('/root/ai/ucsd-c128/SYSTEM.COMODORE', 'rb') as f:
    com = bytearray(f.read())

BASE = 0x6009

# C128 KERNAL vectors
KRN_LISTN  = 0xFFEA   # Send LISTEN : A = device number
KRN_TALK   = 0xFFED   # Send TALK   : A = device number
KRN_CIOUT  = 0xFFE1   # Send byte   : A = byte
KRN_ACPTR  = 0xFFDE   # Read byte   : returns A = byte
KRN_UNLSN  = 0xFFE4   # Send UNLISTEN
KRN_UNTLK  = 0xFFE7   # Send UNTALK
KRN_SETTMO = 0xFFDB   # Set timeout : A = timeout value
KRN_READST = 0xFFB7   # Read I/O status : returns A = status

# ── ser_output at file offset $021F (mem $6228) ──────────────────────
# Entry: A = byte to send
# If zp_14 ($14) != 0, LISTEN device 8 + SA 15, then CIOUT byte
# Clears zp_14 before return
ser_output = bytes([
    0x48,                 # PHA                     ; save byte
    0xA5, 0x14,           # LDA zp_14               ; check device-address flag
    0xF0, 0x0A,           # BEQ send_out            ; if 0, just send
    0xA9, 0x08,           # LDA #$08                ; device 8
    0x20, 0xEA, 0xFF,     # JSR KRN_LISTN           ; LISTEN #8
    0xA9, 0x6F,           # LDA #$6F                ; SA 15 (open channel)
    0x20, 0xE1, 0xFF,     # JSR KRN_CIOUT           ; send SA
                          # send_out:
    0x68,                 # PLA                     ; restore byte
    0x85, 0x13,           # STA zp_13               ; save temp
    0x20, 0xE1, 0xFF,     # JSR KRN_CIOUT           ; send byte via serial
    0xA9, 0x00,           # LDA #$00
    0x85, 0x14,           # STA zp_14               ; clear flag
    0x60,                 # RTS
])

# ── ser_input_bit at file offset $0257 (mem $6260) ────────────────────
# Original: bit-by-bit output continuation of ser_output.
# With KERNAL CIOUT the whole byte is sent atomically, so unused.
# Keep as RTS for safety in case something jumps here.
ser_input_bit = bytes([
    0x60,                 # RTS
])

# ── ser_control at file offset $028F (mem $6298) ──────────────────────
# Original: set baud rate / serial handshake mode.
# For KERNAL: just set timeout value.  If A had any significance, pass it.
# The original entry probably had A = timeout or mode. We'll pass it to SETTMO.
ser_control = bytes([
    0x20, 0xDB, 0xFF,     # JSR KRN_SETTMO          ; set timeout from A
    0x60,                 # RTS
])

# ── ser_input at file offset $02BF (mem $62C8) ───────────────────────
# Entry: returns byte in A, CLC on success
# Caller must have already issued TALK to the device.
# IOW: ACPTR reads a byte from the current TALK-addressed device.
ser_input = bytes([
    0x20, 0xDE, 0xFF,     # JSR KRN_ACPTR           ; read byte
    0x18,                 # CLC                     ; convention: no error
    0x60,                 # RTS
])

# ── ser_close at file offset $02F6 (mem $62FF) ───────────────────────
# Release the serial bus, SEC on error.
ser_close = bytes([
    0x20, 0xE4, 0xFF,     # JSR KRN_UNLSN           ; send UNLISTEN
    0x20, 0xE7, 0xFF,     # JSR KRN_UNTLK           ; send UNTALK
    0x38,                 # SEC                     ; convention: error flag
    0x60,                 # RTS
])

# ── Build replacement region (file $021D-$02FF, 227 bytes) ──────────
PATCH_START = 0x021D
PATCH_END   = 0x0300

region = bytearray(227)   # all zeros initially

def place(data, offset):
    """Place `data` at file-offset `offset` (relative to file start)."""
    off = offset - PATCH_START
    region[off:off + len(data)] = data

place(ser_output,     0x021F)
place(ser_input_bit,  0x0257)
place(ser_control,    0x028F)
place(ser_input,      0x02BF)
place(ser_close,      0x02F6)

# Fill everything else with NOP ($EA)
for i in range(227):
    if region[i] == 0:
        region[i] = 0xEA

# NOP-fill the gap between ser_output and ser_input_bit
# Already done above (zero bytes -> NOP)

total_size = len(region)
size_str = f"Replacement region: {total_size} bytes ({PATCH_START:04X}-{PATCH_END-1:04X})"
print(size_str)

# Show function sizes and positions
for name, fn in [("ser_output", ser_output), ("ser_input_bit", ser_input_bit),
                  ("ser_control", ser_control), ("ser_input", ser_input),
                  ("ser_close", ser_close)]:
    print(f"  {name:15s} at ${PATCH_START + region.find(fn):04X} ({len(fn):2d} bytes)")
    
# ── Apply patch ──────────────────────────────────────────────────────
com[PATCH_START:PATCH_END] = region

with open('/root/ai/ucsd-c128/SYSTEM.COMODORE', 'wb') as f:
    f.write(com)

print(f"\nPatched SYSTEM.COMODORE ({len(com)} bytes)")

# ── Verify ────────────────────────────────────────────────────────────
print("\n=== Verification ===")
with open('/root/ai/ucsd-c128/SYSTEM.COMODORE', 'rb') as f:
    patched = f.read()

for name, ofs in [("ser_output", 0x021F), ("ser_input_bit", 0x0257),
                   ("ser_control", 0x028F), ("ser_input", 0x02BF),
                   ("ser_close", 0x02F6)]:
    chunk = patched[ofs:ofs+16]
    hex_str = ' '.join(f'{b:02x}' for b in chunk)
    ascii_str = ''.join(chr(b) if 32 <= b < 127 else '.' for b in chunk)
    print(f"  {name:15s} ${ofs:04X}: {hex_str}  {ascii_str}")
