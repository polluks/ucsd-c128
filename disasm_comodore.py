"""Comprehensive 6502 disassembly of SYSTEM.COMODORE from pascal1.bin."""
import struct

with open('/root/ai/ucsd-c128/pascal1.bin', 'rb') as f:
    p1 = f.read()

com = p1[:15872]
print(f"SYSTEM.COMODORE: {len(com)} bytes")
print()

opcodes = {
    0x00: 'BRK', 0x01: 'ORA ($%02x,X)', 0x05: 'ORA $%02x', 0x06: 'ASL $%02x',
    0x08: 'PHP', 0x09: 'ORA #$%02x', 0x0A: 'ASL A', 0x0D: 'ORA $%02x%02x',
    0x0E: 'ASL $%02x%02x',
    0x10: 'BPL $%04x', 0x11: 'ORA ($%02x),Y', 0x15: 'ORA $%02x,X', 0x16: 'ASL $%02x,X',
    0x18: 'CLC', 0x19: 'ORA $%02x%02x,Y', 0x1D: 'ORA $%02x%02x,X', 0x1E: 'ASL $%02x%02x,X',
    0x20: 'JSR $%02x%02x', 0x21: 'AND ($%02x,X)', 0x24: 'BIT $%02x', 0x25: 'AND $%02x',
    0x26: 'ROL $%02x', 0x28: 'PLP', 0x29: 'AND #$%02x', 0x2A: 'ROL A',
    0x2C: 'BIT $%02x%02x', 0x2D: 'AND $%02x%02x', 0x2E: 'ROL $%02x%02x',
    0x30: 'BMI $%04x', 0x31: 'AND ($%02x),Y', 0x35: 'AND $%02x,X', 0x36: 'ROL $%02x,X',
    0x38: 'SEC', 0x39: 'AND $%02x%02x,Y', 0x3D: 'AND $%02x%02x,X', 0x3E: 'ROL $%02x%02x,X',
    0x40: 'RTI', 0x41: 'EOR ($%02x,X)', 0x45: 'EOR $%02x', 0x46: 'LSR $%02x',
    0x48: 'PHA', 0x49: 'EOR #$%02x', 0x4A: 'LSR A', 0x4C: 'JMP $%02x%02x',
    0x4D: 'EOR $%02x%02x', 0x4E: 'LSR $%02x%02x',
    0x50: 'BVC $%04x', 0x51: 'EOR ($%02x),Y', 0x55: 'EOR $%02x,X', 0x56: 'LSR $%02x,X',
    0x58: 'CLI', 0x59: 'EOR $%02x%02x,Y', 0x5D: 'EOR $%02x%02x,X', 0x5E: 'LSR $%02x%02x,X',
    0x60: 'RTS', 0x61: 'ADC ($%02x,X)', 0x65: 'ADC $%02x', 0x66: 'ROR $%02x',
    0x68: 'PLA', 0x69: 'ADC #$%02x', 0x6A: 'ROR A', 0x6C: 'JMP ($%02x%02x)',
    0x6D: 'ADC $%02x%02x', 0x6E: 'ROR $%02x%02x',
    0x70: 'BVS $%04x', 0x71: 'ADC ($%02x),Y', 0x75: 'ADC $%02x,X', 0x76: 'ROR $%02x,X',
    0x78: 'SEI', 0x79: 'ADC $%02x%02x,Y', 0x7D: 'ADC $%02x%02x,X', 0x7E: 'ROR $%02x%02x,X',
    0x81: 'STA ($%02x,X)', 0x84: 'STY $%02x', 0x85: 'STA $%02x', 0x86: 'STX $%02x',
    0x88: 'DEY', 0x8A: 'TXA', 0x8C: 'STY $%02x%02x', 0x8D: 'STA $%02x%02x',
    0x8E: 'STX $%02x%02x',
    0x90: 'BCC $%04x', 0x91: 'STA ($%02x),Y', 0x94: 'STY $%02x,X', 0x95: 'STA $%02x,X',
    0x96: 'STX $%02x,Y', 0x98: 'TYA', 0x99: 'STA $%02x%02x,Y', 0x9A: 'TXS',
    0x9D: 'STA $%02x%02x,X',
    0xA0: 'LDY #$%02x', 0xA1: 'LDA ($%02x,X)', 0xA2: 'LDX #$%02x', 0xA4: 'LDY $%02x',
    0xA5: 'LDA $%02x', 0xA6: 'LDX $%02x', 0xA8: 'TAY', 0xA9: 'LDA #$%02x',
    0xAA: 'TAX', 0xAC: 'LDY $%02x%02x', 0xAD: 'LDA $%02x%02x', 0xAE: 'LDX $%02x%02x',
    0xB0: 'BCS $%04x', 0xB1: 'LDA ($%02x),Y', 0xB4: 'LDY $%02x,X', 0xB5: 'LDA $%02x,X',
    0xB6: 'LDX $%02x,Y', 0xB8: 'CLV', 0xB9: 'LDA $%02x%02x,Y', 0xBA: 'TSX',
    0xBC: 'LDY $%02x%02x,X', 0xBD: 'LDA $%02x%02x,X', 0xBE: 'LDX $%02x%02x,Y',
    0xC0: 'CPY #$%02x', 0xC1: 'CMP ($%02x,X)', 0xC4: 'CPY $%02x', 0xC5: 'CMP $%02x',
    0xC6: 'DEC $%02x', 0xC8: 'INY', 0xC9: 'CMP #$%02x', 0xCA: 'DEX',
    0xCC: 'CPY $%02x%02x', 0xCD: 'CMP $%02x%02x', 0xCE: 'DEC $%02x%02x',
    0xD0: 'BNE $%04x', 0xD1: 'CMP ($%02x),Y', 0xD5: 'CMP $%02x,X', 0xD6: 'DEC $%02x,X',
    0xD8: 'CLD', 0xD9: 'CMP $%02x%02x,Y', 0xDD: 'CMP $%02x%02x,X', 0xDE: 'DEC $%02x%02x,X',
    0xE0: 'CPX #$%02x', 0xE1: 'SBC ($%02x,X)', 0xE4: 'CPX $%02x', 0xE5: 'SBC $%02x',
    0xE6: 'INC $%02x', 0xE8: 'INX', 0xE9: 'SBC #$%02x', 0xEA: 'NOP',
    0xEC: 'CPX $%02x%02x', 0xED: 'SBC $%02x%02x', 0xEE: 'INC $%02x%02x',
    0xF0: 'BEQ $%04x', 0xF1: 'SBC ($%02x),Y', 0xF5: 'SBC $%02x,X', 0xF6: 'INC $%02x,X',
    0xF8: 'SED', 0xF9: 'SBC $%02x%02x,Y', 0xFD: 'SBC $%02x%02x,X', 0xFE: 'INC $%02x%02x,X',
}

