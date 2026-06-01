import struct

with open('UCSD-PASCAL.D64', 'rb') as f:
    img = f.read()

spt = {}
for t in range(1, 36):
    if t <= 17:     spt[t] = 21
    elif t <= 24:   spt[t] = 19
    elif t <= 30:   spt[t] = 18
    else:           spt[t] = 17

def d64_off(t, s):
    off = 0
    for trk in range(1, t):
        off += spt[trk] * 256
    off += s * 256
    return off

# PETSCII to ASCII
def petscii_to_ascii(b):
    s = ''
    for c in b:
        if 0x41 <= c <= 0x5A: s += chr(c)        # uppercase
        elif 0xC1 <= c <= 0xDA: s += chr(c - 0x80)  # shifted -> uppercase
        elif 0xB0 <= c <= 0xB9: s += chr(c - 0x80)  # numbers
        elif c == 0x2E: s += '.'
        elif c == 0x2D: s += '-'
        elif c == 0xA0: s += ' '                   # shifted space
        elif c == 0x20: s += ' '
        elif 0x61 <= c <= 0x7A: s += chr(c - 0x20) # lowercase -> uppercase
        else: s += '.'
    return s

print('=== Boot sector (T1 S0) ===')
boot = img[0:256]
for i in range(0, 64, 16):
    hex_str = ' '.join(f'{boot[i+j]:02x}' for j in range(16))
    print(f'{i:04x}: {hex_str}')

print()
print('=== SYSTEM.PASCAL first sector (T4 S1) ===')
off = d64_off(4, 1)
sec = img[off:off+256]
load_addr = sec[2] | (sec[3] << 8)
print(f'Link: T={sec[0]} S={sec[1]}')
print(f'Load addr: ${load_addr:04x}')
print(f'First 16 data bytes (SYSTEM.PASCAL): {" ".join(f"{sec[4+j]:02x}" for j in range(16))}')

print()
print('=== Directory (T18 S1..S4) ===')
for dir_s in range(1, 5):
    off = d64_off(18, dir_s)
    dir_sec = img[off:off+256]
    next_t = dir_sec[0]
    next_s = dir_sec[1]
    print(f'--- T18 S{dir_s} (next: T{next_t} S{next_s}) ---')
    for i in range(8):
        ent_off = 2 + i * 32
        typ = dir_sec[ent_off]
        if typ == 0: 
            print(f'  [{i}] empty')
            continue
        t = dir_sec[ent_off+1]
        s = dir_sec[ent_off+2]
        name_b = dir_sec[ent_off+3:ent_off+19]
        name = petscii_to_ascii(name_b).strip()
        blk = dir_sec[ent_off+28] | (dir_sec[ent_off+29] << 8)
        ftype = {0x80: 'DEL', 0x81: 'SEQ', 0x82: 'PRG', 0x83: 'USR', 0x84: 'REL'}.get(typ & 0x8F, f'${typ:02x}')
        closed = '' if typ & 0x40 else ' (open)'
        locked = ' (locked)' if typ & 0x80 else ''
        print(f'  [{i}] {ftype:3s} T{t:2d} S{s:2d}  {name:16s}  {blk} blocks')
