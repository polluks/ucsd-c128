#!/usr/bin/env python3
"""
SYSTEM.COMODORE Native 6502 I/O Code - FINAL ANALYSIS.

This binary is a UCSD p-System IVA.1 codefile containing:
- A native 6502 serial I/O driver at offsets $021F-$02FF  
- p-code (pseudo-code for the p-machine) throughout the rest
- Occasional data words that happen to fall in the $Dxxx range

The serial I/O driver is the ONLY verified native 6502 I/O code in the
first 15872 bytes. Other $Dxxx/$Exxx references are either:
  a) p-code data/instructions that coincidentally look like 6502 code
  b) Data tables containing I/O addresses for the p-code interpreter to use
  c) Segment dictionary entries

This analysis focuses on the serial driver since it's the only confirmed
native 6502 I/O code that needs C128 porting.
"""

import struct

DATA_PATH = '/root/ai/ucsd-c128/pascal1.bin'
MAX_SIZE = 15872

op1 = {0x00,0x08,0x0A,0x18,0x28,0x2A,0x38,0x40,0x48,0x4A,0x58,0x60,0x68,0x6A,
       0x78,0x88,0x8A,0x98,0x9A,0xA8,0xAA,0xB8,0xBA,0xC8,0xCA,0xD8,0xE8,0xEA,0xF8}
op2 = {0x01,0x05,0x06,0x09,0x10,0x15,0x16,0x21,0x24,0x25,0x26,0x29,0x30,0x35,
       0x36,0x41,0x45,0x46,0x49,0x50,0x55,0x56,0x61,0x65,0x66,0x69,0x70,0x75,
       0x76,0x81,0x84,0x85,0x86,0x90,0x94,0x95,0x96,0xA0,0xA4,0xA5,0xA6,0xA9,
       0xB0,0xB4,0xB5,0xB6,0xC0,0xC5,0xC6,0xC9,0xD0,0xD5,0xD6,0xE0,0xE5,0xE6,
       0xE9,0xF0,0xF5,0xF6}
op3 = {0x0D,0x0E,0x19,0x1D,0x1E,0x20,0x2C,0x2D,0x2E,0x39,0x3D,0x3E,0x4C,0x4D,
       0x4E,0x59,0x5D,0x5E,0x6C,0x6D,0x6E,0x79,0x7D,0x7E,0x8C,0x8D,0x8E,0x99,
       0x9D,0xAC,0xAD,0xAE,0xB9,0xBC,0xBD,0xBE,0xCC,0xCD,0xCE,0xD9,0xDD,0xDE,
       0xEC,0xED,0xEE,0xF9,0xFD,0xFE}