# Instructions that use absolute addressing (2 bytes operand)
abs_read = {0xAD: 'LDA', 0xAC: 'LDY', 0xAE: 'LDX',
            0x2C: 'BIT', 0xCD: 'CMP', 0xCC: 'CPY', 0xEC: 'CPX',
            0xED: 'SBC', 0x4D: 'EOR', 0x2D: 'AND', 0x0D: 'ORA',
            0x6D: 'ADC', 0xBD: 'LDA,X', 0xB9: 'LDA,Y', 0xBC: 'LDY,X',
            0xBE: 'LDX,Y', 0xDD: 'CMP,X', 0xD9: 'CMP,Y',
            0xFD: 'SBC,X', 0xF9: 'SBC,Y', 0x3D: 'AND,X', 0x39: 'AND,Y',
            0x1D: 'ORA,X', 0x19: 'ORA,Y', 0x5D: 'EOR,X', 0x59: 'EOR,Y',
            0xCE: 'DEC', 0xEE: 'INC', 0x0E: 'ASL', 0x2E: 'ROL',
            0x4E: 'LSR', 0x6E: 'ROR', 0xDE: 'DEC,X', 0xFE: 'INC,X',
            0x1E: 'ASL,X', 0x3E: 'ROL,X', 0x5E: 'LSR,X', 0x7E: 'ROR,X'}

abs_write = {0x8D: 'STA', 0x8C: 'STY', 0x8E: 'STX',
             0x99: 'STA,Y', 0x9D: 'STA,X'}

abs_jump = {0x4C: 'JMP', 0x20: 'JSR', 0x6C: 'JMP()'}

abs_other = {0x0D: 'ORA', 0x2D: 'AND', 0x4D: 'EOR', 0x6D: 'ADC',
             0xED: 'SBC', 0xCD: 'CMP', 0x2C: 'BIT', 0xEC: 'CPX',
             0xCC: 'CPY', 0x0E: 'ASL', 0x2E: 'ROL', 0x4E: 'LSR',
             0x6E: 'ROR', 0xCE: 'DEC', 0xEE: 'INC'}

# Combine all absolute-addressing opcodes
all_abs = {}
all_abs.update(abs_read)
all_abs.update(abs_write)
all_abs.update(abs_jump)
all_abs.update(abs_other)

# The indexed variants also use absolute with X/Y
# Add the indexed read/write variants
abs_indexed_read = {0xBD: 'LDA', 0xB9: 'LDA', 0xBC: 'LDY', 0xBE: 'LDX',
                    0xDD: 'CMP', 0xD9: 'CMP', 0xFD: 'SBC', 0xF9: 'SBC',
                    0x3D: 'AND', 0x39: 'AND', 0x1D: 'ORA', 0x19: 'ORA',
                    0x5D: 'EOR', 0x59: 'EOR'}
abs_indexed_write = {0x99: 'STA', 0x9D: 'STA'}
abs_indexed_other = {0xDE: 'DEC', 0xFE: 'INC', 0x1E: 'ASL', 0x3E: 'ROL',
                     0x5E: 'LSR', 0x7E: 'ROR'}

# Hot addresses
hot_addrs = [
    0xE810, 0xE811, 0xE820, 0xE821, 0xE822, 0xE823,
    0xE840, 0xE845, 0xE84D,
    0xD061, 0xD200, 0xD300, 0xD301,
    0xF3D2,
]

# Also include $D4xx and $D5xx as wildcards
hot_prefixes = [0xD4, 0xD5]

# Also include any $Fxxx since those are ROM routines
f_prefix = 0xF

# ============================================================================
# PART 1: Find all occurrences of hot addresses as 6502 absolute operands
# ============================================================================
print("=" * 72)
print("PART 1: Hot Address Occurrences as 6502 Absolute Operands")
print("=" * 72)

def opcode_name(op):
    """Return the mnemonic for an opcode if known."""
    return opcodes.get(op, f'??${op:02x}')

def access_type(op):
    if op in abs_read:
        return 'READ'
    if op in abs_write:
        return 'WRITE'
    if op in abs_jump:
        return 'JUMP'
    if op in abs_other:
        return 'OTHER'
    if op in abs_indexed_read:
        return 'READ'
    if op in abs_indexed_write:
        return 'WRITE'
    if op in abs_indexed_other:
        return 'OTHER'
    return '???'

def is_abs_read(op):
    return op in abs_read or op in abs_indexed_read

def is_abs_write(op):
    return op in abs_write or op in abs_indexed_write

def is_abs_jump(op):
    return op in abs_jump

def format_hex(bytes_seq):
    return ' '.join(f'{b:02x}' for b in bytes_seq)

for addr in hot_addrs:
    lo = addr & 0xFF
    hi = (addr >> 8) & 0xFF
    occurrences = []
    f_occ = []
    for i in range(1, len(com) - 2):
        # Check direct absolute addressing: opcode, lo, hi
        if com[i] == lo and com[i+1] == hi:
            op = com[i-1]
            if op in all_abs or op in abs_indexed_read or op in abs_indexed_write or op in abs_indexed_other:
                start = max(0, i - 11)
                end = min(len(com), i + 11)
                ctx_before = com[start:i]
                ctx_after = com[i+2:end]
                atype = access_type(op)
                if op in abs_jump:
                    atype = 'JUMP'
                occurrences.append({
                    'offset': i - 1,
                    'opcode': op,
                    'opname': opcode_name(op),
                    'type': atype,
                    'ctx_before': ctx_before,
                    'ctx_after': ctx_after,
                })

        # Check indexed: opcode, lo, hi (with X or Y indexing)
        if com[i+1] == hi and com[i] == lo:
            op = com[i-1]
            if op in abs_indexed_read or op in abs_indexed_write or op in abs_indexed_other:
                start = max(0, i - 11)
                end = min(len(com), i + 11)
                atype = access_type(op)
                occurrences.append({
                    'offset': i - 1,
                    'opcode': op,
                    'opname': opcode_name(op),
                    'type': atype,
                    'ctx_before': com[start:i],
                    'ctx_after': com[i+2:end],
                })

    if occurrences:
        # Deduplicate by offset
        seen = set()
        unique = []
        for o in occurrences:
            if o['offset'] not in seen:
                seen.add(o['offset'])
                unique.append(o)
        occurrences = sorted(unique, key=lambda x: x['offset'])

        # Count by access type
        reads = sum(1 for o in occurrences if o['type'] == 'READ')
        writes = sum(1 for o in occurrences if o['type'] == 'WRITE')
        jumps = sum(1 for o in occurrences if o['type'] == 'JUMP')
        others = sum(1 for o in occurrences if o['type'] == 'OTHER')

        print(f"\n{'='*72}")
        print(f"ADDRESS ${addr:04X} ({len(occurrences)} total: {reads}R {writes}W {jumps}J {others}O)")
        print(f"{'='*72}")
        for o in occurrences[:25]:  # show first 25
            op_bytes = format_hex([o['opcode'], com[o['offset']+1], com[o['offset']+2]])
            ctx_before_hex = format_hex(o['ctx_before'])
            ctx_after_hex = format_hex(o['ctx_after'])
            print(f"  @file_offset=${o['offset']:04X}: {op_bytes}  ; {o['opname']}  {o['type']}")
            print(f"    before ({len(o['ctx_before'])}b): {ctx_before_hex}")
            print(f"    after  ({len(o['ctx_after'])}b): {ctx_after_hex}")
            print()
        if len(occurrences) > 25:
            print(f"  ... and {len(occurrences) - 25} more occurrences")