opnames = {
    0x00:'BRK',0x01:'ORA ($%02x,X)',0x05:'ORA $%02x',0x06:'ASL $%02x',
    0x08:'PHP',0x09:'ORA #$%02x',0x0A:'ASL A',0x0D:'ORA $%04x',0x0E:'ASL $%04x',
    0x10:'BPL $%04x',0x11:'ORA ($%02x),Y',0x15:'ORA $%02x,X',0x16:'ASL $%02x,X',
    0x18:'CLC',0x19:'ORA $%04x,Y',0x1D:'ORA $%04x,X',0x1E:'ASL $%04x,X',
    0x20:'JSR $%04x',0x21:'AND ($%02x,X)',0x24:'BIT $%02x',0x25:'AND $%02x',
    0x26:'ROL $%02x',0x28:'PLP',0x29:'AND #$%02x',0x2A:'ROL A',
    0x2C:'BIT $%04x',0x2D:'AND $%04x',0x2E:'ROL $%04x',
    0x30:'BMI $%04x',0x31:'AND ($%02x),Y',0x35:'AND $%02x,X',0x36:'ROL $%02x,X',
    0x38:'SEC',0x39:'AND $%04x,Y',0x3D:'AND $%04x,X',0x3E:'ROL $%04x,X',
    0x40:'RTI',0x41:'EOR ($%02x,X)',0x45:'EOR $%02x',0x46:'LSR $%02x',
    0x48:'PHA',0x49:'EOR #$%02x',0x4A:'LSR A',0x4C:'JMP $%04x',
    0x4D:'EOR $%04x',0x4E:'LSR $%04x',
    0x50:'BVC $%04x',0x51:'EOR ($%02x),Y',0x55:'EOR $%02x,X',0x56:'LSR $%02x,X',
    0x58:'CLI',0x59:'EOR $%04x,Y',0x5D:'EOR $%04x,X',0x5E:'LSR $%04x,X',
    0x60:'RTS',0x61:'ADC ($%02x,X)',0x65:'ADC $%02x',0x66:'ROR $%02x',
    0x68:'PLA',0x69:'ADC #$%02x',0x6A:'ROR A',0x6C:'JMP ($%04x)',
    0x6D:'ADC $%04x',0x6E:'ROR $%04x',
    0x70:'BVS $%04x',0x71:'ADC ($%02x),Y',0x75:'ADC $%02x,X',0x76:'ROR $%02x,X',
    0x78:'SEI',0x79:'ADC $%04x,Y',0x7D:'ADC $%04x,X',0x7E:'ROR $%04x,X',
    0x81:'STA ($%02x,X)',0x84:'STY $%02x',0x85:'STA $%02x',0x86:'STX $%02x',
    0x88:'DEY',0x8A:'TXA',0x8C:'STY $%04x',0x8D:'STA $%04x',0x8E:'STX $%04x',
    0x90:'BCC $%04x',0x91:'STA ($%02x),Y',0x94:'STY $%02x,X',0x95:'STA $%02x,X',
    0x96:'STX $%02x,Y',0x98:'TYA',0x99:'STA $%04x,Y',0x9A:'TXS',
    0x9D:'STA $%04x,X',
    0xA0:'LDY #$%02x',0xA1:'LDA ($%02x,X)',0xA2:'LDX #$%02x',0xA4:'LDY $%02x',
    0xA5:'LDA $%02x',0xA6:'LDX $%02x',0xA8:'TAY',0xA9:'LDA #$%02x',
    0xAA:'TAX',0xAC:'LDY $%04x',0xAD:'LDA $%04x',0xAE:'LDX $%04x',
    0xB0:'BCS $%04x',0xB1:'LDA ($%02x),Y',0xB4:'LDY $%02x,X',0xB5:'LDA $%02x,X',
    0xB6:'LDX $%02x,Y',0xB8:'CLV',0xB9:'LDA $%04x,Y',0xBA:'TSX',
    0xBC:'LDY $%04x,X',0xBD:'LDA $%04x,X',0xBE:'LDX $%04x,Y',
    0xC0:'CPY #$%02x',0xC1:'CMP ($%02x,X)',0xC4:'CPY $%02x',0xC5:'CMP $%02x',
    0xC6:'DEC $%02x',0xC8:'INY',0xC9:'CMP #$%02x',0xCA:'DEX',
    0xCC:'CPY $%04x',0xCD:'CMP $%04x',0xCE:'DEC $%04x',
    0xD0:'BNE $%04x',0xD1:'CMP ($%02x),Y',0xD5:'CMP $%02x,X',0xD6:'DEC $%02x,X',
    0xD8:'CLD',0xD9:'CMP $%04x,Y',0xDD:'CMP $%04x,X',0xDE:'DEC $%04x,X',
    0xE0:'CPX #$%02x',0xE1:'SBC ($%02x,X)',0xE4:'CPX $%02x',0xE5:'SBC $%02x',
    0xE6:'INC $%02x',0xE8:'INX',0xE9:'SBC #$%02x',0xEA:'NOP',
    0xEC:'CPX $%04x',0xED:'SBC $%04x',0xEE:'INC $%04x',
    0xF0:'BEQ $%04x',0xF1:'SBC ($%02x),Y',0xF5:'SBC $%02x,X',0xF6:'INC $%02x,X',
    0xF8:'SED',0xF9:'SBC $%04x,Y',0xFD:'SBC $%04x,X',0xFE:'INC $%04x,X',
}


def disasm(data, offset, base_addr=0x6000):
    if offset >= len(data):
        return None, 0
    opcode = data[offset]
    addr = base_addr + offset
    if opcode not in opnames:
        return f"${addr:04X}: {opcode:02x}           .BYTE ${opcode:02x}", 1
    template = opnames[opcode]
    if opcode in op1:
        return f"${addr:04X}: {opcode:02x}           {template}", 1
    elif opcode in op2:
        if offset + 1 >= len(data): return None, 0
        return f"${addr:04X}: {opcode:02x} {data[offset+1]:02x}        {template % (data[offset+1],)}", 2
    elif opcode in op3:
        if offset + 2 >= len(data): return None, 0
        op_val = data[offset+1] | (data[offset+2] << 8)
        return f"${addr:04X}: {opcode:02x} {data[offset+1]:02x} {data[offset+2]:02x}      {template % (op_val,)}", 3
    return None, 0