print()
print()

# ============================================================================
# PART 1B: D4xx and D5xx wildcards
# ============================================================================
print("=" * 72)
print("PART 1B: $D4xx and $D5xx prefixes (wildcard addresses)")
print("=" * 72)

all_d4_occurrences = {}
all_d5_occurrences = {}
for i in range(1, len(com) - 2):
    for hi_prefix in [0xD4, 0xD5]:
        lo = com[i]
        hi = com[i+1]
        if hi == hi_prefix:
            op = com[i-1]
            if op in all_abs or op in abs_indexed_read or op in abs_indexed_write or op in abs_indexed_other:
                addr = lo | (hi << 8)
                if hi_prefix == 0xD4:
                    all_d4_occurrences.setdefault(addr, []).append({
                        'offset': i-1, 'opcode': op, 'opname': opcode_name(op),
                        'type': access_type(op),
                    })
                else:
                    all_d5_occurrences.setdefault(addr, []).append({
                        'offset': i-1, 'opcode': op, 'opname': opcode_name(op),
                        'type': access_type(op),
                    })

# Only show $D4xx and $D5xx addresses with >= 2 references
print("\n$D4xx addresses (>=2 refs):")
for addr in sorted(k for k in all_d4_occurrences if len(all_d4_occurrences[k]) >= 2):
    occs = all_d4_occurrences[addr]
    reads = sum(1 for o in occs if o['type'] == 'READ')
    writes = sum(1 for o in occs if o['type'] == 'WRITE')
    others = sum(1 for o in occs if o['type'] in ('OTHER', '???' ))
    print(f"  ${addr:04X}: {len(occs)} refs ({reads}R {writes}W {others}O)")

print("\n$D5xx addresses (>=2 refs):")
for addr in sorted(k for k in all_d5_occurrences if len(all_d5_occurrences[k]) >= 2):
    occs = all_d5_occurrences[addr]
    reads = sum(1 for o in occs if o['type'] == 'READ')
    writes = sum(1 for o in occs if o['type'] == 'WRITE')
    others = sum(1 for o in occs if o['type'] in ('OTHER', '???' ))
    print(f"  ${addr:04X}: {len(occs)} refs ({reads}R {writes}W {others}O)")

print()
print()

# ============================================================================
# PART 1C: $Fxxx ROM routine references (all)
# ============================================================================
print("=" * 72)
print("PART 1C: $Fxxx ROM routine references")
print("=" * 72)

all_f_occurrences = {}
for i in range(1, len(com) - 2):
    hi = com[i+1]
    if hi >= 0xF0:
        lo = com[i]
        op = com[i-1]
        if op in all_abs or op in abs_indexed_read or op in abs_indexed_write or op in abs_indexed_other:
            addr = lo | (hi << 8)
            all_f_occurrences.setdefault(addr, []).append({
                'offset': i-1, 'opcode': op, 'opname': opcode_name(op),
                'type': access_type(op),
            })

print("\n$Fxxx addresses sorted by frequency:")
freq_f = sorted(all_f_occurrences.items(), key=lambda x: len(x[1]), reverse=True)
for addr, occs in freq_f[:50]:
    reads = sum(1 for o in occs if o['type'] == 'READ')
    writes = sum(1 for o in occs if o['type'] == 'WRITE')
    jumps = sum(1 for o in occs if o['type'] == 'JUMP')
    others = sum(1 for o in occs if o['type'] in ('OTHER', '???' ))
    print(f"  ${addr:04X}: {len(occs)} refs ({reads}R {writes}W {jumps}J {others}O)")

print()
print()

# ============================================================================
# PART 2: Disassemble around hot addresses
# ============================================================================
print("=" * 72)
print("PART 2: Disassembly around hot addresses")
print("=" * 72)

# Sort hot addresses by frequency
def count_hot_refs(addr):
    lo = addr & 0xFF
    hi = (addr >> 8) & 0xFF
    count = 0
    offsets = []
    for i in range(1, len(com) - 2):
        if com[i] == lo and com[i+1] == hi:
            op = com[i-1]
            if op in all_abs or op in abs_indexed_read or op in abs_indexed_write or op in abs_indexed_other:
                if i - 1 not in offsets:
                    offsets.append(i - 1)
                    count += 1
    return count, sorted(offsets)

def disassemble(com, start, count=30):
    """Disassemble 'count' instructions starting at file offset 'start'."""
    i = start
    result = []
    instr_count = 0
    while i < len(com) and instr_count < count:
        op = com[i]
        mnem = opcodes.get(op, f'??${op:02x}')
        if op in (0x4C, 0x20, 0x6C):
            # Jump/call absolute
            if i + 2 < len(com):
                operand = com[i+1] | (com[i+2] << 8)
                if isinstance(mnem, str):
                    try:
                        disasm = mnem % operand
                    except:
                        disasm = f'{mnem} ${operand:04x}'
                else:
                    disasm = f'{mnem} ${operand:04x}'
                result.append((i, op, disasm))
                i += 3
            else:
                result.append((i, op, mnem))
                i += 1
        elif op in (0x6C,):
            # JMP indirect
            if i + 2 < len(com):
                operand = com[i+1] | (com[i+2] << 8)
                try:
                    disasm = mnem % operand
                except:
                    disasm = f'{mnem} (${operand:04x})'
                result.append((i, op, disasm))
                i += 3
            else:
                result.append((i, op, mnem))
                i += 1
        elif op in (0x10, 0x30, 0x50, 0x70, 0x90, 0xB0, 0xD0, 0xF0):
            # Branch relative
            if i + 1 < len(com):
                offset = com[i+1]
                if offset & 0x80:
                    offset -= 256
                target = i + 2 + offset
                try:
                    disasm = mnem % target
                except:
                    disasm = f'{mnem} ${target:04x}'
                result.append((i, op, disasm))
                i += 2
            else:
                result.append((i, op, mnem))
                i += 1
        elif op in (0x81, 0x91, 0xA1, 0xB1, 0xC1, 0xD1, 0xE1, 0xF1,
                    0x01, 0x11, 0x21, 0x31, 0x41, 0x51, 0x61, 0x71):
            # Indirect indexed / indexed indirect
            if i + 1 < len(com):
                try:
                    disasm = mnem % com[i+1]
                except:
                    disasm = f'{mnem} ${com[i+1]:02x}'
                result.append((i, op, disasm))
                i += 2
            else:
                result.append((i, op, mnem))
                i += 1
        elif op in (0x09, 0x29, 0x49, 0x69, 0xC9, 0xE9, 0xA9, 0xA0, 0xA2, 0xC0, 0xE0):
            # Immediate
            if i + 1 < len(com):
                try:
                    disasm = mnem % com[i+1]
                except:
                    disasm = f'{mnem} #${com[i+1]:02x}'
                result.append((i, op, disasm))
                i += 2
            else:
                result.append((i, op, mnem))
                i += 1
        elif op in (0x0A, 0x18, 0x38, 0x40, 0x48, 0x58, 0x60, 0x68, 0x78,
                    0x88, 0x8A, 0x98, 0x9A, 0xA8, 0xAA, 0xBA, 0xCA, 0xD8,
                    0xE8, 0xEA, 0xF8, 0x08, 0x28, 0x38, 0x58, 0x78, 0xB8,
                    0xC8, 0xD8, 0xE8, 0xF8, 0x4A, 0x6A, 0x2A):
            # Implied
            result.append((i, op, mnem))
            i += 1
        elif op in (0x05, 0x06, 0x15, 0x16, 0x25, 0x26, 0x35, 0x36,
                    0x45, 0x46, 0x55, 0x56, 0x65, 0x66, 0x75, 0x76,
                    0x85, 0x95, 0xA5, 0xB5, 0xC5, 0xD5, 0xE5, 0xF5,
                    0x84, 0x94, 0xA4, 0xB4, 0xE4, 0xC4,
                    0x86, 0x96, 0xA6, 0xB6, 0xE0, 0xC0):
            # Zero-page / zero-page indexed
            if i + 1 < len(com):
                try:
                    disasm = mnem % com[i+1]
                except:
                    disasm = f'{mnem} ${com[i+1]:02x}'
                result.append((i, op, disasm))
                i += 2
            else:
                result.append((i, op, mnem))
                i += 1
        elif op in (0x0D, 0x0E, 0x1D, 0x1E, 0x2D, 0x2E, 0x3D, 0x3E,
                    0x4D, 0x4E, 0x5D, 0x5E, 0x6D, 0x6E, 0x7D, 0x7E,
                    0x8D, 0x9D, 0x99, 0xAD, 0xBD, 0xB9, 0xAE, 0xAC,
                    0xBC, 0xBE, 0xCD, 0xDD, 0xD9, 0xED, 0xFD, 0xF9,
                    0x2C, 0x8C, 0x8E, 0xCC, 0xEC, 0xCE, 0xDE, 0xEE,
                    0xFE, 0xF5, 0xE5, 0xD5, 0xC5):
            # Absolute / absolute indexed
            if i + 2 < len(com):
                operand = com[i+1] | (com[i+2] << 8)
                try:
                    disasm = mnem % (operand & 0xFF, (operand >> 8) & 0xFF)
                except:
                    try:
                        disasm = mnem % operand
                    except:
                        disasm = f'{mnem} ${operand:04x}'
                result.append((i, op, disasm))
                i += 3
            else:
                result.append((i, op, mnem))
                i += 1
        else:
            # Unknown opcode - try various lengths
            # Most common unknown opcodes are 2-byte or 3-byte
            # For safety, treat as 1 byte
            result.append((i, op, mnem))
            i += 1
        instr_count += 1
    return result