def ilen(data, off):
    if off >= len(data): return 0
    o = data[off]
    if o in op1: return 1
    if o in op2 and off+1 < len(data): return 2
    if o in op3 and off+2 < len(data): return 3
    return 0


def main():
    data = open(DATA_PATH, 'rb').read()[:MAX_SIZE]
    
    # ========================================================================
    # 1. SERIAL I/O DRIVER ($021F-$02FF) - THE ONE TRUE NATIVE CODE
    # ========================================================================
    print("=" * 70)
    print("SECTION 1: SERIAL I/O DRIVER (only verified native 6502 code)")
    print("=" * 70)
    
    # Map of subroutines in the serial driver
    ser_routines = [
        (0x021F, "ser_output", "Serial byte output to $E840 PIA (Centronics/multiplexer)"),
        (0x0241, "ser_check", "Serial status check (wait for PIA handshake)"),
        (0x024E, "ser_send_bit", "Send serial data bit via PIA/VIA"),
        (0x025E, "ser_wait_ack", "Wait for acknowledge from $E845 VIA2 PRB"),
        (0x026D, "ser_wait_ready", "Wait for VIA2 ready signal at $E84D PCR"),
        (0x0288, "ser_close", "Close serial channel, restore VIA1 DDRA"),
        (0x028F, "ser_set_baud", "Set baud rate via VIA1 PRA $E821"),
        (0x029D, "ser_set_rts_on", "Set RTS on (PIA port A bit 2)"),
        (0x02AF, "ser_set_rts_off", "Set RTS off (PIA port A bit 2)"),
        (0x02BF, "ser_input", "Serial byte input from $E840/$E845/$E84D"),
        (0x02D1, "ser_read_via", "Read VIA2/VIA1 status, return inverted data"),
        (0x02F6, "ser_close_input", "Close input channel via VIA1 PRA"),
    ]
    
    # Properly identify the REAL function boundaries
    # The serial driver has TWO main functions with internal sub-labels
    # Let's find the ACTUAL entry points by looking at code flow
    
    # The entry point at $021F is called from elsewhere
    # Let's look at what's before $021F to find the entry
    print("\n[Serial Driver Context]")
    print("The native 6502 serial I/O driver occupies offsets $021F-$02FF.")
    print("Preceding code ($0198-$021E) are p-code support routines.")
    print("The serial driver is called via JSR $621F and JSR $62BF from p-code.\n")
    
    # Show the code before $021F that leads into serial
    print("\n[Preceding code - p-call interface $0208-$0220]:")
    for off in range(0x0208, 0x0221):
        line, adv = disasm(data, off)
        if line:
            print(f"  {line}")
    
    # ========================================================================
    # Now disassemble the ENTIRE serial driver properly with correct boundaries
    # ========================================================================
    
    # The serial driver has these actual functions (determined by RTS boundaries):
    # Function 1: $021F-$0287 - PIA handshaked byte output
    # Function 2: $0288-$028E - (just a JMP)
    # Function 3: $028F-$02BE - PIA bit control (RTS on/off) + VIA1 baud
    # Function 4: $02BF-$02F5 - PIA/VIA byte input
    # Function 5: $02F6-$02FF - VIA1 input channel close
    
    # But$0241,$024E,$025E,$026D are NOT function starts - they're branch targets
    # within function $021F. Let me verify by looking at the raw bytes.
    
    # The correct FIRST function: $021F-$0287 (JSR at $021F with RTS at $0287)
    print("\n" + "-" * 60)
    print("FUNCTION 1: Serial Byte Output  [$021F-$0287 (103 bytes)]")
    print("  Purpose: Send byte over serial via PIA $E840 with VIA handshake")
    print("  Entry:   JSR from p-code (offset $021F in file, $621F in memory)")
    print("  Uses:    $E821(W), $E811(W), $E840(R), $E823(W), $E822(W), $E845(W), $E84D(R)")
    print("  Calls:   $6241(wait), $62A1(pulse), $6300(?)\n")
    
    # Disassemble function 1
    # Start at $021F
    func1_markers = {
        0x021F: "ENTRY: JSR $621F from p-code",
        0x0241: "[sub-label ser_wait]",
        0x024E: "[sub-label ser_send_bit]",
        0x025E: "[sub-label ser_wait_ack]",
        0x026D: "[sub-label ser_wait_ready]",
        0x0288: "[continuation after this func]",
    }
    
    i = 0x021F
    while i <= 0x0287:
        if i in func1_markers:
            print(f"  ; {func1_markers[i]}")
        line, adv = disasm(data, i)
        if line:
            # Mark I/O operations
            mark = ""
            if adv == 3 and i + 2 < len(data):
                op_val = data[i+1] | (data[i+2] << 8)
                if op_val == 0xE840:
                    mark = "  ; PIA Port A (data/status)"
                elif op_val == 0xE821:
                    mark = "  ; VIA1 Port A (handshake)"
                elif op_val == 0xE823:
                    mark = "  ; VIA1 DDRA (direction)"
                elif op_val == 0xE811:
                    mark = "  ; VIA2 Port A"
                elif op_val == 0xE822:
                    mark = "  ; VIA1 Port B"
                elif op_val == 0xE845:
                    mark = "  ; VIA2 Port B"
                elif op_val == 0xE84D:
                    mark = "  ; VIA2 PCR (handshake ctl)"
            print(f"  {line}{mark}")
        if adv > 0:
            i += adv
        else:
            i += 1
    
    # Function 3: $028F-$02BE
    print("\n" + "-" * 60)
    print("FUNCTION 3: Serial Control (RTS/Baud)  [$028F-$02BE (48 bytes)]")
    print("  Entry: JSR $628F from p-code")
    print("  Sub-entries: $629D (RTS on), $62AF (RTS off), $62B6 (clear RTS)")
    print("  Uses: $E821(W), $E840(R/W)\n")
    
    i = 0x028F
    # But wait, at $0288 we have a JMP table. Let's check
    print("  ; $0288 is a dispatch point (JMP table), not a function start:")
    line, adv = disasm(data, 0x0288)
    if line: print(f"  {line}")
    line, adv = disasm(data, 0x028B)
    if line: print(f"  {line}")
    line, adv = disasm(data, 0x028E)
    if line: print(f"  {line}")
    print()
    
    func3_sublabels = {
        0x028F: "ENTRY: JSR $628F from p-code  [set VIA1 baud]",
        0x029D: "[set RTS on] (PIA bit 2=1)",
        0x02AF: "[set RTS off] (PIA bit 2=0)",
        0x02B6: "[clear RTS] (PIA bit 2=0, alt path)",
    }
    
    i = 0x028F
    while i <= 0x02BE:
        if i in func3_sublabels:
            print(f"  ; {func3_sublabels[i]}")
        line, adv = disasm(data, i)
        if line:
            mark = ""
            if adv == 3 and i + 2 < len(data):
                op_val = data[i+1] | (data[i+2] << 8)
                if op_val == 0xE840:
                    mark = "  ; PIA Port A"
                elif op_val == 0xE821:
                    mark = "  ; VIA1 Port A"
            print(f"  {line}{mark}")
        if adv > 0:
            i += adv
        else:
            i += 1
    
    # Function 4: $02BF-$02F5
    print("\n" + "-" * 60)
    print("FUNCTION 4: Serial Byte Input  [$02BF-$02F5 (55 bytes)]")
    print("  Entry: JSR $62BF from p-code")
    print("  Uses: $E845(W), $E84D(R), $E840(R), $E810(R), $E820(R), $E821(W)")
    print("  Returns: byte in A on success, CLC; carry set on error\n")
    
    func4_sublabels = {
        0x02BF: "ENTRY: JSR $62BF from p-code",
        0x02D1: "[sub: read VIA2/VIA1 status]",
        0x02F6: "[sub: close input channel]",
    }
    
    i = 0x02BF
    while i <= 0x02F5:
        if i in func4_sublabels:
            print(f"  ; {func4_sublabels[i]}")
        line, adv = disasm(data, i)
        if line:
            mark = ""
            if adv == 3 and i + 2 < len(data):
                op_val = data[i+1] | (data[i+2] << 8)
                if op_val == 0xE840:
                    mark = "  ; PIA Port A"
                elif op_val == 0xE845:
                    mark = "  ; VIA2 Port B (output data)"
                elif op_val == 0xE84D:
                    mark = "  ; VIA2 PCR (handshake ctl)"
                elif op_val == 0xE810:
                    mark = "  ; VIA2 DDRA (direction)"
                elif op_val == 0xE820:
                    mark = "  ; VIA1 DDRB (direction)"
                elif op_val == 0xE821:
                    mark = "  ; VIA1 Port A (handshake)"
            print(f"  {line}{mark}")
        if adv > 0:
            i += adv
        else:
            i += 1
    
    # Function 5: $02F6-$02FF
    print("\n" + "-" * 60)
    print("FUNCTION 5: Input Channel Close  [$02F6-$02FF (10 bytes)]")
    print("  Uses: $E821(W)\n")
    
    i = 0x02F6
    while i <= 0x02FF:
        line, adv = disasm(data, i)
        if line:
            mark = ""
            if adv == 3 and i + 2 < len(data):
                op_val = data[i+1] | (data[i+2] << 8)
                if op_val == 0xE821:
                    mark = "  ; VIA1 Port A (handshake)"
            print(f"  {line}{mark}")
        if adv > 0:
            i += adv
        else:
            i += 1
    
    # ========================================================================
    # 2. I/O ADDRESS CENSUS
    # ========================================================================
    print("\n" + "=" * 70)
    print("SECTION 2: I/O ADDRESS CENSUS IN FIRST 15872 BYTES")
    print("=" * 70)
    
    # Count occurrences of each hot address (as raw data words)
    print(f"\n{'Address':<10} {'Name':<15} {'Count':<8} {'Context'}")
    print("-" * 65)
    for addr in [0xE840, 0xE821, 0xE823, 0xE811, 0xE822, 0xE845, 0xE84D, 0xE810, 0xE820,
                  0xD300, 0xD061, 0xD200, 0xD4B2, 0xD4A0, 0xD5A0,
                  0xF3D2, 0xFFFF, 0xFFDC]:
        lo = addr & 0xFF
        hi = (addr >> 8) & 0xFF
        raw_count = 0
        native_count = 0
        for off in range(1, len(data) - 1):
            if data[off] == lo and data[off + 1] == hi:
                raw_count += 1
                if data[off-1] in op3:
                    native_count += 1
        
        # Determine context
        if addr >= 0xE800 and addr <= 0xE8FF:
            if native_count > 0:
                context = f"NATIVE CODE ({native_count}/{raw_count} valid instrs)"
            else:
                context = "p-code data / not present"
        elif addr >= 0xD000 and addr <= 0xDFFF:
            if native_count > 0:
                context = f"{native_count}/{raw_count} in valid 6502 instrs; rest = p-code data"
            else:
                context = "p-code data tables (char gen, etc.)"
        else:
            context = f"ROM refs: {native_count}/{raw_count} in native code"
        
        name = {0xE840:"PIA PA",0xE821:"VIA1 PRA",0xE823:"VIA1 DDRA",
                0xE811:"VIA2 PRA",0xE822:"VIA1 PRB",0xE845:"VIA2 PRB",
                0xE84D:"VIA2 PCR",0xE810:"VIA2 DDRA",0xE820:"VIA1 DDRB",
                0xD300:"CRTC",0xD061:"VID?",0xD200:"SID",
                0xD4B2:"FDC?",0xD4A0:"IEC?",0xD5A0:"IEC?",
                0xF3D2:"CHROUT",0xFFFF:"IRQ",0xFFDC:"NMI"}.get(addr, "?")
        
        print(f"${addr:04X}   {name:<15} {raw_count:<8} {context}")
    
    # ========================================================================
    # 3. NATIVE CODE CANDIDATES (ROM call wrappers found in p-code)
    # ========================================================================
    print("\n" + "=" * 70)
    print("SECTION 3: ROM CALL WRAPPERS IN P-CODE")
    print("=" * 70)
    
    # Check the JSR $F3D2 at offset $2ECF
    print("\n--- Candidate at $2ECF: JSR $F3D2 (CHROUT) ---")
    print("This is a tiny native 6502 wrapper calling CHROUT:")
    for off in range(0x2EC0, 0x2EE0):
        line, adv = disasm(data, off)
        if line:
            mark = ""
            if adv == 3 and off + 2 < len(data):
                op_val = data[off+1] | (data[off+2] << 8)
                if op_val == 0xF3D2:
                    mark = "  ; KERNAL CHROUT"
            print(f"  {line}{mark}")
    
    # Check the $FFFF references at $2690
    print("\n--- Area around $2690 ($FFFF reference as data, NOT code) ---")
    print("This is actually an ASCII string, not code:")
    for off in range(0x2680, 0x26B0):
        b = data[off]
        ch = chr(b) if 32 <= b < 127 else '.'
        if b == 0:
            ch = '\\0'
        print(f"  ${0x6000+off:04X}: {b:02x} '{ch}'")
    
    # Check the $FFDC reference at $27FD
    print("\n--- Area around $27FD ($FFDC data reference) ---")
    print("This is also ASCII data, not code:")
    for off in range(0x27F0, 0x2820):
        b = data[off]
        ch = chr(b) if 32 <= b < 127 else '.'
        if b == 0:
            ch = '\\0'
        print(f"  ${0x6000+off:04X}: {b:02x} '{ch}'")
    
    # Check the $FFFF reference at $27A8
    print("\n--- Area around $27A8 ($FFFF data reference) ---")
    print("More ASCII data:")
    for off in range(0x27A0, 0x27C0):
        b = data[off]
        ch = chr(b) if 32 <= b < 127 else '.'
        if b == 0:
            ch = '\\0'
        print(f"  ${0x6000+off:04X}: {b:02x} '{ch}'")
    
    # Verify what $D300 references look like
    print("\n--- Sample $D300 occurrences in p-code context ---")
    # Find first $D300 that's NOT in serial code
    for off in range(0x300, 0x4000):
        if off + 1 < len(data) and data[off] == 0x00 and data[off+1] == 0xD3:
            if off >= 1 and data[off-1] in op3:
                context = "valid 6502 abs" if data[off-1] in op3 else "data"
                print(f"  $D300 at offset ${off-1:04X}: byte={data[off-1]:02x} ({opnames.get(data[off-1],'.BYTE')}) context={context}")
                break
    
    # ========================================================================
    # 4. C128 PORTING GUIDE
    # ========================================================================
    print("\n" + "=" * 70)
    print("SECTION 4: C128 PORTING GUIDE")
    print("=" * 70)
    
    print("""
The serial I/O driver at $021F-$02FF is the ONLY confirmed native 6502
code in SYSTEM.COMODORE. It directly accesses the Commodore 64's PIA
(6522/6526) and VIA (6522) I/O chips at $E800-$E8FF.

On the Commodore 128, these I/O addresses map differently:
  C64 $E840 (PIA Port A) -> C128: different I/O map; use ROM calls instead
  C64 $E821 (VIA1)       -> C128: different VIA assignments
  C64 $E845 (VIA2 PRB)   -> C128: different memory map

The serial protocol appears to be:
  - Centronics-style parallel (via PIA $E840) with RS-232 handshake
  - Output: STA $E840 sends data byte, handshake via VIA1 $E821/$E823
  - Input:  LDA $E840 reads, ack via VIA2 $E845/$E84D
  - Baud rate: controlled via VIA1 timer programmed through $E821

PORTING STRATEGY:
  1. Replace all $E8xx direct hardware accesses with C128 kernal ROM calls
     (OPEN/CLOSE/CHKIN/CHKOUT/BSOUT/BASIN via KERNAL)
  2. OR: remap to C128's equivalent CIA/VIA addresses if bit-banging
     is required (C128 uses $DC00-$DCFF for CIA1, $DD00-$DDFF for CIA2)
  3. The handshake protocol (bit 2 of PIA port A for RTS/CTS) may need
     a different implementation on C128

NOTES on other I/O addresses:
  - $D300 (CRTC): 50 raw occurrences, 37 in valid 6502 instruction alignment.
    However, these are p-code bytes (like $1E $00 $D3 = ASL $D300,X) that
    coincidentally decode as valid 6502. They are NOT native code.
  - $D4B2 (FDC), $D4A0 (IEC), $D5A0 (IEC): Same situation - p-code operands.
  - $D200 (SID): 16 raw, 1 in valid alignment - p-code data.
  - $F3D2 (CHROUT), $FFFF (IRQ), $FFDC (NMI): These appear in native code
    context (e.g., JSR $F3D2) and also as data in error message tables.
    The JSR $F3D2 at $2ECF is a valid ROM call wrapper (4 bytes).
    
  These p-code level references don't need direct porting - they are
  handled by the p-code interpreter, which IS the C128-specific part
  of the system. Only the NATIVE 6502 code ($021F-$02FF) needs manual
  porting.""")


if __name__ == '__main__':
    main()