# For each hot address, find first 3 occurrences and disassemble around them
for addr in hot_addrs:
    count, offsets = count_hot_refs(addr)
    if count == 0:
        continue
    print(f"\n{'='*72}")
    print(f"DISASSEMBLY AROUND ${addr:04X} ({count} refs)")
    print(f"{'='*72}")

    for idx, off in enumerate(offsets[:3]):
        print(f"\n--- Occurrence {idx+1} at file offset ${off:04X} ---")
        # Disassemble 10 before, 20 after
        start = max(0, off - 15)
        # But find the start of the instruction at 'start' by scanning backward
        # Simple approach: try to align. Start at max(0, off-20) and find nearest instruction boundary
        # For simplicity, start 10 instructions before
        # First, build a simple linear sweep from off-20
        disasm_start = max(0, off - 30)
        # But we need to find an instruction boundary. Let's find the nearest valid-looking
        # instruction start by scanning backward from off
        # Actually, let's just start at a clean offset and disassemble until we're past off+20 instructions
        # Better: scan from a known-good position. Use max(0, off-20)
        instrs = disassemble(com, disasm_start, 40)
        # Find our offset in the disassembly
        found_idx = None
        for di, (d_off, d_op, d_txt) in enumerate(instrs):
            if d_off == off:
                found_idx = di
                break
        if found_idx is None:
            # Just show all
            for d_off, d_op, d_txt in instrs:
                marker = "  <--- ${:04X}" if d_off == off else ""
                print(f"  ${d_off:04X}:  {d_txt:40s}  {marker}")
        else:
            start_idx = max(0, found_idx - 10)
            end_idx = min(len(instrs), found_idx + 20)
            for di in range(start_idx, end_idx):
                d_off, d_op, d_txt = instrs[di]
                marker = ""
                if d_off == off:
                    marker = f"  <--- ${addr:04X}"
                print(f"  ${d_off:04X}:  {d_txt:40s}  {marker}")

print()
print()

# ============================================================================
# PART 3: Look for I/O entry-point tables
# ============================================================================
print("=" * 72)
print("PART 3: I/O Entry-Point Table Search")
print("=" * 72)

# 3a: Contiguous JMP tables
print("\n--- 3a: Jump tables (consecutive JMP $xxxx instructions) ---")
tables_found = 0
i = 0
while i < len(com) - 6:
    if com[i] == 0x4C:  # JMP
        n = 1
        while i + n * 3 < len(com) - 2 and com[i + n*3] == 0x4C:
            n += 1
        if n >= 5:
            print(f"\nJMP table at file offset ${i:04X} ({n} entries):")
            for k in range(n):
                target = com[i+k*3+1] | (com[i+k*3+2] << 8)
                # Show first few bytes at target
                ctx = ' '.join(f'{com[target+j]:02x}' for j in range(min(8, len(com)-target)))
                print(f"  [{k:2d}] JMP ${target:04X}  ; {ctx}")
            tables_found += 1
            i += n * 3
            continue
    i += 1

if tables_found == 0:
    print("  (none found with >=5 consecutive JMP instructions)")

# 3b: Search for string names
print("\n--- 3b: String search for I/O routine names ---")
strings_to_find = ['CHART', 'WRITE', 'READ', 'UNIT', 'INIT', 'INPUT', 'OUTPUT',
                    'OPEN', 'CLOSE', 'GET', 'PUT', 'FLUSH', 'CONTROL',
                    'CHAR', 'BLOCK', 'PRINT', 'DISK', 'TYPE', 'NAME',
                    'SYSTEM', 'COMODORE', 'CBM', 'CONFIG', 'DEVICE',
                    'PROGRAM', 'SEGMENT', 'PROCEDURE', 'ENTRY', 'TABLE',
                    'BOOT', 'LOAD', 'SAVE', 'EXIT', 'SET', 'RESET',
                    'MOVE', 'CLEAR', 'FILL', 'COPY', 'COMPARE',
                    'SCREEN', 'KEYBOARD', 'DRIVE', 'SERIAL', 'PARALLEL',
                    'DISPATCH', 'VECTOR', 'ENTRY', 'ROUTINE',
                    'NATIVE', 'INTERP', 'INTERFACE',
                    'INTEL', '8086', 'Z80', '68000',
                    'ERR', 'WAIT', 'TIME', 'CLOCK',
                    'BUFFER', 'POINTER', 'STACK', 'AREA']

for s in strings_to_find:
    s_bytes = s.encode('ascii')
    off = 0
    found = False
    while True:
        off = com.find(s_bytes, off)
        if off < 0:
            break
        if not found:
            print(f"\n'{s}' found at:")
            found = True
        print(f"  offset ${off:04X}  context: {com[max(0,off-4):off+len(s)+4].hex(' ')}")
        off += 1

# 3c: Look for word-aligned address tables (I/O vector tables)
print("\n--- 3c: Word-aligned address table candidates ---")
# Look for tables of consecutive word-aligned addresses that all point
# to valid code within the file
# A dispatch table would have entries like: addr_lo, addr_hi (each 2 bytes)
# These often have a JMP, JSR, or LDA that references the table

# Find all word-aligned tables with >= 4 entries where each entry points
# to a valid offset in the file (0 < addr < len(com))
word_tables = []
for start in range(0, len(com) - 8, 2):
    count = 0
    addrs = []
    j = start
    while j + 2 <= len(com):
        addr = com[j] | (com[j+1] << 8)
        if 0x24 <= addr < len(com):  # valid code address within file
            addrs.append(addr)
            count += 1
            j += 2
        else:
            break
    if count >= 8:
        # Check if addresses are increasing (typical for dispatch tables)
        increasing = all(addrs[k] < addrs[k+1] for k in range(min(4, len(addrs)-1)))
        if increasing:
            word_tables.append((start, count, addrs[:20]))

# Also look for tables aligned to 4-byte boundaries
if not word_tables:
    for start in range(0, len(com) - 8, 4):
        count = 0
        addrs = []
        j = start
        while j + 2 <= len(com):
            addr = com[j] | (com[j+1] << 8)
            if 0x24 <= addr < len(com):
                addrs.append(addr)
                count += 1
                j += 2
            else:
                # Try next pair offset
                j += 2
        if count >= 8:
            increasing = all(addrs[k] < addrs[k+1] for k in range(min(4, len(addrs)-1)))
            if increasing:
                word_tables.append((start, count, addrs[:20]))

if word_tables:
    print(f"\nFound {len(word_tables)} address table candidates:")
    for start, count, addrs in word_tables[:10]:
        # Show context - look for references to this table
        print(f"\n  Address table at ${start:04X}, {count} entries (showing first {len(addrs)}):")
        for k, a in enumerate(addrs[:15]):
            ctx = ' '.join(f'{com[a+j]:02x}' for j in range(min(6, len(com)-a)))
            print(f"    [{k:2d}] ${a:04X}  ; {ctx}")
        if len(addrs) > 15:
            print(f"    ... and {len(addrs) - 15} more")
else:
    print("  (no word-aligned address tables found)")

# 3d: Look for JSR/JMP indirect tables (p-System style dispatch)
print("\n--- 3d: Indirect dispatch table search ---")
# p-System native interfaces often use:
# LDA table_index, ASL, TAX, JMP/JSR (table_start, X)
# Look for LDA #$xx; ASL; TAX; followed by JMP or JSR

i = 0
dispatch_found = 0
while i < len(com) - 8:
    # Pattern: LDA #$xx; ASL; TAX; JMP (or JSR) $xxxx
    if com[i] == 0xA9 and com[i+2] == 0x0A and com[i+3] == 0xAA:
        # LDA #imm, ASL A, TAX
        if com[i+4] in (0x4C, 0x20):  # JMP or JSR
            if i + 6 < len(com):
                target = com[i+5] | (com[i+6] << 8)
                if target < len(com):
                    mnem = 'JSR' if com[i+4] == 0x20 else 'JMP'
                    # Show context of the target
                    ctx = ' '.join(f'{com[target+j]:02x}' for j in range(min(8, len(com)-target)))
                    print(f"  @${i:04X}: LDA #${com[i+1]:02x}; ASL; TAX; {mnem} ${target:04X}")
                    print(f"    target context: {ctx}")
                    dispatch_found += 1
                    i += 7
                    continue
    i += 1

if dispatch_found == 0:
    print("  (no LDA;ASL;TAX;JMP/JSR dispatch sequences found)")
    
# 3e: Look at the segment table more carefully
print("\n--- 3e: Segment table analysis ---")
# Look for native code segments (type=1)
segs = []
for i in range(len(com) - 6):
    if com[i+1] == 1:  # segtype = native
        seg_num = com[i]
        if 1 <= seg_num <= 64:
            addr = com[i+2] | (com[i+3] << 8)
            length = com[i+4] | (com[i+5] << 8)
            if addr + length <= len(com) and length >= 20:
                segs.append((i, seg_num, addr, length))

if segs:
    # Cluster adjacent segment descriptors
    # Sort by offset and check for clusters
    segs.sort()
    clusters = []
    current = [segs[0]]
    for s in segs[1:]:
        if s[0] == current[-1][0] + 6 and s[1] == current[-1][1] + 1:
            current.append(s)
        else:
            if len(current) >= 3:
                clusters.append(current)
            current = [s]
    if len(current) >= 3:
        clusters.append(current)
    
    if clusters:
        print(f"Found {len(clusters)} segment table clusters:")
        for cl in clusters[:5]:
            start_off = cl[0][0]
            print(f"\n  Segment table at ${start_off:04X} ({len(cl)} entries):")
            for s in cl:
                off, segnum, addr, length = s
                print(f"    [{s[1]:2d}] seg#{segnum} native addr=${addr:04X} len={length} (end=${addr+length:04X})")
    else:
        print(f"  Found {len(segs)} individual segment descriptors but no clusters of >=3 consecutive")
else:
    print("  (no native code segment descriptors found)")

# 3f: Check for contiguous JSR patterns that might be a call table
print("\n--- 3f: JSR tables (consecutive JSR $xxxx instructions) ---")
i = 0
jsr_tables = 0
while i < len(com) - 6:
    if com[i] == 0x20:  # JSR
        n = 1
        while i + n * 3 < len(com) - 2 and com[i + n*3] == 0x20:
            n += 1
        if n >= 5:
            print(f"\nJSR table at file offset ${i:04X} ({n} entries):")
            for k in range(n):
                target = com[i+k*3+1] | (com[i+k*3+2] << 8)
                ctx = ' '.join(f'{com[target+j]:02x}' for j in range(min(8, len(com)-target)))
                print(f"  [{k:2d}] JSR ${target:04X}  ; {ctx}")
            jsr_tables += 1
            i += n * 3
            continue
    i += 1

if jsr_tables == 0:
    print("  (none found with >=5 consecutive JSR instructions)")

print()
print("=" * 72)
print("END OF ANALYSIS")
print("=" * 72)
