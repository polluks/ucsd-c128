; da65 V2.19 - Git cc3c40c54
; Created:    2026-06-01 13:26:09
; Input file: /root/ai/ucsd-c128/SYSTEM.COMODORE
; Page:       1


        .setcpu "6502"

L0004           := $0004
L0007           := $0007
L0008           := $0008
zp_0A           := $000A
zp_0B           := $000B
zp_13           := $0013
zp_14           := $0014
zp_15           := $0015
L0020           := $0020
zp_31           := $0031
zp_32           := $0032
zp_37           := $0037
zp_38           := $0038
zp_39           := $0039
zp_3A           := $003A
zp_3D           := $003D
zp_3E           := $003E
L0040           := $0040
L0079           := $0079
zp_a1           := $00A1
zp_a2           := $00A2
zp_a3           := $00A3
zp_a4           := $00A4
zp_a5           := $00A5
zp_a6           := $00A6
zp_a7           := $00A7
zp_a8           := $00A8
L01E7           := $01E7
L02A2           := $02A2
L08A5           := $08A5
L0920           := $0920
L09D4           := $09D4
L0EA4           := $0EA4
L0F20           := $0F20
L0F65           := $0F65
L1020           := $1020
L1B20           := $1B20
L200C           := $200C
L2020           := $2020
L202C           := $202C
L2065           := $2065
L2068           := $2068
L20B0           := $20B0
L2200           := $2200
L2323           := $2323
L2401           := $2401
L344B           := $344B
L3F65           := $3F65
L5400           := $5400
L5420           := $5420
L5900           := $5900
LA7EC           := $A7EC
LB228           := $B228
LD398           := $D398
LD47B           := $D47B
LD721           := $D721
LE724           := $E724
PIA_DDRA        := $E810
PIA_PRA         := $E811
VIA1_PRA        := $E820
VIA1_PRB        := $E821
VIA1_DDRA       := $E822
VIA1_DDRB       := $E823
VIA1_ACR        := $E837
PIA_DATA        := $E840
VIA2_PRB        := $E845
VIA2_PCR        := $E84D
VIA2_DDRA       := $E8F0
KRN_SCNKEY      := $FF9F
KRN_READST      := $FFB7
KRN_CHRIN       := $FFCF
KRN_CHROUT      := $FFD2
KRN_SETTMO      := $FFDB
KRN_ACPTR       := $FFDE
KRN_CIOUT       := $FFE1
KRN_UNLSN       := $FFE4
KRN_UNTLK       := $FFE7
KRN_LISTN       := $FFEA
KRN_TALK        := $FFED
KRN_PLOT        := $FFF0

.segment        "comodore": absolute

        .byte   $26,$0F,$4C,$A3,$63,$03,$4F,$01
        .byte   $0F,$53,$59,$53,$54
L6016:  .byte   $45,$4D,$2E,$43,$4F,$4D,$4F,$44
        .byte   $4F,$52,$45,$A5,$A1,$85,$A7,$A5
        .byte   $A2,$85,$A8,$A2,$4E,$18,$A5
init_segptr_setup:
        .byte   $A7,$69,$06,$85,$A7,$90,$02,$E6
        .byte   $A8,$4C,$39,$60,$18,$A5,$A7,$69
        .byte   $1A,$85,$A7,$90,$02,$E6,$A8,$CA
        .byte   $D0,$03,$4C,$3C,$60,$A0,$00,$B9
        .byte   $06,$60,$A8,$B1,$A7,$D9,$06,$60
        .byte   $D0,$E2,$88,$10,$F6,$A5,$A7,$38
        .byte   $E9,$06,$85,$A7,$B0,$02,$C6,$A8
        .byte   $A0,$03,$B1,$A7,$99,$A3,$00,$88
        .byte   $10,$F8,$60,$20,$65,$61,$A5,$0A
        .byte   $C9,$04,$90,$01,$60,$AD,$04,$60
        .byte   $0A,$85,$39,$AD,$05,$60,$2A,$85
        .byte   $3A,$06,$39,$26,$3A,$A9,$01,$85
        .byte   $3D,$A9,$00,$85,$3E,$A5,$31,$85
        .byte   $37,$A5,$32,$85,$38,$A5,$38,$CD
        .byte   $05,$60,$90,$1C,$D0,$07,$A5,$37
        .byte   $CD,$04,$60,$90
init_copy_global:
        .byte   $13,$38,$A5,$37,$ED,$04,$60,$85
        .byte   $37,$A5,$38,$ED,$05,$60,$85,$38
        .byte   $E6,$3D,$D0,$DD,$A5,$37,$0A,$85
        .byte   $3B,$A5,$38,$2A,$85,$3C,$06,$3B
        .byte   $26,$3C,$E6,$3B,$D0,$02,$E6,$3C
        .byte   $AD,$0C,$63,$C5,$3D,$F0,$10,$AD
        .byte   $0C,$63,$F0,$03,$20,$7F,$63,$A5
        .byte   $3D,$8D,$0C,$63,$20,$1B,$63,$20
        .byte   $51,$63,$A5,$3C,$C5,$3A,$90,$23
        .byte   $D0,$08,$A5,$3B,$C5,$39,$90,$1B
        .byte   $F0,$19,$AD,$0C,$63,$85,$37,$20
        .byte   $7F,$63,$A6,$37,$E8,$8E,$0C,$63
        .byte   $26,$19,$20,$1B,$63,$A9,$01,$85
        .byte   $3B,$A9,$00,$85,$3C,$A5,$34,$D0
        .byte   $11,$A5,$33,$C9,$80,$B0,$0B,$A5
        .byte   $33,$85,$18,$A5,$34,$85,$19,$4C
        .byte   $26,$61
func_0122:
        .byte   $A9,$80,$85,$18,$A9,$00,$85,$19
        .byte   $38,$A5,$33,$E5,$18,$85,$33,$A5
        .byte   $34,$E5,$19,$85,$34,$A5,$35,$85
        .byte   $1A,$A5,$36,$85,$1B,$18,$A5,$35
        .byte   $65,$18,$85,$35,$A5,$36,$65,$19
        .byte   $85,$36,$AD,$09,$63,$85,$16,$AD
        .byte   $0B,$63,$85,$17,$20,$C3,$61,$E6
        .byte   $3B,$D0,$02,$E6,$3C,$A5,$33,$05
        .byte   $34,$F0,$03,$4C,$E0,$60,$60,$68
        .byte   $A8,$68,$AA,$68,$85,$0C,$68,$85
        .byte   $0D,$68,$85,$31,$68
L6180:  .byte   $85,$32,$68,$85,$33,$68,$85,$34
        .byte   $68,$85,$35,$68,$85,$36,$68,$85
        .byte   $0A,$68,$85,$0B,$68,$85,$06,$68
        .byte   $85,$07,$A5,$0D,$48,$A5,$0C,$48
        .byte   $8A,$48,$98,$48,$60,$A9,$00,$85
        .byte   $14,$A5,$16,$20,$1A,$62,$B0,$1D
        .byte   $A5,$17,$20,$97,$62,$B0,$16,$A0
        .byte   $00,$B1,$1A,$20
func_01B3:
        .byte   $07,$62,$B0,$0D,$20,$F4,$61,$D0
        .byte   $F2,$20,$00,$63,$B0,$03,$A2,$00
        .byte   $60,$A2,$09,$60,$A9,$00,$85,$15
        .byte   $A5,$16,$20,$17,$62,$B0,$23,$A5
        .byte   $17,$20,$89,$62,$B0,$1C,$A9,$00
        .byte   $A6,$15,$D0,$05,$20,$B9,$62,$B0
        .byte   $11,$A0,$00,$91,$1A,$20,$F4,$61
        .byte   $D0,$EC,$20,$FA,$62,$B0,$03,$A2
        .byte   $00,$60,$A2,$09,$60,$E6,$1A,$D0
        .byte   $02,$E6,$1B,$A5,$18,$26,$05,$D0
        .byte   $02,$C6,$19,$C6,$18,$A5,$18,$05
        .byte   $19,$60,$A6,$14,$F0,$05,$48,$20
        .byte   $41,$62,$68,$85,$13,$A9,$01,$85
        .byte   $14,$60
        ora     #$40
ser_output:
        bit     $2009
        pha
        jsr     L62A9
        lda     #$3C
        sta     VIA1_PRB
        lda     zp_14
        beq     L6245
        lda     #$34
        sta     PIA_PRA
        jsr     L6241
L6241           := * + 1
        lda     #$3C
        sta     PIA_PRA
L6245:  pla
        sta     zp_13
L6248:  lda     PIA_DATA
        bpl     L6248
        jsr     L62A1
        lda     #$3C
        sta     VIA1_DDRB
        lda     PIA_DATA
        and     #$41
        cmp     #$41
        beq     L6281
        lda     zp_13
ser_input_bit:
        eor     #$FF
        sta     VIA1_DDRA
L6265:  bit     PIA_DATA
L6269           := * + 1
        bvc     L6265
        lda     #$34
        sta     VIA1_DDRB
        lda     #$FF
        sta     VIA2_PRB
L6274:  lda     PIA_DATA
        bit     VIA2_PCR
        bvs     L6281
        lsr     a
        bcc     L6274
        clc
L6281           := * + 1
        bit     zp_38
L6282:  lda     #$3C
        sta     VIA1_DDRB
        lda     #$FF
        sta     VIA1_DDRA
        lda     #$00
        sta     zp_14
        rts

        ora     #$F0
        sta     zp_13
        jmp     L6241

ser_control:
L629A           := * + 2
        jsr     L6282
        jsr     L62B0
        lda     #$34
L62A1           := * + 1
        sta     VIA1_PRB
        jmp     L629A

        jsr     L6282
L62A9:  lda     PIA_DATA
        ora     #$04
        bne     L62C4
L62B0:  lda     PIA_DATA
        and     #$FB
L62B5:  jmp     L62B5

        lda     PIA_DATA
        ora     #$02
        bne     L62C4
        lda     PIA_DATA
        and     #$FD
L62C4:  sta     PIA_DATA
        rts

ser_input:
        jsr     L62F4
        jsr     L62A9
        lda     #$FF
        sta     VIA2_PRB
L62D3:  bit     VIA2_PCR
        bvs     ser_close
        bit     PIA_DATA
        bmi     L62D3
        jsr     L62B0
        bit     PIA_DDRA
        bvs     L62E9
        lda     #$01
        sta     zp_15
L62E9:  lda     VIA1_PRA
        eor     #$FF
        pha
        lda     #$3C
        sta     VIA1_PRB
L62F4:  bit     PIA_DATA
        bpl     L62F4
        jsr     L62F4
        pla
        clc
        rts

ser_close:
        jsr     L62B0
        sec
        lda     #$34
        sta     VIA1_PRB
        rts

        .byte   $26,$10,$20,$A1,$62,$A9,$5F,$2C
        .byte   $A9,$3F,$20,$1C,$62,$4C,$9A,$62
        .byte   $00,$08,$00,$02,$01,$30,$3A,$50
        .byte   $41,$53,$43,$41,$4C,$30,$2C,$CC
        .byte   $80,$0D,$63,$AD,$0A,$63,$09,$30
        .byte   $8D,$0D,$63,$AD,$0C,$63,$09,$30
        .byte   $8D,$15,$63,$AD,$19,$63,$85,$1A
        .byte   $AD,$1A,$63,$85,$1B,$A9,$0C,$85
        .byte   $18,$A9,$00,$85,$19,$AD,$09,$63
        .byte   $85,$16,$AD,$0B,$63,$85,$17,$4C
        .byte   $98,$61,$50,$00,$00,$00,$00,$4A
        .byte   $63,$AD,$0B,$63,$8D,$4B,$63,$A5
        .byte   $3B,$8D,$4C,$63,$A5,$3C
L636F:  .byte   $8D,$4D,$63,$AD,$4F,$63,$85,$1A
        .byte   $AD,$50,$63,$85,$1B,$A9,$05,$85
        .byte   $18,$A9,$00,$85,$19,$AD,$09,$63
        .byte   $85,$16,$A9,$0F,$85,$17,$4C,$98
        .byte   $61,$AD,$09,$63,$20,$1A,$62,$B0
        .byte   $16,$A9,$E0,$0D,$0B,$63,$20,$97
        .byte   $62,$B0,$0C,$20,$00,$63,$B0,$07
        .byte   $A9,$00,$8D,$0C,$63,$F0,$02,$A9
        .byte   $09,$8D,$08,$63,$60
        ldx     #$FF
        tsx
        cld
        sei
        lda     #$FF
        sta     $9B
        sta     $9C
        lda     #$00
        sta     $C9
        lda     #$FF
        sta     $CA
        lda     #$00
        sta     zp_a1
        lda     #$50
        sta     zp_a2
        jsr     L6016
        .byte   $A5,$A5,$38,$E5,$A3,$85,$B1,$A5
        .byte   $A6,$E5,$A4,$85,$B2,$A2,$09,$06
        .byte   $B1,$26,$B2,$CA,$D0,$F9,$A9,$00
        .byte   $48,$48,$48,$48,$A9,$02,$48,$A9
        .byte   $00,$48,$A5,$B2,$48,$A5,$B1,$48
        .byte   $A5,$A4,$48,$A5,$A3,$48,$20,$65
        .byte   $60,$4C,$00,$04,$00,$D0,$02,$26
        .byte   $1A,$E6,$1B,$A5,$18,$D0,$02,$C6
        .byte   $19,$00,$00,$06,$00,$00,$00,$04
        .byte   $55,$54,$49,$4C,$00,$00,$00
L6421:  .byte   $ED,$03,$12,$00,$02,$D8,$00,$00
        .byte   $00,$00,$00,$00,$06,$00,$09,$00
        .byte   $02,$00,$0D,$44,$49,$53,$4B,$53
        .byte   $49,$5A,$45,$2E,$43,$4F,$44,$45
        .byte   $2E,$3E,$00,$02,$3C,$A0,$09,$00
        .byte   $16,$00,$02,$00,$0C,$4C,$49,$42
        .byte   $52,$41,$52,$59,$2E,$43,$4F,$44
        .byte   $45,$09,$2E,$3E,$00,$02,$71,$A3
        .byte   $16,$00,$37,$00,$02,$00,$0A,$50
        .byte   $41,$54,$43,$48,$2E,$43,$4F,$44
        .byte   $45,$EE,$F4,$09,$2E,$3E,$00,$02
        .byte   $3C,$A0,$37,$00,$53,$00,$02,$00
        .byte   $0B,$44,$45,$43,$4F,$44,$45,$2E
        .byte   $43,$4F,$44,$45,$F4,$09,$2E,$3E
        .byte   $00,$02,$53,$A2,$53,$00,$56,$00
        .byte   $02,$00,$0F,$43,$4F,$50,$59,$44
        .byte   $55,$50,$44,$49,$52,$2E,$43,$4F
        .byte   $44,$45,$00,$02,$2C,$A0,$56,$00
        .byte   $5A,$00,$02,$00,$0F,$4D,$41,$52
        .byte   $4B,$44,$55,$50,$44,$49,$52,$2E
        .byte   $43,$4F,$44,$45,$00,$02,$2C,$A0
        .byte   $5A,$00,$67,$00,$02,$00,$0F,$53
        .byte   $43,$52,$45,$45,$4E,$54,$45,$53
        .byte   $54,$2E,$43,$4F,$44,$45,$00,$02
        .byte   $12,$A3,$67,$00,$73,$00,$02,$00
        .byte   $0E,$53,$43,$52,$45
        eor     $4E
        .byte   $4F
        bvc     L6546
        rol     $4F43
        .byte   $44
        eor     zp_3E
        brk
        .byte   $02
        cmp     (zp_a3),y
        .byte   $73
        brk
        adc     $0200,x
        brk
        ora     $4F43
        eor     $5250
        rol     $06
        eor     $53
        .byte   $53
        rol     $4F43
        .byte   $44
        eor     $2E
        rol     $0200,x
        .byte   $3C
        ldy     #$7D
        brk
        txs
        brk
        .byte   $02
        brk
        ora     #$58
        .byte   $52
        eor     $46
        rol     $4F43
        .byte   $44
L6528:  eor     $1C
        inc     $09F4
        rol     a:zp_3E
        .byte   $02
        .byte   $3C
        ldy     #$9A
        brk
        ldx     #$00
        .byte   $02
        brk
        asl     $4552
        .byte   $43
        .byte   $4F
        lsr     $45,x
        .byte   $52
        rol     $2E47
        .byte   $43
        .byte   $4F
L6546:  .byte   $44
        eor     zp_3E
        brk
        .byte   $02
        .byte   $5C
        ldy     #$A2
        brk
        sbc     ($00,x)
        .byte   $02
        brk
        .byte   $0B
        .byte   $4B
        eor     $52
        lsr     $4C45
        rol     $4F43
        .byte   $44
        eor     $F4
        ora     #$2E
        rol     $0200,x
L6565:  .byte   $22
        ldx     #$E1
        brk
        nop
        brk
        .byte   $02
        brk
        asl     $4F43
L6572           := * + 2
        eor     $414D
L6574           := * + 1
        lsr     $4944
        .byte   $4F
        rol     $4F43
        .byte   $44
        eor     zp_3E
        brk
        .byte   $02
        eor     (zp_a2),y
        nop
        brk
        beq     L6585
L6585:  .byte   $02
        brk
        ora     $4552
        eor     $4154
        jmp     L344B

        rol     $4F43
        .byte   $44
        eor     $2E
        rol     $0200,x
        .byte   $D4
        .byte   $A3
        beq     L659D
L659D:  .byte   $F3
        brk
        .byte   $02
        brk
        ora     $4843
        eor     $43
        .byte   $4B
        .byte   $53
        eor     $4D,x
        rol     $4F43
        .byte   $44
        eor     $2E
        rol     $0200,x
        ora     $A0,x
        .byte   $F3
        brk
        inc     $00,x
        .byte   $02
        brk
        ora     $4944
        .byte   $53
        .byte   $4B
        .byte   $43
        .byte   $4F
        bvc     L661D
        rol     $4F43
        .byte   $44
        eor     $2E
        rol     $0200,x
        sbc     zp_a2
        inc     $00,x
        sbc     $0200,x
        brk
        asl     $4F46
        .byte   $52
        eor     $5441
        .byte   $54
        eor     $52
        rol     $4F43
        .byte   $44
        eor     $45
        brk
        .byte   $02
        .byte   $DB
        ldx     #$FD
        brk
        ora     ($01,x)
        ora     $00
        asl     $4F46
        .byte   $52
        eor     $5441
        .byte   $54
        eor     $52
        rol     $4144
        .byte   $54
        eor     ($41,x)
        brk
        .byte   $02
        .byte   $DB
        ldx     #$00
        brk
        brk
        brk
        brk
        brk
        rol     $11
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        .byte   $43
        .byte   $4F
        .byte   $44
        eor     $00
        .byte   $02
L661D:  .byte   $DB
        ldx     #$0A
        ora     ($0E,x)
        ora     ($05,x)
        brk
        .byte   $0F
        lsr     $4F
        .byte   $52
        eor     $5441
        .byte   $54
        eor     $52
        .byte   $32
        rol     $4144
        .byte   $54
        eor     ($00,x)
        .byte   $02
        .byte   $DB
        ldx     #$00
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$26,$1B
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00
L6767:  .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$26,$07,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
L6877:  .byte   $00
L6878:  .byte   $00,$00,$00,$00
L687C:  .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00
L688D:  .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
L68ED:  .byte   $00
L68EE:  .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$26,$12,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00
L6920:  .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00
L6964:  .byte   $00,$00
L6966:  .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00
L6970:  .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00
L69A2:  .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$26
        .byte   $1C,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$26
        .byte   $08,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$26
        .byte   $13,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00
L6C20:  .byte   $00,$00,$00,$01,$00,$55,$01,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00
L6C61:  .byte   $00,$00,$42,$41,$52,$52,$59,$59
        .byte   $4F,$55,$20,$20,$20,$20,$20,$20
        .byte   $20,$20
L6C73:  .byte   $20,$20,$20,$20,$20,$20,$20,$20
        .byte   $20,$20,$20,$20,$20,$20,$20,$20
        .byte   $20,$20,$20,$20,$20,$20,$20,$20
        .byte   $20,$20,$20,$20,$20,$20,$20,$20
        .byte   $20,$20,$20,$20,$20,$20,$20,$20
        .byte   $20,$20,$20,$20,$20,$20,$20,$20
        .byte   $20,$20,$20,$20,$20,$20,$20,$20
        .byte   $20,$20,$20,$20,$20,$20,$20,$20
        .byte   $20,$20,$20,$20,$20,$20,$20,$20
        .byte   $20,$20,$20,$20,$20,$20,$20,$20
        .byte   $20,$20,$20,$20,$20,$20,$20,$20
        .byte   $20,$20,$20,$20,$20,$20,$20,$20
        .byte   $20,$20,$20,$20,$20,$20,$20,$20
        .byte   $20,$20,$20,$20,$20,$20,$20,$20
        .byte   $01,$02,$00,$02,$00,$02,$00,$02
        .byte   $00,$02,$00,$02,$00,$02,$00,$02
        .byte   $00,$02,$00,$02,$00,$02,$00,$02
        .byte   $00,$02,$00,$02,$00,$02,$00,$02
        .byte   $00,$00,$00,$00,$00,$00,$26,$09
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$02,$80
L6D27:  .byte   $00,$80,$00,$80,$00,$80,$00,$80
        .byte   $00,$80,$00,$80,$00,$80,$00,$80
        .byte   $00,$80,$00,$80,$00,$80,$00,$80
        .byte   $00,$80,$00,$80,$00,$80,$03,$01
        .byte   $0F,$00,$04,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        .byte   $13
        asl     $D3
        clc
        .byte   $52
        sbc     #$52
        sbc     #$5D
        ora     ($78,x)
        sed
        .byte   $02
        brk
        brk
        .byte   $02
        ora     ($00,x)
        brk
        brk
        ora     $53
        .byte   $54
        eor     $46,x
        lsr     $23
        asl     $01,x
        brk
        lsr     $35
        brk
        brk
        .byte   $64
        brk
        ora     ($00,x)
        .byte   $12
        ora     ($B8,x)
        .byte   $0B
        iny
        .byte   $5F
        cpy     #$18
        .byte   $D3
        clc
        dec     $262D
        .byte   $14
L6E0C           := * + 1
        bpl     L6E3A
        .byte   $14
        .byte   $67
        cpy     #$18
        .byte   $D3
        clc
        .byte   $5C
        rol     a
        .byte   $7C
        sbc     #$8C
        .byte   $14
        txa
        .byte   $3C
        ora     ($00,x)
        .byte   $80
        brk
        .byte   $D3
        clc
        .byte   $32
        and     ($7C),y
        sbc     #$01
        brk
        .byte   $54
        ora     ($00,x)
        brk
        .byte   $42
        eor     ($52,x)
        .byte   $52
        eor     $4F59,y
        eor     $01,x
        brk
        cmp     a:$00
        brk
        brk
L6E3A:  brk
        brk
        brk
        .byte   $97
        ora     ($00,x)
        brk
        txs
        ora     ($03,x)
        .byte   $72
        asl     $1770
        txs
L6E49:  ora     ($03,x)
        .byte   $72
        asl     $1770
        txs
        ora     ($03,x)
        .byte   $72
        asl     $1770
        txs
        ora     ($03,x)
        .byte   $82
        .byte   $80
        .byte   $02
        php
        sta     L7200,x
        .byte   $0B
L6E61:  bvs     L6E7A
        txs
        ora     ($03,x)
        .byte   $72
L6E69           := * + 2
        asl     $1770
        txs
        ora     ($03,x)
        .byte   $72
        asl     $1770
        txs
        ora     ($03,x)
        .byte   $82
        .byte   $80
        asl     L9D08
        brk
L6E7A:  .byte   $72
        .byte   $0B
        bvs     L6E95
        txs
        ora     ($02,x)
        stx     $81
        .byte   $02
        .byte   $72
        .byte   $07
        bvs     L6E9F
        brk
        txs
L6E8B           := * + 1
        ora     ($02,x)
        .byte   $72
        asl     $70
        .byte   $17
        sbc     (L0007),y
        txs
        ora     ($03,x)
L6E95:  .byte   $72
        asl     $1770
        sta     $81
        .byte   $02
        sta     ($30,x)
L6E9F           := * + 1
        asl     $DA01,x
        .byte   $D4
        dec     L8185
        .byte   $02
        stx     $01
        brk
        sta     ($00,x)
        .byte   $02
        brk
        brk
        bvs     L6EC2
        brk
        bvs     L6ED1
        brk
        bcs     L6E8B
        .byte   $D7
        brk
        txs
        ora     ($03,x)
        .byte   $82
        .byte   $80
        plp
        php
        sta     L7200,x
L6EC2:  .byte   $0B
        bvs     L6EDC
        txs
        ora     ($02,x)
        stx     $81
        ora     ($72,x)
        .byte   $07
        bvs     L6EE6
        brk
        txs
L6ED1:  ora     ($02,x)
        .byte   $72
        asl     $70
        .byte   $17
        sbc     (L0007),y
        txs
        ora     ($03,x)
L6EDC:  .byte   $72
        asl     $1770
        sta     $81
        .byte   $02
        stx     $01
        brk
L6EE6:  sta     ($00,x)
        .byte   $02
        sta     $81
        ora     ($EE,x)
        brk
        bvs     L6F02
        brk
        bvs     L6F11
        lda     $81
        .byte   $03
        sta     $81
        .byte   $03
        brk
        .byte   $D3
        rol     $9A
        ora     ($03,x)
        .byte   $07
        brk
        .byte   $73
L6F02:  .byte   $03
        bvs     L6F1C
        txs
        ora     ($03,x)
        .byte   $82
        rol     zp_0A
        .byte   $80
        .byte   $42
        php
        sta     L7200,x
L6F11:  .byte   $0B
        bvs     L6F2B
        txs
        ora     ($03,x)
        ora     L7300
        .byte   $03
L6F1C           := * + 1
        bvs     L6F34
        txs
        ora     ($03,x)
L6F20:  .byte   $72
L6F21:  asl     $1770
        sta     $81
        ora     (zp_0A,x)
        .byte   $B2
        .byte   $9F
L6F2B           := * + 1
        sta     $81
        .byte   $03
        brk
        bcs     L6ED1
        .byte   $D4
        dey
        sta     $81
L6F34:  .byte   $02
        stx     $01
        brk
        sta     ($00,x)
        .byte   $02
        .byte   $02
        brk
        bvs     L6F51
        brk
        bvs     L6F60
        brk
        .byte   $D2
        rol     $86,x
        ora     (L0007,x)
        brk
        .byte   $80
        .byte   $FF
        .byte   $CB
        .byte   $D7
        ora     ($85,x)
        sta     ($01,x)
L6F51:  cpy     $85
        sta     ($02,x)
        stx     $01
        brk
        sta     ($00,x)
        .byte   $02
        .byte   $02
        brk
        bvs     L6F72
        brk
L6F60:  bvs     L6F80
        brk
L6F63:  .byte   $D3
        .byte   $14
        txs
        ora     ($03,x)
        .byte   $82
        .byte   $80
        .byte   $4F
        php
L6F6C:  sta     L7200,x
        .byte   $0B
        bvs     L6F89
L6F72:  txs
L6F73:
L6F74           := * + 1
        ora     ($03,x)
        .byte   $72
        asl     $1770
        txa
        .byte   $14
        txs
        ora     ($03,x)
        .byte   $82
        .byte   $80
L6F80:  .byte   $5B
        php
        sta     L7200,x
        .byte   $0B
        bvs     L6F9F
        txs
L6F89:  ora     ($03,x)
        .byte   $72
        asl     $1770
        txa
        .byte   $14
        txs
        ora     ($03,x)
        .byte   $82
        .byte   $80
        .byte   $67
        php
        sta     L7200,x
        .byte   $0B
        bvs     L6FB5
        txs
L6F9F:  ora     ($03,x)
        .byte   $72
        asl     $1770
        .byte   $9A,$01,$03,$72,$0E,$70,$17,$9A
        .byte   $01,$03,$82,$80,$73,$08,$9D,$00
L6FB5:  .byte   $72,$0B,$70,$17,$9A,$01,$04,$72
        .byte   $0D,$70,$17,$96,$00,$00,$01,$00
        .byte   $00,$00,$16,$44,$49,$53,$4B,$20
        .byte   $53,$49,$5A,$45,$20,$43,$48,$41
        .byte   $4E,$47,$45,$52,$20,$5B,$41,$32
        .byte   $5D,$5D,$32,$20,$20,$43,$68,$61
        .byte   $6E,$67,$65,$20,$64,$69,$72,$65
        .byte   $63,$74,$6F,$72,$79,$20,$73,$69
        .byte   $7A,$65,$20,$6F,$6E,$20,$77,$68
        .byte   $61,$74,$20
L7000:  .byte   $75,$6E,$69,$74,$3F,$20,$28,$34
        .byte   $2C,$26,$16,$35,$2C,$39,$2E,$2E
        .byte   $31,$32,$29,$20,$20,$32,$20,$20
        .byte   $57,$68,$61,$74,$20,$69,$73,$20
        .byte   $6E,$65,$77,$20,$64,$69,$72,$65
        .byte   $63,$74,$6F,$72,$79,$20,$73,$69
        .byte   $7A,$65,$20,$69,$6E,$20,$35,$31
        .byte   $32,$20,$62,$79,$74,$65,$20,$62
        .byte   $6C,$6F,$63,$6B,$73,$20,$3F,$20
        .byte   $20,$18,$20,$20,$4E,$6F,$20,$73
        .byte   $75,$63,$68,$20,$62,$6C,$6F,$63
        .byte   $6B,$20,$6F,$6E,$20,$64,$69,$73
        .byte   $6B,$21,$21,$17,$20,$20,$44,$49
        .byte   $52,$45,$43,$54,$4F,$52,$59
L706F:  .byte   $20,$57,$52,$49,$54,$45,$20,$45
        .byte   $52,$52,$4F,$52,$16,$20,$20,$44
        .byte   $49,$52,$45,$43,$54,$4F,$52,$59
        .byte   $20,$52,$45,$41,$44,$20,$45,$52
        .byte   $52,$4F,$52,$52,$17,$20,$20,$4E
        .byte   $6F,$20,$73,$75,$63,$68,$20,$64
        .byte   $69,$73,$6B,$20,$6F
        ror     L6C20
        adc     #$6E
        adc     $21
        and     L0020
        jsr     L6E49
        .byte   $73
        adc     $72
        .byte   $74
        jsr     L7973
        .byte   $73
        .byte   $74
        adc     $6D
        jsr     L6964
        .byte   $73
        .byte   $6B
        jsr     L6E61
        .byte   $64
        jsr     L7270
        adc     $73
        .byte   $73
        jsr     L6572
        .byte   $74
        adc     $72,x
        ror     a:$0C
        ora     ($00,x)
        eor     $58
        .byte   $54
        .byte   $52
        eor     ($49,x)
        .byte   $4F
        jsr     L0004
        bvc     L7122
        .byte   $53
        .byte   $43
        eor     ($4C,x)
        eor     #$4F
        .byte   $03
        brk
        jsr     L2020
        jsr     L2020
        jsr     L0020
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        rol     $0D
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
L7122:  brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
L7200:  brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        rol     $17
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        ora     ($00,x)
        inc     a:zp_0A
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
L7266:  brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
L7270           := * + 1
        eor     #$56
        bmi     L72BF
        eor     #$42
        .byte   $52
        eor     (L0020,x)
        jsr     L2020
        jsr     L2020
        jsr     L2020
        jsr     L2020
        jsr     L2020
        jsr     L2020
        jsr     L2020
        jsr     L2020
        jsr     L2020
        jsr     L2020
        jsr     L2020
        .byte   $20,$20,$20,$20,$20,$20,$20,$20
        .byte   $20,$20,$20,$20,$20,$20,$20,$20
        .byte   $20,$20,$20,$20,$20,$20,$20,$20
        .byte   $20,$20,$20,$20,$20,$20,$20,$20
        .byte   $20,$20,$20,$20,$20,$20
L72BF:  .byte   $20,$20,$20,$20,$20,$20,$20,$20
        .byte   $20,$20,$20,$20,$20,$20,$20,$20
        .byte   $20,$20,$20,$20,$20,$20,$20,$20
        .byte   $20,$20,$20,$20,$20,$20,$20,$20
        .byte   $20,$20,$20,$20,$20,$20,$20,$20
        .byte   $20,$20,$20,$20,$20,$20,$20,$20
        .byte   $01,$02,$00,$02,$00,$02,$00,$02
        .byte   $00,$02,$00,$02,$00,$02,$00,$02
        .byte   $00
L7300:  .byte   $02,$00,$02,$00,$02,$00,$02,$00
        .byte   $02,$26,$18,$00,$02,$00,$02,$00
        .byte   $02,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
L7320:  .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$02,$80,$00,$80,$00,$80,$00
        .byte   $80,$00,$80,$00,$80,$00,$80,$00
        .byte   $80,$00,$80,$00,$80,$00,$80,$00
        .byte   $80,$00,$80,$00,$80,$00,$80,$00
        .byte   $80,$E4,$00,$32,$00,$0B,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00
L7361:  .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$28,$13,$06,$EE,$13,$44,$00
        .byte   $68,$01,$B0,$FE,$0F,$00,$29,$14
        .byte   $00,$02,$01,$00,$00,$00,$03,$4C
        .byte   $49,$42,$D0,$E5,$3E,$11,$01
L7400:  .byte   $00
L7401:  .byte   $E6,$33,$00,$00,$A0,$00,$01,$00
        .byte   $25,$04,$00,$02,$AA,$A0,$DB,$13
        .byte   $C5,$06,$2A,$DC,$C4,$2B,$06,$2B
        .byte   $AA,$A0,$DB,$13,$EE,$13,$4E,$28
        .byte   $12,$F0,$E8,$16,$0C,$3C,$01,$00
        .byte   $80,$00,$EE,$13,$86,$2F,$12,$F0
        .byte   $01,$00,$ED,$0A,$00,$00,$49,$56
        .byte   $30,$4C,$49,$42,$52,$41,$01,$00
        .byte   $67,$08,$00,$00
L7445:  .byte   $00,$00,$00
L7448:  .byte   $00,$29,$00,$00,$00,$85,$61,$D4
        .byte   $06,$21,$20,$74,$02,$8A,$05,$9A
        .byte   $01,$03,$75,$0E,$96,$02,$00,$59
        .byte   $00
L7461:  .byte   $29,$00,$60,$84,$2A,$AC,$50,$0A
L7469:  .byte   $85,$67,$91,$02,$9A,$01
L746F:  .byte   $03,$07,$00,$76,$03,$9A,$01,$03
        .byte   $82,$80,$02,$08,$9D,$00,$75,$0B
        .byte   $9A,$01,$03,$60
        tya
        brk
        adc     zp_0B,x
        .byte   $72
        .byte   $0F
        ora     ($73,x)
        .byte   $03
        stx     $2B,y
        brk
        lsr     $01
        .byte   $03
        ora     ($87,x)
        sta     ($06,x)
        brk
        .byte   $D2
        asl     zp_31
        ldy     $81
        ora     ($8A,x)
        .byte   $04
        bmi     L7445
        sta     ($01,x)
        brk
        ldy     $81
        .byte   $02
        .byte   $87
        sta     ($01,x)
        tya
        .byte   $D3
        .byte   $23
        .byte   $87
        sta     ($01,x)
        sei
        tya
        lda     ($87),y
        sta     ($02,x)
        .byte   $87
        sta     ($05,x)
L74B9:  .byte   $0F
        sbc     $B18D
        lda     ($D4,x)
        bpl     L7448
        sta     ($01,x)
        sei
        ldy     $81
        ora     ($87,x)
        sta     ($02,x)
        sbc     L81A4
        .byte   $02
        txa
        cmp     L8187,x
        ora     ($98,x)
        lda     ($87),y
        sta     ($02,x)
        .byte   $87
        sta     ($05,x)
        .byte   $0F
L74DE           := * + 2
        sbc     $B08D
        lda     ($D4,x)
        .byte   $7C
        .byte   $87
        sta     ($05,x)
        .byte   $0F
        sbc     $A48F
        sta     ($05,x)
        .byte   $87
        sta     ($01,x)
        .byte   $E7
        ora     (zp_a4,x)
        sta     ($03,x)
        .byte   $87
        sta     (L0004,x)
        .byte   $87
        sta     ($03,x)
        .byte   $87
        sta     ($05,x)
        .byte   $D7
        .byte   $02
        cmp     $00
L7500:  .byte   $02
        .byte   $87
L7503           := * + 1
        sta     (L0004,x)
        .byte   $E7
        .byte   $02
L7506:  .byte   $87
        sta     ($03,x)
        and     $0E
        .byte   $E7
        jsr     L8187
        ora     $D7
        .byte   $04
        cmp     $00
        .byte   $04
        .byte   $87
        sta     (L0004,x)
        .byte   $E7
        asl     $87
        sta     ($03,x)
        .byte   $E7
        rts

        .byte   $87
L7520:  sta     ($05,x)
        .byte   $D7
        ora     ($C5,x)
        brk
        ora     ($87,x)
        sta     (L0004,x)
        .byte   $E7
        .byte   $07
        .byte   $87
        sta     ($03,x)
        .byte   $E7
        bvs     L74B9
        sta     ($05,x)
        .byte   $D7
        ora     ($78,x)
        cpy     $87
        sta     (L0004,x)
        .byte   $E7
        php
        .byte   $87
        sta     ($03,x)
        .byte   $E7
        .byte   $80
        .byte   $80
        .byte   $87
        sta     ($05,x)
        .byte   $D7
        ora     ($C5,x)
        brk
        ora     ($87,x)
        sta     (L0004,x)
        .byte   $E7
        ora     #$87
        sta     ($03,x)
        .byte   $E7
        .byte   $80
        bcc     L74DE
        sta     ($05,x)
        .byte   $D7
        .byte   $04
        cmp     $00
        .byte   $04
        txa
        .byte   $1B
        .byte   $87
        sta     (L0004,x)
        .byte   $E7
        .byte   $02
        stx     $80
        ldx     #$C5
        brk
        .byte   $04
        .byte   $87
        sta     (L0004,x)
        .byte   $E7
        .byte   $07
L7570:  brk
        cpy     $87
L7573:  sta     (L0004,x)
        .byte   $E7
        asl     $03
        brk
        brk
        dex
        stx     $81,y
        asl     $00
        .byte   $47
        .byte   $02
        .byte   $07
        brk
        plp
        .byte   $0F
L7586           := * + 1
        sbc     L688D
        brk
        ror     a
        and     $B300,y
        .byte   $D4
        asl     a
        and     $ED0F,y
        sta     $B320
        .byte   $9F
        ror     a
        txa
        .byte   $02
        ora     ($6A,x)
        .byte   $22
        .byte   $D4
        adc     ($30),y
        tya
        .byte   $D2
        .byte   $0B
        stx     $01
        sta     ($01,x)
        ora     ($77,x)
        .byte   $04
        bmi     L7616
        txa
        ora     $30,x
        .byte   $6B
        .byte   $23
        sei
        tya
        .byte   $D3
        ora     $23
        sei
        .byte   $6B
        txa
        inc     $23,x
        sta     ($01,x)
        ora     ($77,x)
        .byte   $04
        .byte   $23
        sei
        .byte   $6B
        .byte   $23
        tya
        cpy     zp_39
        .byte   $0F
        sbc     $A5A2
        asl     a
        .byte   $23
        jmp     (LE724)

        ora     ($6D,x)
        bit     $E7
        ora     ($00,x)
        sta     ($00,x)
        .byte   $02
        brk
        bvs     L75F0
        brk
        .byte   $0F
        ror     $2169
        rol     $B2
        .byte   $D4
        .byte   $1B
        and     $E7
        rts

        and     ($D7,x)
        ora     ($03,x)
        brk
        brk
        dex
        and     $E7
L75F0:  jsr     LD721
        .byte   $04
        stx     $80
        ldx     #$C5
        brk
        .byte   $04
        and     ($ED,x)
        adc     #$8A
        cpx     #$24
        .byte   $E7
        sta     ($00,x)
        ora     ($C4,x)
        bit     $E7
        .byte   $80
        cmp     $1825,y
        .byte   $82
        .byte   $80
        asl     $EB
        ora     ($4D,x)
        and     $ED0F,y
L7616           := * + 2
        sta     $B320
        cmp     $70,x
        .byte   $FF
        bmi     L7687
        ora     (L0020,x)
        jmp     (L08A5)

        .byte   $37
        bit     $B2
        .byte   $D4
        ora     #$23
        sei
        .byte   $6B
        .byte   $37
        sbc     L08A5
        txa
        .byte   $F2
        plp
        .byte   $0F
        sbc     $A48F
        ora     #$23
        jmp     (L6D27)

        bit     $E7
        ora     ($28,x)
        .byte   $D7
        .byte   $02
        and     $C5
        brk
        .byte   $02
        bit     $E7
        and     ($28,x)
        .byte   $D7
        .byte   $04
        and     $E7
        .byte   $02
        cmp     $00
        .byte   $04
        bit     $E7
        adc     ($28,x)
        .byte   $D7
        ora     ($25,x)
        .byte   $E7
        asl     $C5
        brk
        ora     ($24,x)
        .byte   $E7
        adc     ($28),y
        .byte   $D7
        ora     ($25,x)
        .byte   $7F
        cpy     $24
        .byte   $E7
        .byte   $80
        sta     ($28,x)
        .byte   $D7
        ora     ($25,x)
        .byte   $E7
        php
        cmp     $00
        ora     ($24,x)
        .byte   $E7
        .byte   $80
        sta     ($28),y
        .byte   $D7
        .byte   $04
        and     $E7
        ora     #$C5
        brk
        .byte   $04
        stx     $09,y
        brk
        .byte   $64
        .byte   $02
        ora     ($00,x)
        and     ($78,x)
L7687:  pla
        and     ($60,x)
        .byte   $00,$A7,$C4,$60,$00,$60,$01,$A7
        .byte   $C8,$60
        ora     ($21,x)
        sei
        iny
        and     (L0020,x)
        cpy     $96
        .byte   $02
        asl     $0503
        ora     ($60,x)
        .byte   $87,$81,$06,$C5,$00,$81,$00,$00
        .byte   $0F,$A4,$81,$04,$A4,$81,$02,$87
        .byte   $81,$02,$87,$81,$04,$B2,$D4,$79
        .byte   $60,$87,$81,$02,$D7,$02,$A4,$81
        .byte   $05,$87,$81,$05,$90,$08,$87,$81
        .byte   $05,$E7,$01,$90,$08,$84,$61,$87
        .byte   $81,$02,$D7,$01,$90,$08,$84,$61
        .byte   $87,$81,$02,$D7,$01,$03,$00,$C9
        .byte   $A4,$81,$01,$84,$71,$87,$81,$02
        .byte   $D7,$01,$90,$08,$84,$80,$81,$87
        .byte   $81,$02,$D7,$01,$90,$08,$87,$81
        .byte   $01,$06,$01,$DA,$D4,$29,$00,$03
        .byte   $A4,$81,$05,$A4,$81,$03,$87,$25
        .byte   $05,$81,$03,$87,$81,$05,$B2,$D4
        .byte   $18,$84,$80,$91,$87,$81,$02,$D7
        .byte   $04,$87,$81,$03,$D7,$01,$90,$08
        .byte   $87,$81,$03,$ED,$A4,$81
L7728:  .byte   $03,$8A,$DF,$87,$81,$02,$ED,$A4
        .byte   $81,$02,$8B,$7E,$FF,$84,$81,$00
        .byte   $90,$08,$84,$80,$D1,$90,$08,$87
        .byte   $81,$06,$60
        cmp     $00
        sta     ($00,x)
        stx     $81,y
        asl     $00
        .byte   $EB
        .byte   $03
        .byte   $04
        brk
        bit     $00
        bcs     L7728
        sta     $00,x
        and     ($68),y
        jsr     LD398
        asl     L6920
        jsr     L6878
        adc     ($81,x)
        ora     ($01,x)
        sty     $09,x
        .byte   $02
        txa
        inc     $A598
        .byte   $02
        brk
        ror     a
        ora     ($E1,x)
        lda     zp_0B
        brk
        sty     $09,x
        ora     $81
        .byte   $F4
        ora     ($B3,x)
        sbc     ($0C),y
        .byte   $82
        .byte   $80
        .byte   $07
        php
        sta     $0391,x
        .byte   $02
        ora     ($00,x)
        bvs     L7799
        rts

        sta     ($01,x)
        ora     ($77,x)
        .byte   $04
        and     ($98),y
        .byte   $D2
        ora     L0020
        lda     $02
        txa
        .byte   $03
        and     (L0020,x)
L7799:  cpy     L0020
        adc     #$20
        tya
        cpy     $00
        stx     $36
        jsr     L01E7
        brk
        ora     ($22,x)
        ora     ($76,x)
        .byte   $02
        ora     ($D3,x)
        .byte   $07
        .byte   $82
        .byte   $80
        .byte   $14
        php
        sta     $0391,x
        .byte   $3A
        .byte   $0F
        sbc     $A5A2
        .byte   $0B
        jsr     L81E6
        brk
        ora     ($B1,x)
        jsr     L81E6
        brk
        sta     ($00,x)
        ora     ($B1,x)
        lda     ($D4,x)
        .byte   $07
        .byte   $82
        .byte   $80
        .byte   $22
        php
        sta     $0391,x
        jsr     L81E6
        brk
        ora     ($D3,x)
        ora     L0020
        .byte   $E7
        ora     ($90,x)
        .byte   $07
        jsr     L80E6
        cmp     ($6A),y
        .byte   $22
        brk
        .byte   $D2
        txa
        txa
        .byte   $3A
        bmi     L7855
        brk
        .byte   $6B
        and     ($98,x)
        .byte   $D3
        .byte   $32
        and     ($78,x)
        tya
        .byte   $D3
        php
        .byte   $32
        ror     a
        .byte   $32
        sbc     $03A5
        txa
        .byte   $02
        brk
        ror     a
        and     ($E7,x)
        .byte   $80
        cmp     ($22),y
        cpy     $00
        stx     $25
        .byte   $0F
        asl     $E721
        ora     ($00,x)
        ora     ($23,x)
        brk
        ror     $02,x
        ora     ($D3,x)
        .byte   $07
        .byte   $82
        .byte   $80
        and     #$08
        sta     $0391,x
        .byte   $22
        .byte   $6B
        and     ($78,x)
        adc     #$8A
        dex
        stx     $05,y
        brk
        brk
        .byte   $04
        brk
        brk
        ora     ($E1,x)
        lda     zp_0A
        ora     ($E1,x)
        lda     zp_0B
        tya
        lda     $02
        tya
        lda     $01
        stx     $00,y
        .byte   $D2
        .byte   $04
        eor     L8400,x
        and     $84,x
        lsr     $50AC,x
        adc     ($77,x)
        .byte   $02
        brk
        sty     $09,x
        ora     $6D
        and     $00
        .byte   $B3
        sbc     (L0004),y
L7855           := * + 1
        sta     ($00,x)
        adc     $256D,x
        sta     ($00,x)
        ora     ($8D,x)
        .byte   $04
        .byte   $A3
        .byte   $6B
        .byte   $23
        .byte   $04
        .byte   $B3
        sbc     (L0004),y
        .byte   $04
        .byte   $6B
        txa
        ora     #$23
        .byte   $80
        rti

        .byte   $B3
        .byte   $D4
        .byte   $03
        .byte   $80
        .byte   $3F
        .byte   $6B
        brk
        rts

        .byte   $81,$00,$01,$23,$8C,$94,$09,$03
        .byte   $00,$D2,$0A,$82,$80,$37,$08,$9D
        .byte   $91,$03,$8B,$81,$00,$87,$60,$23
        .byte   $B2,$F1,$04,$23,$6A,$8A,$03,$87
        .byte   $60
        ror     a
        brk
        ror     L8600
        rol     L0020,x
        brk
        .byte   $22
        .byte   $87
        .byte   $62
        ora     ($76,x)
        .byte   $02
        .byte   $22
        .byte   $D3
        .byte   $1B
        brk
        .byte   $6F
        .byte   $67
        .byte   $82
        .byte   $80
        and     L9D08,x
        php
        sty     zp_0A,x
        .byte   $02
        .byte   $67
        sty     $35
        tya
        .byte   $80
        cli
        sty     zp_0A,x
        .byte   $02
        .byte   $67
        tya
        sta     ($03),y
        txa
        .byte   $2B
        brk
        stx     $0E
        jsr     L2200
        .byte   $87
        adc     ($00,x)
        ror     $02,x
        .byte   $22
        .byte   $D3
        .byte   $1B
        brk
        .byte   $6F
        .byte   $67
        .byte   $82
        .byte   $80
        .byte   $42
        php
        sta     L9408,x
        asl     a
        .byte   $02
        .byte   $67
        sty     $35
        tya
        .byte   $80
        cli
        sty     zp_0A,x
        .byte   $02
        .byte   $67
        tya
        sta     ($03),y
        txa
        .byte   $02
        ora     ($6E,x)
        .byte   $87
        .byte   $62
        .byte   $22
        ldx     #$A4
        .byte   $62
        .byte   $87
        adc     ($22,x)
        ldx     #$A4
        adc     ($87,x)
        rts

        .byte   $22,$A3,$A4,$60,$87,$60,$00,$B0
        .byte   $26
L7903:  .byte   $E5,$A0,$D4,$82,$26,$A4,$25,$19
        .byte   $63,$61,$77,$03,$96,$62,$FC,$04
        .byte   $0D,$00,$2F,$86,$80,$A2,$C5,$00
        .byte   $04,$2E,$2D,$60,$91,$04,$66,$03
        .byte   $00,$C9,$8A,$0F,$2F,$62,$C5,$00
        .byte   $04,$8A,$0B,$2F,$84,$0A,$C5,$00
        .byte   $04,$8A,$03,$D6,$80,$47,$96,$10
        .byte   $34,$05,$01,$00,$00,$A6,$01,$04
        .byte   $AD,$14,$AD,$02,$68,$A6,$01,$03
        .byte   $AD,$03,$20,$B2,$D4,$20,$AD,$15
        .byte   $AD,$03,$88,$01,$05,$91,$04,$88
        .byte   $01,$0B,$03,$00,$C9,$00,$D3,$06
        .byte   $AD,$04,$ED,$A6,$01,$04,$AD,$03
        .byte   $ED,$A6,$01,$03,$8A,$DA,$96,$01
L7973:  .byte   $4C,$06,$12,$00,$85,$60,$E5,$87
        .byte   $13,$A0,$D5,$09,$01,$87,$15,$00
        .byte   $D2,$07,$85,$6B,$68,$3A,$69,$8A
        .byte   $05,$85,$68,$68,$39,$69,$85,$61
        .byte   $85,$60,$E5,$A1,$D4,$1A,$20,$20
        .byte   $85,$66,$A2,$EE,$A4,$12,$6A,$22
        .byte   $87,$12,$B2,$D4,$0B,$00,$22,$91
        .byte   $02,$72,$0F,$22,$ED,$6A,$8A,$EF
        .byte   $90,$0D,$23,$00,$D2,$05,$00,$A4
        .byte   $14,$90,$0D,$23,$85,$66,$85,$65
        .byte   $8C,$B3,$9F,$87,$14,$00,$B2,$9F
        .byte   $A1,$D4,$19,$87,$14,$EE,$A4,$14
        .byte   $87,$15,$87,$14,$64,$91,$04,$84
        .byte   $0B,$03,$00,$C9,$00,$D3,$03,$23
        .byte   $ED,$6B,$8A,$D7,$00,$6B,$87,$14
        .byte   $6A,$22,$21,$B2,$23,$85,$66,$85
        .byte   $65,$8C,$B3,$9F,$A1,$D5,$8E,$00
        .byte   $87,$15,$22,$64,$91,$04,$84,$0B
        .byte   $03,$00,$C9,$00,$D3,$7A,$25,$06
        .byte   $23,$85,$66,$8D,$18,$8C,$20,$23
        .byte   $85,$66,$8F,$A2,$91,$02,$9A,$01
        .byte   $03,$22,$03,$75,$08,$84,$0B,$03
        .byte   $00,$C9,$8A,$34,$9A,$01,$03,$82
        .byte   $80,$4D,$08,$9D,$00,$75,$0B,$8A
        .byte   $2A,$9A,$01,$03,$82,$80,$4F,$08
        .byte   $9D,$00,$75,$0B,$8A,$1D,$9A,$01
        .byte   $03,$82,$80,$51,$08,$9D,$00,$75
        .byte   $0B,$8A,$10,$9A,$01,$03,$82,$80
        .byte   $53,$08,$9D,$00,$75,$0B,$8A,$03
        .byte   $D6,$80,$55,$9A,$01,$03,$66,$08
        .byte   $08,$75,$0C,$9A,$01,$03,$25,$06
        .byte   $75,$08,$23,$ED,$6B,$87,$15,$00
        .byte   $D2,$09,$22,$A5,$71,$87,$14,$A5
        .byte   $72,$8A,$07,$22,$A5,$6F,$87,$14
        .byte   $A5,$70,$22,$ED,$6A,$8B,$63,$FF
        .byte   $96,$15,$CD,$06,$03,$00,$85,$61
        .byte   $85,$60,$E5,$A1,$D4,$1A,$85,$68
        .byte   $85,$68,$85,$66,$A2,$EE,$6A,$68
        .byte   $20,$22,$B2,$D4,$0B,$00,$20,$91
        .byte   $02,$72,$0F,$20,$ED,$68,$8A,$F0
        .byte   $85,$62,$A5,$63,$01,$85,$73,$6A
        .byte   $68,$20,$22,$B2,$D4,$0A,$85,$63
        .byte   $7C,$A5,$63,$20,$ED,$68,$8A,$F1
        .byte   $85,$73,$69,$85,$63,$98,$B1,$21
        .byte   $85,$66,$85,$64,$8C,$B3,$9F,$A1
        .byte   $D4,$22,$21,$85,$66,$8D,$09,$8C
        .byte   $85,$68,$21,$85,$66,$8F,$A2,$91
        .byte   $02,$9A,$01,$03,$85,$63,$08,$08
        .byte   $75,$0C,$85,$63,$7C,$A5,$63,$21
        .byte   $ED,$69,$8A,$CF,$85,$63,$98,$D2
        .byte   $05,$00,$A5,$73,$8A,$03,$25,$10
        .byte   $21,$A5,$73,$96,$03,$00,$16,$07
        .byte   $07,$00,$63,$67,$AB,$04,$63,$86
        .byte   $80,$A2,$B9,$00,$00,$08,$F1,$34
        .byte   $85,$62,$68,$20,$98,$B0,$6A,$22
        .byte   $F1,$07,$63,$20,$B9,$00,$00,$08
        .byte   $6A,$22,$F1,$03,$20,$7C,$68,$22
        .byte   $D4,$E9,$20,$98,$D2,$16,$00,$A5
        .byte   $73,$60,$05,$77,$04,$20,$E7,$04
        .byte   $85,$62,$C4,$20,$A5,$62,$85,$62
        .byte   $63,$C5,$00,$04,$96,$09,$5C,$07
        .byte   $00,$00,$00,$A6,$01,$01,$01,$68
        .byte   $88,$01,$1A,$03,$00,$C9,$02,$B0
        .byte   $85,$5F,$A1,$AD,$1B,$00,$B1,$A1
        .byte   $D4,$28,$AD,$20,$A6,$01,$04,$00
        .byte   $AD,$1B,$AD,$06,$AD,$04,$82,$80
        .byte   $5B,$08,$9D,$91,$0A,$D4,$11,$AD
        .byte   $06,$A6,$01,$01,$AD,$06,$AD,$04
        .byte   $A2,$A6,$01,$06,$01,$68,$8A,$02
        .byte   $00,$68,$96,$00,$A8,$07,$01,$00
        .byte   $00,$69,$88,$01,$1A,$03,$00,$C9
        .byte   $06,$01,$DA,$D4,$05,$AD,$1E,$68
        .byte   $8A,$02,$00,$68,$AD,$15,$20,$A2
        .byte   $80,$FF,$A2,$81,$00,$01,$8D,$A6
        .byte   $01,$04,$00,$AD,$14,$AD,$06,$AD
        .byte   $04,$82,$80,$64,$08,$9D,$91,$0A
        .byte   $D4,$14,$AD,$06,$A6,$01,$03,$AD
        .byte   $06,$AD,$04,$A2,$A6,$01,$06,$AD
        .byte   $15,$A6,$01,$02,$01,$69,$96,$01
        .byte   $2D,$08,$03,$01,$00,$A4,$81,$04
        .byte   $88,$01,$1A,$01,$08,$C9,$D4,$6F
        .byte   $01,$A4,$81,$02,$00,$86,$36,$60
        .byte   $00,$01,$01,$E1,$01,$76,$25,$1A
        .byte   $02,$01,$D2,$4F,$00,$86,$0E,$60
        .byte   $00,$01,$AD,$06,$00,$76,$02,$01
        .byte   $D2,$38,$AD,$06,$ED,$A6,$01,$06
        .byte   $01,$A4,$81,$04,$00,$A4,$81,$02
        .byte   $00,$1F,$A4,$81,$03,$A4,$81,$01
        .byte   $87,$81,$01,$87,$81,$03,$B2,$D4
        .byte   $17,$60
        .byte   $87
        sta     ($01,x)
        .byte   $D7
        php
        .byte   $7C
        brk
        .byte   $D2
        .byte   $04
        ora     (zp_a4,x)
        sta     ($02,x)
        .byte   $87
        sta     ($01,x)
        sbc     L81A4
        ora     ($8A,x)
        cpx     #$8A
        .byte   $07
        .byte   $82
        .byte   $80
        .byte   $6B
        php
        sta     $0391,x
        txa
        .byte   $07
        .byte   $82
        .byte   $80
        adc     L0008,x
        sta     $0391,x
        .byte   $87
        sta     ($02,x)
        .byte   $D4
        .byte   $93
        txa
        .byte   $04
        ora     (zp_a4,x)
        sta     (L0004,x)
        stx     $81,y
        .byte   $03
        ror     a:L0008
        brk
        dey
        ora     (L0008,x)
        lda     $A701
        pla
        lda     $ED01
        ldx     $01
        ora     ($AD,x)
        ora     ($81,x)
        brk
        .byte   $02
        .byte   $D2
        rol     $00
        ldx     $01
        ora     ($AD,x)
        .byte   $03
        sbc     $01A6
        .byte   $03
        brk
        stx     $0E
        dey
        ora     (L0008,x)
        brk
        ora     ($AD,x)
        .byte   $03
        ora     ($76,x)
        .byte   $02
        ora     ($D3,x)
        .byte   $0C
        .byte   $82
        .byte   $80
        .byte   $7F
        php
        sta     $0391,x
        .byte   $02
        .byte   $14
        brk
        bvs     L7CC2
        stx     $00,y
        cpx     $0D08
        ora     ($88,x)
        ora     ($0D,x)
        .byte   $03
        brk
        cmp     #$06
        ora     ($DA,x)
        .byte   $D4
L7CC2           := * + 1
        adc     $11AD
        .byte   $04
        .byte   $B2
        sbc     ($67),y
        lda     $AD03
        .byte   $02
        sta     ($00,x)
        ora     ($8D,x)
        ldx     #$6A
        lda     $0202
        sty     a:$81
        .byte   $02
        .byte   $8F
        pla
        brk
        stx     $0E
        .byte   $67
        brk
        ora     ($22,x)
        ora     ($76,x)
        .byte   $02
        ora     ($D2,x)
        rti

        ora     ($AD,x)
        ora     ($05),y
        sta     $A4EE
        sta     ($0C,x)
        .byte   $6B
        .byte   $23
        .byte   $87
        sta     ($0C,x)
        .byte   $B2
        .byte   $D4
        and     $0700
        ldy     $81
        ora     $2169
        .byte   $87
        sta     ($0D,x)
        .byte   $B2
        .byte   $D4
        ora     L8184
        php
        and     L0007
        and     ($00,x)
        bcc     L7D24
        iny
        and     ($ED,x)
        adc     #$8A
        cpx     L9000
        ora     $69,x
        brk
        bcc     L7D31
        adc     #$84
        sta     (L0008,x)
        tya
        sta     ($0F),y
        .byte   $23
L7D24:  sbc     L8A6B
        cpy     $078A
        .byte   $82
        .byte   $80
        txa
        php
        sta     $0391,x
L7D31:  stx     $81,y
        ora     $D900
        ora     #$24
        brk
        brk
        ldy     $27
        brk
        .byte   $87
        rol     $84
        .byte   $14
        sta     (L0004),y
        .byte   $32
        adc     $2587
        ora     ($E1,x)
        .byte   $D2
        .byte   $33
L7D4B:  ora     ($87,x)
        rol     $66
        sta     (L0004),y
        sty     $0D
        .byte   $03
        brk
        cmp     #$00
        .byte   $D3
        and     ($01,x)
        sbc     (zp_a4,x)
        and     $00
        jmp     (L2401)

L7D61:  ror     $91
        .byte   $04
        sty     $0D
        .byte   $03
        brk
        cmp     #$00
        .byte   $D2
        .byte   $03
        bit     zp_a4
        and     $24
        sbc     L876C
        and     $01
        sbc     ($D3,x)
        .byte   $E7
        txa
        .byte   $04
        .byte   $87
        rol     zp_a4
        and     $01
        .byte   $87
        and     $66
        sta     (L0004),y
        sty     $0D
        .byte   $03
        brk
        cmp     #$00
        bcs     L7D61
        .byte   $89
        brk
        sty     $1A
        .byte   $03
        brk
        cmp     #$00
        .byte   $D3
        sei
        brk
        bcc     L7DAA
        .byte   $D4
        adc     ($00),y
        bcc     L7DB0
        .byte   $D4
        jmp     (L9000)

        .byte   $13
        .byte   $D4
        .byte   $67
        and     zp_a5
        .byte   $03
        .byte   $22
L7DAA           := * + 1
        ror     L6F21
        jsr     L0EA4
L7DB0           := * + 1
        sty     $09
        sty     $16
        cmp     $00
        .byte   $04
        sty     $0D
        sty     $1A
        cmp     $00
        ora     ($84,x)
        .byte   $0F
        sty     $1C
        cmp     $00
        ora     ($84,x)
        bpl     L7D4B
        ora     a:$C5,x
        .byte   $04
        bcc     L7DE1
        sty     $21
        ora     ($87,x)
        and     $91
        .byte   $0B
        sty     $21
        tya
        sta     ($0F),y
        sty     $1A
        .byte   $03
        brk
        cmp     #$06
L7DDF:  ora     ($DA,x)
L7DE1:  .byte   $D4
        ora     $84
        asl     $98,x
        sta     ($0F),y
        .byte   $87
        and     $66
        sta     ($05),y
        and     ($E7),y
        .byte   $80
        cmp     $A700,y
        brk
        .byte   $D3
        .byte   $0B
        bmi     L7DDF
        .byte   $80
        cmp     $E731,y
        .byte   $80
        cmp     $EB,y
        eor     $A401
        .byte   $27
        .byte   $87
        rol     zp_a5
        ora     $2587
        ora     ($25),y
        lda     $0C
L7E0E:  txa
        .byte   $07
        .byte   $82
        .byte   $80
        sty     L0008,x
        sta     $0391,x
        txa
        .byte   $07
        .byte   $82
        .byte   $80
        .byte   $9B
        php
        sta     $0391,x
        stx     $26,y
        brk
        .byte   $67
        asl     a
        and     a:$00
        ldy     $2E
        brk
        sta     $6C
        sta     ($02),y
        txs
        ora     ($03,x)
        .byte   $82
        .byte   $80
        .byte   $AB
        php
        sta     L7500,x
        .byte   $0B
        .byte   $72
        .byte   $0F
        txs
        ora     ($02,x)
        stx     $75
        .byte   $80
        bvc     L7EB9
        asl     a
        txs
        ora     ($02,x)
        adc     $0D,x
        stx     $75
        brk
        .byte   $A7
        brk
        .byte   $D2
        ora     $02
        asl     $00,x
        bvs     L7E67
        brk
        lda     $5E
        stx     $36
        brk
        sty     zp_0B,x
        .byte   $03
        stx     $36
        stx     $75
        tya
        ora     ($00,x)
L7E67           := * + 1
        sty     zp_0B,x
        .byte   $02
        brk
        bvs     L7E8A
        brk
        .byte   $D3
        .byte   $1F
        stx     $36
        brk
        ror     a
        .byte   $62
        stx     $75
        tya
        .byte   $80
        bvc     L7E0E
        asl     a
        .byte   $02
        .byte   $62
        .byte   $82
        .byte   $80
        .byte   $B2
        php
        sta     $5580,x
        sty     zp_0A,x
        .byte   $02
        .byte   $62
        tya
L7E8A           := * + 1
        ora     ($00,x)
        sty     zp_0B,x
        .byte   $02
        brk
        bvs     L7EAF
        adc     #$21
        brk
        .byte   $D3
        .byte   $07
        .byte   $82
        .byte   $80
        lda     L0008,x
        sta     $0391,x
        and     ($00,x)
        .byte   $D2
        .byte   $89
        brk
        sta     ($06),y
        ora     ($E1,x)
        lda     $0D
        ora     (zp_a4,x)
        rol     $A501
L7EAF           := * + 2
        lsr     $2D96,x
        brk
        sta     (zp_0A),y
        ora     ($00,x)
        txs
        ora     (L0004,x)
        rts

L7EB9:  .byte   $75,$09,$20,$83,$02,$80,$BC,$08
        .byte   $08,$DA,$D4,$08,$20,$80,$61,$A3
        .byte   $80,$41,$A2,$68,$20,$61,$D0,$10
        .byte   $10,$DA,$D4,$E0,$20,$A4,$12,$96
        .byte   $11,$00,$36,$0B,$09,$00,$00,$A4
        .byte   $0C,$9A,$01,$03,$82,$80,$C4,$08
        .byte   $9D,$00,$75,$0B,$29,$D4,$13,$63
        .byte   $01,$85,$80,$A6,$C8,$9A,$01,$03
        .byte   $85,$80,$A6,$00,$76,$03,$02,$69
        .byte   $8A,$02,$01,$69,$0A,$21,$A3,$68
        .byte   $25,$1B,$9A,$01,$04,$62,$75,$09
        .byte   $63,$21,$22,$C8,$63
L7F16:  .byte   $21,$A7,$0D,$D2,$05,$63,$21,$80
        .byte   $20,$C8,$63,$21,$A7,$A5,$80,$A6
        .byte   $00,$63,$61,$60
        .byte   $72
        asl     $F1,x
        ora     L8085,x
        ldx     $83
        .byte   $02
        .byte   $80
        cmp     #$04
        .byte   $04
        .byte   $DA
        sbc     (L0008),y
        and     ($EE,x)
        adc     #$20
        sbc     L8A68
        ora     #$9A
        ora     ($03,x)
        sta     $80
        ldx     $00
        ror     $03,x
        sta     $80
        ldx     $80
        jsr     L20B0
        ora     ($B3,x)
        .byte   $9F
        ldy     #$D4
        .byte   $B3
        rol     a
        brk
        cpy     $01
        and     ($02,x)
        .byte   $A3
        ldy     $09
        pla
        jsr     LB228
        .byte   $D4
        .byte   $12
        rol     a
        asl     a
        rol     a
        sei
        sty     $2063
        .byte   $A7
        ldx     #$80
        bmi     L7F16
        cpy     L0020
        sbc     L8A68
        sbc     #$21
        .byte   $02
        .byte   $B2
        .byte   $9F
        ldy     $0C
        stx     zp_0B,y
        sta     $020B,y
        brk
        txs
        ora     ($01,x)
        inc     $25
        adc     #$9A
        ora     ($01,x)
        inc     $26
        pla
        txs
        ora     ($01,x)
        .byte   $E7
        ora     $0301,x
        cmp     #$A5
        adc     ($9A,x)
        ora     ($01,x)
        .byte   $E7
        ora     $0401,x
        cmp     #$A5
        rts

        .byte   $21,$06,$A3,$02,$8D,$A5,$66,$20
        .byte   $EE,$18,$8D,$A5,$65,$20,$EE,$09
        .byte   $8D,$A5,$64,$00,$A5,$6E,$85,$6E
        .byte   $ED,$A5,$6D,$85,$6D,$ED,$A5,$6C
        .byte   $85,$6C,$ED,$A5,$6B,$85,$6B,$85
        .byte   $66,$A2,$A5,$6A,$85,$6A,$ED,$A5
        .byte   $69,$85,$69,$ED,$A5,$68,$85,$68
        .byte   $85,$66,$A2,$A5,$67,$96,$02,$00
        .byte   $3F,$0C,$00,$00,$90,$1A,$01,$E1
        .byte   $A5,$72,$01,$E1,$A5,$71,$01,$E1
        .byte   $A5,$70,$01,$E1,$A5,$6F,$01,$E1
        .byte   $A5,$0C,$01,$E1,$A5,$0D,$00,$A5
        .byte   $73,$72,$0A,$00,$25,$08,$85,$6E
        .byte   $91,$02,$9A,$01,$03,$82,$80,$CD
        .byte   $08,$9D,$00,$75,$0B,$9A,$01,$03
        .byte   $82,$80,$D2,$08,$9D,$00,$75,$0B
        .byte   $00,$85,$6A,$91,$02,$9A,$01,$03
        .byte   $82,$80,$D7,$08,$9D,$00,$75,$0B
        .byte   $72,$0F,$9A,$01,$02,$86,$75,$80
        .byte   $50,$75,$0A,$9A,$01,$02,$75,$0D
        .byte   $86,$75,$00,$A7,$00,$D2,$05,$02
        .byte   $01,$00,$70,$11,$86,$0E,$86,$75
        .byte   $98,$00,$00,$94,$0B,$02,$00,$70
        .byte   $1E,$A5,$07,$36,$00,$D3,$07,$82
        .byte   $80,$DE,$08,$9D,$91,$03,$36,$00
        .byte   $D2,$B6,$86,$80,$A2,$82,$80,$E5
        .byte   $C5,$01,$04,$01,$A5,$03,$01,$A5
        .byte   $5F,$91,$09,$00,$91
L8082:  .byte   $16,$D4,$05
L8085:  .byte   $00,$00,$00,$91,$0C,$96,$00,$00
        .byte   $AC,$0C,$27,$00,$00,$A4,$29,$00
        .byte   $87,$28,$84,$10,$91,$04,$84,$16
        .byte   $03,$00,$C9,$00,$D3,$54,$01,$A4
        .byte   $29,$84,$1F,$00,$87,$28,$91,$0B
        .byte   $84,$1F,$86,$80,$A2,$B9,$00,$00
        .byte   $08,$F1,$3F,$00,$39,$A4,$27,$69
        .byte   $21,$87,$27,$B2,$D4,$34,$01,$21
        .byte   $62,$91,$04,$84,$09,$03,$00,$C9
        .byte   $84,$16,$03,$00,$C9,$D2,$1E,$64
        .byte   $84,$12,$B9,$00,$00,$08,$D4,$15
        .byte   $84,$23,$01,$21,$91,$0B,$84,$23
        .byte   $84
L80E6:  .byte   $1F,$B9,$00,$00,$08,$D4,$05,$00
        .byte   $A4,$29,$8A,$05,$21,$ED,$69,$8A
        .byte   $C6,$96,$28,$F7,$0C,$0A,$00,$66
        .byte   $84,$0C,$AB,$04,$00,$A4,$0E,$2A
        .byte   $00,$C4,$00,$25,$12,$3A,$6D,$A5
        .byte   $06,$35,$25,$B2,$D4,$30,$61,$00
        .byte   $35,$91,$0B,$61,$66,$B9,$00,$00
        .byte   $08,$D4,$1D,$2A,$01,$C4,$66,$98
L8126:  .byte   $91,$0F,$00,$35
        .byte   $EF
        .byte   $1C
        .byte   $D4
        bpl     L812F
L812F:  and     $01,x
        sbc     ($91,x)
        bpl     L8126
        ora     $02
L8137:  .byte   $1B
        brk
        bvs     L814C
        ora     (zp_a4,x)
        asl     $ED35
        lda     $06
        txa
        .byte   $CB
        stx     $0D,y
        brk
        tay
        asl     a:zp_13
L814C           := * + 1
        sta     $80
        ldx     $8B
        lda     ($01,x)
        brk
        lda     $06
        brk
        ldy     $10
        brk
        and     $90,x
        .byte   $1C
L815B:  .byte   $D4
        sei
        .byte   $2F
        .byte   $D4
        asl     $80
        eor     $12A4,y
        txa
        .byte   $4B
        and     $85,x
        .byte   $72
        .byte   $B3
        .byte   $9F
        and     $85,x
        adc     ($B2),y
        .byte   $9F
        ldy     #$D4
        ora     $00
        and     $00,x
        sta     ($0C),y
        brk
        sta     $6D
        sta     ($02),y
        txs
        ora     ($03,x)
        .byte   $82
        .byte   $80
        sbc     #$08
L8184:
L8185           := * + 1
        sta     L7500,x
L8187:  .byte   $0B
        txs
        ora     ($03,x)
        and     $00,x
        adc     L0008,x
        txs
        ora     ($03,x)
        .byte   $82
        .byte   $80
        .byte   $F2
        php
        sta     L7500,x
        .byte   $0B
        .byte   $72
        .byte   $0F
        brk
        .byte   $83
        .byte   $02
        .byte   $80
        .byte   $F4
        asl     $06
        .byte   $C7
L81A4:  bpl     L8137
        .byte   $17
        ldy     $12
        txs
        ora     ($03,x)
        .byte   $87
        .byte   $12
        brk
        ror     $03,x
        .byte   $87
        .byte   $12
        txa
        ora     $3500,x
        ora     ($E1,x)
        sta     ($10),y
        sbc     ($05),y
        .byte   $02
        .byte   $1B
        brk
        bvs     L81D3
        txa
        ora     (zp_3A),y
        lda     $06
        txa
        .byte   $0C
        and     $EE,x
        lda     $06
        ora     (zp_a4,x)
        bpl     L815B
        .byte   $03
L81D3           := * + 1
        dec     $80,x
        .byte   $FA
        and     $ED,x
        lda     $06
L81D9:  and     zp_3A,x
        .byte   $B2
        .byte   $9F
        cmp     $77,x
        .byte   $FF
        .byte   $8B
        .byte   $12
        ora     ($00,x)
        .byte   $3A
L81E6           := * + 1
        ldy     zp_13
        lda     $06
        and     $87,x
        .byte   $13
        .byte   $B2
        .byte   $D4
        ora     $3500,y
        bcc     L820F
        .byte   $D4
        ora     $3500
        ora     ($E1,x)
L81FA           := * + 1
        sta     ($10),y
        sbc     ($05),y
        .byte   $02
        .byte   $1B
        brk
        bvs     L8213
        and     $ED,x
        lda     $06
        txa
        sbc     ($8B,x)
        and     $1C
        nop
        brk
        brk
L820F           := * + 1
        sta     $6D
        sta     ($02),y
        txs
L8213:  ora     ($03,x)
        .byte   $82
        sta     ($36,x)
        php
        sta     L7500,x
        .byte   $0B
        txs
        ora     ($02,x)
        stx     $75
        .byte   $80
L8224           := * + 1
        bvc     L829A
        asl     a
        txs
        ora     ($02,x)
        adc     $0D,x
        stx     $75
        brk
        .byte   $A7
        brk
        .byte   $B2
        .byte   $9F
        cmp     $9C,x
        brk
        stx     $80
        .byte   $9E
        stx     $80
        ldx     #$C5
        brk
        .byte   $04
        stx     $75
        brk
        .byte   $A7
        php
        .byte   $B2
        sbc     ($1E),y
        ora     (L0008,x)
        ldy     zp_13
        lda     L0008
        .byte   $37
        .byte   $87
        .byte   $13
        .byte   $B2
        .byte   $D4
        bpl     L81D9
        .byte   $80
        .byte   $9E
        .byte   $37
        inc     L7586
        .byte   $37
        .byte   $A7
        iny
        .byte   $37
        sbc     L08A5
        txa
        nop
        txa
        .byte   $1F
        ora     ($86,x)
        adc     $00,x
        .byte   $A7
        ldy     zp_13
        lda     L0008
        .byte   $37
        .byte   $87
        .byte   $13
        .byte   $B2
        .byte   $D4
        bpl     L81FA
        .byte   $80
        .byte   $9E
        .byte   $37
        inc     L7586
        .byte   $37
        .byte   $A7
        iny
        .byte   $37
        sbc     L08A5
        txa
        nop
        brk
        .byte   $07
L8286           := * + 1
        ldy     zp_13
        lda     L0008
        .byte   $37
        .byte   $87
        .byte   $13
        .byte   $B2
        .byte   $D4
        bit     $86
        .byte   $80
        .byte   $9E
        .byte   $37
        .byte   $A7
        .byte   $83
        .byte   $02
        sta     ($45,x)
        php
        php
L829A:  .byte   $DA
        .byte   $D4
        bpl     L8224
        .byte   $80
        .byte   $9E
        .byte   $37
        stx     $80
        .byte   $9E
        .byte   $37
        .byte   $A7
        .byte   $80
        adc     (zp_a3,x)
        .byte   $80
        eor     (zp_a2,x)
        iny
        .byte   $37
        sbc     L08A5
        txa
        dec     $00,x
        stx     $80
        .byte   $9E
        tya
        sty     $0F
        bcc     L82D9
        sbc     (zp_13),y
        rol     L09D4
        .byte   $82
        sta     ($4D,x)
        php
        sta     $0391,x
        txa
        .byte   $07
        .byte   $82
        sta     ($5E,x)
        php
        sta     $0391,x
        txa
        bit     $01
        ldy     $11
        sta     $62
        pla
L82D9:  jsr     LD398
        ora     ($00),y
        jsr     L8498
        .byte   $0F
        bcc     L8301
        .byte   $D4
        .byte   $03
        brk
        ldy     $11
        jsr     L687C
        txa
        .byte   $EB
        .byte   $87
        ora     ($D4),y
        sbc     ($8A,x)
        .byte   $03
        dec     $81,x
        .byte   $6B
        stx     zp_13,y
        .byte   $BF
        bpl     L82FC
L82FC:  brk
        stx     $0E
        stx     $81
L8301:  .byte   $3A
        ora     ($E1,x)
        sty     zp_0B,x
        .byte   $04
        stx     $36
        and     $09
        stx     $81
        .byte   $62
        ora     ($E1,x)
        sty     zp_0B,x
        .byte   $04
        sta     ($19),y
        tya
        lda     $62
        brk
        brk
        lda     $80
        .byte   $A7
        stx     $80
        .byte   $A7,$82
L8321:  .byte   $81,$7E,$08,$9D,$80,$32,$94,$0A
        .byte   $02,$86,$80,$A7,$82,$81,$98,$08
        .byte   $9D,$80,$64,$94,$0A,$02,$86,$80
        .byte   $A7,$82,$81,$B2,$08,$9D,$80,$72
        .byte   $94,$0A,$02,$86,$80,$A7,$82,$81
        .byte   $BA,$08,$9D,$80,$7B,$94,$0A,$02
        .byte   $86,$80,$A7,$98,$01,$E1,$01,$E1
        .byte   $00,$85,$6E,$83,$02,$81,$BF,$06
        .byte   $06,$C7,$10,$00,$80,$2C,$72,$15
        .byte   $A5,$80,$A6,$85,$80,$A6,$83,$02
        .byte   $81,$C5,$04,$04,$DA,$F1,$09,$9A
        .byte   $01,$03,$85,$80,$A6,$00,$76,$03
        .byte   $00,$85,$6D,$91,$02,$72,$0F,$0A
        .byte   $85,$67,$91,$02,$72,$0F,$85,$80
        .byte   $A6,$83,$02,$81,$C9,$06,$06,$DA
        .byte   $D5,$A2,$00,$85,$5E,$D5,$94,$00
        .byte   $01,$E1,$A5,$0C,$85,$80,$A6,$83
        .byte   $02,$81,$CF,$04,$04,$DA,$D4,$42
        .byte   $00,$85,$6D,$91,$02,$9A,$01,$03
        .byte   $82,$81,$D3,$08,$9D,$00,$75,$0B
        .byte   $00,$86,$06,$01,$91,$18,$D4,$28
        .byte   $35,$3A,$B2,$D4,$1C,$9A,$01,$03
        .byte   $82,$81,$D6,$08,$9D,$00,$75,$0B
        .byte   $00,$86,$05,$00,$91,$18,$D4,$07
        .byte   $00,$35,$34,$91,$10,$D4,$00,$8A
        .byte   $07,$82,$81,$DB,$08,$9D,$91,$03
        .byte   $8A,$02,$91,$1B,$3B,$01,$E1,$D3
        .byte   $39,$3C,$85,$72,$B3,$9F,$3C
L8400:  .byte   $85,$71,$B2,$9F,$A0,$D4,$05,$00
        .byte   $3C,$25,$13,$00,$91,$0C,$01,$3B
        .byte   $00,$91,$0C,$00,$85,$69,$91,$02
        .byte   $9A,$01,$03,$82,$81,$E9,$08,$9D
        .byte   $00,$75,$0B,$9A,$01,$03,$32,$00
        .byte   $75,$08,$9A,$01,$03,$82,$81,$F1
        .byte   $08,$9D,$00,$75,$0B,$8A,$07,$82
        .byte   $81,$F8,$08,$9D,$91,$03,$8A,$63
        .byte   $85,$80,$A6,$8A,$5B,$85,$5F,$E5
        .byte   $A5,$5F,$00,$85,$6D,$91,$02,$9A
        .byte   $01,$03,$82,$82,$03,$08,$9D,$00
        .byte   $75,$0B,$85,$5F,$F1,$0B,$9A,$01
        .byte   $03,$82,$82,$10,$08,$9D,$00,$75
        .byte   $0B,$9A,$01,$03,$82,$82,$13,$08
        .byte   $9D,$00,$75,$0B,$8A,$2D,$91,$0E
        .byte   $8A,$29,$00,$91,$16,$D4,$05,$00
        .byte   $00,$00,$91,$0C,$8A,$1D,$00,$85
        .byte   $71,$ED,$01,$91,$0C,$8A,$14,$01
        .byte   $85,$6F,$ED,$01,$91,$0C,$8A,$0B
L8498:  .byte   $01,$85,$70,$01,$91,$0C,$8A,$03
        .byte   $D6,$82,$18,$85,$80,$A6,$83,$02
        .byte   $82,$4F,$06,$06,$DA,$D5,$6A,$FE
        .byte   $85,$80,$A6,$80,$51,$D2,$5B,$00
        .byte   $85,$6D,$91,$02,$9A,$01,$03,$82
        .byte   $82,$55,$08,$9D,$00,$75,$0B,$72
        .byte   $0F,$9A,$01,$02,$86,$75,$80,$50
        .byte   $75,$0A,$9A,$01,$02,$75,$0D,$86
        .byte   $75,$00,$A7,$00,$D3,$09,$30,$E7
        .byte   $80,$D9,$86,$75,$EB,$00,$4D,$01
        .byte   $91,$06,$00,$85,$69,$91,$02,$9A
        .byte   $01,$03,$82,$82,$5A,$08,$9D,$00
        .byte   $75,$0B,$9A,$01,$03,$32,$00,$75
        .byte   $08,$9A,$01,$03,$82,$82,$62,$08
        .byte   $9D,$25,$00,$00,$75,$0B,$86,$0E
        .byte   $01,$94,$0B,$03,$86,$0E,$00,$94
        .byte   $0B,$03,$86,$36,$00,$94,$0B,$03
        .byte   $96,$00,$00,$01,$00,$00,$00,$07
        .byte   $45,$52,$52,$4F,$52,$3A,$20,$00
        .byte   $00,$18,$6E,$6F,$20,$6D,$65,$6D
        .byte   $20,$72,$6F,$6F,$6D,$20,$66,$6F
        .byte   $72,$20,$73,$65,$67,$20,$64,$69
        .byte   $63,$74,$74,$1A,$72,$65,$61,$64
        .byte   $69,$6E,$67,$20,$73,$65,$67,$6D
        .byte   $65,$6E,$74,$20,$64,$69,$63,$74
        .byte   $69,$6F,$6E,$61,$72,$79,$79,$0C
        .byte   $62,$61,$64,$20,$73,$65,$67,$20
        .byte   $64,$69,$63,$74,$74,$1A,$77,$72
        .byte   $69,$74,$69,$6E,$67,$20,$73,$65
        .byte   $67,$6D,$65,$6E,$74,$20,$64,$69
        .byte   $63,$74,$69,$6F,$6E,$61,$72,$79
        .byte   $79,$0B,$4E,$6F,$20,$6D,$65,$6D
        .byte   $20,$72,$6F,$6F,$6D,$08,$72,$65
        .byte   $61,$64,$69,$6E,$67,$20,$20,$08
        .byte   $77,$72,$69,$74,$69,$6E,$67,$20
        .byte   $20,$01,$00,$04,$00,$EE,$FF,$EE
        .byte   $FF,$F5,$FF,$F5,$FF,$03,$20,$70
        .byte   $20,$03,$20,$75,$20,$03,$20,$73
        .byte   $20,$03,$20,$61,$20,$01,$00,$04
        .byte   $00,$C9,$FF,$D6,$FF,$E3,$FF,$F0
        .byte   $FF,$11,$69,$6E,$74,$65,$72,$66
        .byte   $61,$63,$65,$20,$73,$65,$63,$74
        .byte   $69,$6F,$6E,$0C,$63,$6F,$64,$65
        .byte   $20,$73,$65,$67,$6D,$65,$6E,$74
        .byte   $74,$13,$77,$72,$69,$74,$69,$6E
L8600:  .byte   $67,$20,$6C,$69,$6E,$6B,$65,$72
        .byte   $20,$25,$0A,$69,$6E,$66,$6F,$13
        .byte   $72,$65,$61,$64,$69,$6E,$67,$20
        .byte   $6C,$69,$6E,$6B,$65,$72,$20,$69
        .byte   $6E,$66,$6F,$14,$72,$65,$61,$64
        .byte   $69,$6E,$67,$20,$73,$65,$67,$20
        .byte   $72,$65,$66,$20,$6C,$69,$73,$74
        .byte   $74,$13,$72,$65,$61,$64,$69,$6E
        .byte   $67,$20,$73,$65,$67,$72,$65,$66
        .byte   $20,$6C,$69,$73,$74,$0D,$65,$6D
        .byte   $70,$74,$79,$20,$73,$65,$67,$6D
        .byte   $65,$6E,$74,$1F,$64,$65,$73,$74
        .byte   $69,$6E,$61,$74,$69,$6F,$6E,$20
        .byte   $73,$6C,$6F,$74,$20,$61,$6C,$72
        .byte   $65,$61,$64,$79,$20,$69,$6E,$20
        .byte   $75,$73,$65,$0C,$49,$6E,$70,$75
        .byte   $74,$20,$66,$69,$6C,$65,$3F,$20
        .byte   $20,$05,$2E,$63,$6F,$64,$65,$0C
        .byte   $6E,$6F,$20,$73,$75,$63,$68,$20
        .byte   $66,$69,$6C,$65,$65,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$FE,$FF,$FF,$07,$08,$73,$6C
        .byte   $6F,$74,$20,$23,$3F,$20,$20,$00
        .byte   $00,$00,$00,$01,$00,$FF,$03,$09
        jmp     L6269

        .byte   $72
        adc     ($72,x)
        adc     $203A,y
        ora     #$5B
        eor     #$56
        rol     $2030
        .byte   $7A
        sec
        eor     $4F0D,x
        adc     $74,x
        bvs     L874E
        .byte   $74
        jsr     L6966
        jmp     (L3F65)

        jsr     L6E0C
        .byte   $6F
        jsr     L7573
        .byte   $63
        pla
        jsr     L6966
        jmp     (L6565)

        jsr     L2020
        jsr     L2020
        jsr     L1020
        .byte   $43
        .byte   $6F
        bvs     L8775
        jsr     L7266
        .byte   $6F
        adc     L7320
        jmp     (L746F)

        jsr     L2323
        and     zp_14
        .byte   $02
        .byte   $3F
        jsr     L0020
        brk
        brk
        brk
        ora     ($00,x)
        brk
        brk
        jsr     L0040
        .byte   $02
        jsr     L5900
        brk
        .byte   $EF
        .byte   $FF
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
L874E:  brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        .byte   $F4
        .byte   $FF
        brk
L876C:  brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
L8775:  brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        cpx     #$FF
        .byte   $1C
        .byte   $43
        .byte   $6F
        bvs     L8811
        jsr     L6877
        adc     ($74,x)
        jsr     L6F63
        adc     L6970
        jmp     (L7461)

        adc     #$6F
        ror     L7520
        ror     L7469
        .byte   $3F
        jsr     L0020
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        inc     $FFFF,x
        .byte   $07
        jsr     L6F63
        adc     $2070
        adc     $6E,x
        adc     #$74
        jsr     L6C61
        .byte   $72
        adc     $61
        .byte   $64
        adc     L6920,y
        ror     L6F20
        adc     $74,x
        bvs     L8851
        .byte   $74
        jsr     L6966
        jmp     (L6565)

        clc
        ror     $206F
        .byte   $73
        adc     $63,x
        pla
        jsr     L6F63
        adc     L6970
        jmp     (L7461)

        adc     #$6F
        ror     L7520
        ror     L7469
        .byte   $74
        .byte   $43
        brk
        .byte   $53
        brk
        asl     $FF,x
        brk
        brk
        inc     $DCFE
        .byte   $FF
        and     $01
        brk
        brk
        brk
        brk
        brk
        brk
L8811:  brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        .byte   $5C
        inc     $4C32,x
        adc     #$62
        .byte   $72
        adc     ($72,x)
        adc     $203A,y
        lsr     L6528
        .byte   $77
        bit     $3020
        and     $2839
        .byte   $73
        jmp     (L746F)

        and     L6F74
        and     L6C73
        .byte   $6F
        .byte   $74
        bit     $4520
        plp
        ror     $65,x
        .byte   $72
        adc     L202C,y
        .byte   $53
        plp
L8851:  adc     $6C
        adc     $63
        .byte   $74
        bit     L2020
        .byte   $32
        .byte   $43
        plp
        .byte   $6F
        adc     $2D70
        adc     $6E,x
        adc     #$74
        bit     $4620
        plp
        adc     #$6C
        jmp     (L202C)

        eor     #$28
        ror     L7570
        .byte   $74
        bit     $4F20
        plp
        adc     $74,x
        bvs     L88F0
        .byte   $74
        bit     L5420
        plp
        adc     $78
        .byte   $74
        bit     $5220
        plp
        adc     $66
        .byte   $73
        bit     L2020
        asl     $2841
        .byte   $62
        .byte   $6F
        .byte   $72
        .byte   $74
        bit     $5120
        plp
        adc     $69,x
        .byte   $74
        jsr     L0920
        .byte   $5B
        eor     #$56
        rol     $2030
        .byte   $7A
        sec
        eor     a:$00,x
        brk
        brk
        ora     ($00,x)
        .byte   $FF
        .byte   $03
        ror     a
        .byte   $C2
        asl     a:$00,x
        brk
        brk
        brk
        brk
        brk
        .byte   $FF
        .byte   $03
        brk
        brk
        brk
        brk
        brk
        brk
        .byte   $FF
        .byte   $03
        pla
        brk
        php
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        .byte   $FF
        .byte   $03
        ora     $46
        .byte   $72
        .byte   $6F
        adc     $0820
        jsr     L2020
        jsr     L5420
        .byte   $6F
        jsr     L1B20
        ror     $206F
        .byte   $73
        adc     $63,x
        pla
        jsr     L6C73
        .byte   $6F
        .byte   $74
        jsr     L6E69
L88F0           := * + 1
        jsr     L6F73
        adc     $72,x
        .byte   $63
        adc     L0020
        ror     $69
        jmp     (L0F65)

        .byte   $4F
        adc     $74,x
        bvs     L8976
        .byte   $74
        jsr     L6966
        jmp     (L2065)

        adc     #$25
        .byte   $0B
        .byte   $73
        jsr     L200C
        .byte   $62
        jmp     (L636F)

        .byte   $6B
        .byte   $73
        jsr     L6F6C
        ror     L6767
        .byte   $14
        .byte   $73
        .byte   $6F
        adc     $72,x
        .byte   $63
        adc     L0020
        ror     $69
        jmp     (L2065)

        ror     L746F
        jsr     L706F
        adc     $6E
        ror     $4918
        ror     L6574
        .byte   $72
        ror     $61
        .byte   $63
        adc     L0020
        .byte   $73
        adc     $63
        .byte   $74
        adc     #$6F
        ror     $2073
        .byte   $77
        adc     #$6C
        jmp     (L2020)

        .byte   $04
        ror     L746F
        jsr     L0920
        .byte   $62
        adc     L0020
        .byte   $63
        .byte   $6F
        bvs     L89C2
        adc     $64
        jsr     L5400
        brk
        sbc     $FF,x
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
L8976:  brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        .byte   $E3
        .byte   $FF
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        .byte   $D7
        .byte   $FF
        cpx     a:$FF
        brk
        brk
L89C2:  brk
        .byte   $D3
        .byte   $FF
        brk
        brk
        ldx     #$FF
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        .byte   $02
        brk
        .byte   $02
        brk
        php
        lsr     L746F
        adc     #$63
        adc     $3F
        jsr     L0F20
        .byte   $4F
        adc     $74,x
        bvs     L8A5A
        .byte   $74
        jsr     L6966
        jmp     (L2065)

        adc     #$73
        jsr     L200C
        .byte   $62
        jmp     (L636F)

        .byte   $6B
        .byte   $73
        jsr     L6F6C
        ror     L6767
        cli
        asl     $22
        asl     $7E
        asl     $9D
        ora     $CF
        ora     $4B
        ora     $25
        ora     $36,x
        ora     $EF
        .byte   $04
        ora     $3904,y
        .byte   $04
        dec     $03,x
        bcs     L8A1A
        sta     L7903
L8A1A:  .byte   $04
        adc     #$03
        plp
        .byte   $03
        .byte   $80
        .byte   $02
        .byte   $9C
        .byte   $02
        .byte   $6B
        .byte   $02
        .byte   $02
        .byte   $02
        sed
        ora     ($26,x)
        ora     ($34,x)
        ora     ($8A,x)
        ora     (zp_a6,x)
        brk
        .byte   $2F
        brk
        .byte   $17
        brk
        .byte   $0C
        brk
        lsr     L0007,x
        ora     $4600,x
        eor     #$4C
        eor     $4F
        bvc     L8A95
        jsr     zp_0B
        .byte   $53
        .byte   $54
        .byte   $52
        eor     #$4E
        .byte   $47
        .byte   $4F
        bvc     L8A58
        brk
        eor     $58
        .byte   $54
        .byte   $52
        eor     ($48,x)
        eor     $41
L8A58           := * + 1
        ora     #$00
        pha
L8A5A:  eor     $41
        bvc     L8AAD
        bvc     L8AB3
        jsr     L0008
        eor     $58
        .byte   $54
        .byte   $52
L8A68           := * + 1
        eor     ($49,x)
        .byte   $4F
L8A6B           := * + 1
        jsr     L0007
        bvc     L8AB0
        .byte   $53
        .byte   $43
        eor     ($4C,x)
        eor     #$4F
        asl     $00
        .byte   $47
        .byte   $4F
        .byte   $54
        .byte   $4F
        cli
        eor     L2020,y
        ora     $00
        .byte   $43
        .byte   $4F
        eor     $414D
        lsr     $4944
        .byte   $04
        brk
        .byte   $53
        .byte   $43
        .byte   $52
        eor     $45
        lsr     $504F
        .byte   $03
        brk
L8A95:  jsr     L2020
        jsr     L2020
        jsr     L0020
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
L8AAD:  brk
        brk
        brk
L8AB0:  brk
        brk
        brk
L8AB3:  brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        and     $02
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
L8C08:  .byte   $00,$25,$0C,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$01,$00,$CF,$1A,$1C
        .byte   $00,$30,$04,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$50,$41,$54,$43,$48
        .byte   $20,$20,$20,$43,$31,$36,$42,$49
        .byte   $54,$43,$4F,$20,$20,$20,$20,$20
        .byte   $20,$20,$20,$20,$20,$20,$20,$20
        .byte   $20,$20,$20,$20,$20,$20,$20,$20
        .byte   $20,$20,$20,$20,$20,$20,$20,$20
        .byte   $20,$20,$20,$20,$20,$20,$20,$20
        .byte   $20,$20,$20,$20,$20,$20,$20,$20
        .byte   $20,$20,$20,$20,$20,$20,$20,$20
        .byte   $20,$20,$20,$20,$20,$20,$20,$20
        .byte   $20,$20,$20,$20,$20,$20,$20,$20
        .byte   $20,$20,$20,$20,$20,$20,$20,$20
        .byte   $20,$20,$20,$20,$20,$20,$20,$20
        .byte   $20,$25,$16,$20,$20,$20,$20,$20
        .byte   $20,$20,$20,$20,$20,$20,$20,$20
        .byte   $20,$20,$20,$20,$20,$20,$20,$20
        .byte   $20,$20,$20,$20,$20,$01,$02,$02
        .byte   $02,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$02,$80,$02
        .byte   $80,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$0A,$04,$28
        .byte   $00,$09,$00,$00,$00,$0D,$01,$0F
        .byte   $00,$04,$00,$05,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$25,$03,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00,$00,$00,$00,$00,$00
        .byte   $00,$00,$00
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        brk
        ora     ($00,x)
        dec     a:$1A
        brk
        bvc     L8EAE
        .byte   $54
        .byte   $43
        pha
        jsr     L2020
        ora     ($00,x)
        asl     a:$12,x
        brk
        brk
        brk
        brk
        brk
        sei
        brk
        rol     a
        brk
        adc     ($84,x)
        and     $50AC
        .byte   $87
        .byte   $2B
        .byte   $D4
        ora     #$9A
        ora     ($03,x)
        .byte   $07
        brk
        .byte   $74
        .byte   $03
        bvs     L8EAA
        brk
        .byte   $17
        .byte   $72
        asl     a:$61
        .byte   $A7
        brk
        .byte   $B2
        sbc     (zp_0A),y
        txs
        ora     ($03,x)
        adc     ($98,x)
        brk
        adc     zp_0B,x
        bvs     L8EBF
        .byte   $87
L8EAA           := * + 1
        bit     $D300
        .byte   $14
        txs
L8EAE:  ora     ($03,x)
        .byte   $87
        bit     L7506
        php
        bvs     L8ECE
        txs
        ora     ($03,x)
        .byte   $80
        jsr     L7400
        .byte   $03
L8EBF:  bvs     L8ED8
        txs
        ora     ($03,x)
        .byte   $82
        .byte   $80
        .byte   $02
        php
        sta     L7500,x
        .byte   $0B
        bvs     L8EE5
L8ECE:  txs
        ora     (L0004,x)
        rts

        .byte   $75,$09,$70,$17,$20,$80
L8ED8:  .byte   $20,$D2,$F3,$00,$17,$72,$04,$96
        .byte   $2E,$91,$00,$29,$00
L8EE5:  .byte   $60,$84,$2A,$AC,$50,$00,$00,$72
        .byte   $04,$9A,$01,$03,$60,$98,$00,$75
        .byte   $0B,$70,$17,$96,$2B,$00,$AB,$00
        .byte   $29,$00,$60,$84,$2A,$AC,$50,$00
        .byte   $01,$72,$04,$9A,$25,$0D,$01,$03
        .byte   $60,$98,$00,$75,$0B,$70,$17,$96
        .byte   $2B,$00,$08,$01,$03,$00,$9A,$01
        .byte   $04,$60,$75,$09,$70,$17,$20,$69
        .byte   $00,$60,$72,$14,$6A,$22,$81,$C0
        .byte   $03,$01,$DA,$D4,$1C,$22,$8A,$14
        .byte   $80,$55,$68,$8A,$12,$80,$44,$68
        .byte   $8A,$0D,$80
        jmp     L8A68

        php
        .byte   $80
        .byte   $52
        pla
        txa
        .byte   $03
        dec     $80,x
        .byte   $07
        txa
        and     ($21,x)
        .byte   $83
        .byte   $02
        .byte   $80
        ora     $0808
        .byte   $DA
        .byte   $D4
        asl     a
        jsr     L6180
        .byte   $A3
        .byte   $80
        eor     (zp_a2,x)
        pla
        txa
        ora     L8321
        .byte   $02
        .byte   $80
        ora     $06,x
        asl     $DA
        sbc     ($03),y
        .byte   $80
        .byte   $5A
        pla
        jsr     L966B
        .byte   $03
        .byte   $AB
        ora     ($2D,x)
        brk
        .byte   $64
        sty     $2E
L8F7C           := * + 2
        ldy     a:$50
        ldy     $30
        .byte   $64
        brk
        .byte   $A7
        brk
        .byte   $D2
        .byte   $0C
        .byte   $82
        .byte   $80
        .byte   $1B
        php
        sta     a:$00,x
        sta     ($02),y
        .byte   $8B
        .byte   $83
        brk
        .byte   $64
        brk
        .byte   $A7
        ora     $B2
        sbc     (zp_0B),y
        .byte   $82
        .byte   $80
        rol     L9D08
        brk
        brk
        sta     ($02),y
        txa
        adc     ($64),y
        brk
        .byte   $A7
        pla
        brk
        adc     #$20
        ora     $D2
        .byte   $12
        .byte   $64
        ora     ($EC,x)
        .byte   $A7
        .byte   $83
        .byte   $02
        .byte   $80
        .byte   $43
        .byte   $04
        .byte   $04
        .byte   $DA
        .byte   $D4
        ora     $00
        pla
        ora     ($E1,x)
        adc     #$20
        ora     ($B3,x)
        .byte   $D4
        .byte   $3A
L8FC4:  .byte   $64
        jsr     LA7EC
        .byte   $83
        .byte   $02
        .byte   $80
        .byte   $47
        .byte   $04
        .byte   $04
        .byte   $DA
        .byte   $D4
        asl     L6421,x
        jsr     LA7EC
        .byte   $80
        bmi     L8F7C
        .byte   $9B
        ora     ($4F,x)
        .byte   $64
        brk
        .byte   $A7
        jsr     zp_a3
        .byte   $04
        .byte   $CB
        .byte   $D7
        ora     ($78,x)
        sty     L69A2
        jsr     L68EE
        txa
        ora     L8082
        .byte   $4B
        php
        sta     a:$00,x
        sta     ($02),y
        brk
        adc     #$00
        pla
        txa
        cmp     ($21,x)
        brk
L9000:  .byte   $B3
        sbc     ($0E),y
        .byte   $82
        .byte   $80
        rts

        .byte   $08,$9D,$00,$25,$17,$00,$91,$02
        .byte   $00,$A4,$30,$8A,$03,$21,$A4,$30
        .byte   $96,$2F,$00,$23,$02,$02,$00,$23
        .byte   $81,$FF,$7F,$E1,$EE,$D2,$09,$22
        .byte   $82,$80,$7A,$EB,$01,$50,$8A,$60
        .byte   $23
        brk
        .byte   $D2
        ora     #$22
        .byte   $82
        .byte   $80
        ror     $01EB,x
        bvc     L8FC4
        .byte   $53
        .byte   $22
        .byte   $82
        .byte   $80
        .byte   $7F
        .byte   $EB
        ora     ($50,x)
        asl     $69
        .byte   $23
        brk
        .byte   $B3
        sbc     (L0007),y
        ora     ($68,x)
        .byte   $23
        sbc     ($6B,x)
        txa
        .byte   $02
        brk
        pla
        .byte   $23
        brk
        .byte   $B2
        sbc     ($19),y
        .byte   $22
        and     ($EC,x)
        stx     $83
        .byte   $CB
        .byte   $23
        asl     a
        .byte   $8F
        brk
        .byte   $0F
        .byte   $CB
        .byte   $D7
        ora     ($78,x)
        iny
        and     ($EE,x)
        adc     #$23
        asl     a
        sta     L8A6B
        .byte   $E2
        jsr     L09D4
        .byte   $22
        and     ($EC,x)
        .byte   $80
        and     $21C8
        inc     $2269
        and     ($ED,x)
        cpx     $0122
        cpx     $2106
        .byte   $A3
        bvs     L9097
        .byte   $22
        brk
        asl     $21
        .byte   $A3
        iny
        stx     L0004,y
        brk
        and     $2402,x
        ora     ($87,x)
L9097           := * + 1
        sta     ($25,x)
        brk
        rts

        .byte   $00,$81,$48,$02,$70,$0F,$87,$14
        .byte   $87,$13,$A3,$A4,$81,$26,$96,$81
        .byte   $25,$6F,$02,$02,$00,$01,$22,$00
        .byte   $A7,$69,$68,$20,$21,$B2,$D4,$20
        .byte   $22,$20,$EC,$A7,$83,$02,$80,$83
        .byte   $08,$08,$DA,$D4,$0E,$22,$20,$EC
        .byte   $22,$20,$EC,$A7,$80,$61,$A3,$80
        .byte   $41,$A2,$C8,$20,$ED,$68,$8A,$DB
        .byte   $96,$03,$00,$CD,$03,$2B,$00,$87
        .byte   $2D,$87,$2C,$72,$04,$9A,$01,$03
        .byte   $82,$80,$8B,$08,$9D,$00,$75,$0B
        .byte   $70,$17,$9A,$01,$02,$60,$80,$50
        .byte   $75,$0A,$70,$17,$9A,$01
L9100:  .byte   $02,$75,$0D,$70,$17,$60,$00,$A7
        .byte   $00,$24,$03,$B2,$F1,$79,$87,$2E
        .byte   $00,$76,$03,$70,$17,$87,$2E,$60
        .byte   $98,$01,$00,$76,$02,$00,$70,$1E
        .byte   $00,$D3,$2A,$82,$80,$9C,$08,$9D
        .byte   $00,$70,$1E,$00,$91,$02,$87,$2F
        .byte   $E7,$04,$00,$C4,$87,$2F,$E7,$05
        .byte   $82,$80,$AD,$EB,$01,$50,$82,$80
        .byte   $AE,$08,$9D,$91,$04,$87,$2D,$87
        .byte   $2C,$72,$04,$8A,$37,$87,$2F,$A4
        .byte   $2B,$87,$2B,$E7,$04,$01,$C4,$87
        .byte   $2B,$E7,$03,$00,$C4,$60,$91,$09
        .byte   $87,$2B,$E7,$05,$60,$EB,$00,$50
        .byte   $87,$2B,$E7,$01,$00,$C4,$87,$2B
        .byte   $E7,$02,$00,$87,$2E,$91,$08,$C4
        .byte   $87,$2B,$01,$E1,$C4,$82,$80,$AF
        .byte   $08,$9D,$91,$04,$8B,$AF,$00,$87
        .byte   $2D,$87,$2C,$72,$04,$9A,$01,$03
        .byte   $82,$80,$B6,$08,$9D,$00,$75,$0B
        .byte   $70,$17,$9A,$01,$02,$60,$80,$50
        .byte   $75,$0A,$70,$17,$9A,$01,$02,$75
        .byte   $0D,$70,$17,$00,$60,$98,$91,$06
        .byte   $A4,$2A,$87,$2A,$81,$31,$1E,$01
        .byte   $DA,$D4,$CC,$87,$2A,$00,$B2,$F1
        .byte   $6F,$87,$2E,$00,$76,$03,$70,$17
        .byte   $87,$2A,$70,$22,$00,$70,$1E,$00
        .byte   $D3,$2A,$82,$80,$CB,$08,$9D,$00
        .byte   $70,$1E,$00,$91,$02,$87,$2F,$E7
        .byte   $04,$00,$C4,$87,$2F,$E7,$05,$82
        .byte   $80,$DD,$EB,$01,$50,$82,$80,$DE
        .byte   $08,$9D,$91,$04,$87,$2D,$87,$2C
        .byte   $72,$04,$8A,$32,$87,$2F,$A4,$2B
        .byte   $87,$2B,$E7,$04,$01,$C4,$87,$2B
        .byte   $E7,$24,$0D,$03,$01,$C4,$87,$2B
        .byte   $E7,$01,$00,$C4,$87,$2B,$E7,$02
        .byte   $81,$FF,$7F,$C4,$87,$2B,$87,$2A
        .byte   $C4,$87,$2B,$E7,$05,$60,$EB,$00
        .byte   $50,$82,$80,$DF,$08,$9D,$91,$04
        .byte   $8A,$06,$87,$2D,$87,$2C,$72,$04
        .byte   $00,$01,$72,$0E,$96,$2F,$00,$77
        .byte   $04,$2A,$00,$87,$2C,$87,$2B,$72
        .byte   $04,$9A,$01,$03,$82,$80,$E6,$08
        .byte   $9D,$00,$75,$0B,$70,$17,$9A,$01
        .byte   $02,$60,$80,$50,$75,$0A
L925E:  .byte   $70,$17,$9A,$01,$02,$75,$0D,$70
        .byte   $17,$60,$00,$A7,$00,$B2,$F1,$74
        .byte   $87,$2D,$01,$76,$03,$70,$17,$87
        .byte   $2D,$60,$98,$00,$00,$76,$02,$00
        .byte   $70,$1E,$00,$D3,$2A,$82,$80,$EC
        .byte   $08,$9D,$00,$70,$1E,$00,$91,$02
        .byte   $87,$2E,$E7,$04,$00,$C4,$87,$2E
        .byte   $E7,$05,$82,$80,$FD,$EB,$01,$50
        .byte   $82,$80,$FE,$08,$9D,$91,$04,$87
        .byte   $2C,$87,$2B,$72,$04,$8A,$35,$87
        .byte   $2E,$A4,$2A,$87,$2A,$E7,$04,$01
        .byte   $C4,$87,$2A,$E7,$03,$00,$C4,$87
        .byte   $2A,$01,$E1,$C4,$87,$2A,$E7,$01
        .byte   $00,$C4,$87,$2A,$E7,$02,$81,$FF
        .byte   $7F,$C4,$60,$91,$09,$87,$2A,$E7
        .byte   $05,$60
        .byte   $EB
        brk
        bvc     L925E
        .byte   $80
        .byte   $FF
        php
        sta     $0491,x
        brk
        ora     ($72,x)
        asl     $2E96
        brk
        inc     L0004
        ora     ($00,x)
        ora     ($6B,x)
        .byte   $22
        pla
        jsr     LD47B
        .byte   $27
        jsr     L9B78
        .byte   $04
        .byte   $04
        brk
        sta     ($00,x)
        .byte   $02
        jsr     L0079
        bvs     L9315
        brk
        bvs     L9324
        brk
        .byte   $D3
        ora     ($24),y
        .byte   $17
        .byte   $82
        sta     ($06,x)
        php
        sta     L7000,x
        asl     L9100,x
L9315:  .byte   $02
        brk
        ora     ($72,x)
        .byte   $04
        brk
        .byte   $6B
        txa
        and     $2100,y
        .byte   $9B
        .byte   $04
        .byte   $04
        brk
L9324:  ora     (L0020,x)
        adc     L7401,y
        .byte   $02
        ora     ($D3,x)
        .byte   $13
        .byte   $82
        sta     ($18,x)
        php
        sta     L7000,x
        asl     L9100,x
        .byte   $02
        brk
        ora     ($72,x)
        .byte   $04
        brk
        .byte   $6B
        txa
        .byte   $17
        brk
        bvs     L9361
        brk
        .byte   $D3
        ora     ($82),y
        sta     ($2A,x)
        php
        sta     L7000,x
        asl     L9100,x
        .byte   $02
        brk
        ora     ($72,x)
        .byte   $04
        brk
        .byte   $6B
        stx     $03,y
        php
        asl     $06
        brk
        sta     $81
        tsx
L9361           := * + 1
        sbc     $85
        sta     ($B9,x)
        ldy     #$D5
        .byte   $82
        brk
        dey
        ora     ($05,x)
        ora     ($EC,x)
        lda     $0802
        sty     $2080
        bvs     L938A
        brk
        lda     $EE02
        adc     L2068
        and     $B2
        .byte   $D4
        asl     $03AD,x
        jsr     L02A2
        sty     L7361
        .byte   $02
L938A           := * + 1
        adc     ($01,x)
        cpx     $0188
        ora     L0020
        php
        sty     $ECED
        adc     ($00,x)
        .byte   $A7
        bvs     L93A8
        jsr     L68ED
        txa
        cmp     L8286,x
        .byte   $14
        lda     $0203
        sty     L7503
        php
L93A8:  stx     $82
        .byte   $14
        .byte   $82
        sta     ($3C,x)
        php
        sta     L7500,x
        .byte   $0B
        stx     $82
        .byte   $14
        dey
        ora     ($05,x)
        tya
        brk
        adc     zp_0B,x
        stx     $82
        .byte   $14
        adc     $0E,x
        brk
        bvs     L93E3
        brk
        .byte   $D3
        ora     #$01
        ldx     $01
        .byte   $04
        .byte   $02
        .byte   $0F
        brk
        bvs     L93E2
        sta     $81
        lda     $05D4,x
        stx     $82
        .byte   $14
        adc     $0E,x
        brk
        bvs     L93FC
        brk
        .byte   $D3
        ora     #$01
L93E2:
L93E3           := * + 1
        ldx     $01
        .byte   $04
        .byte   $02
        .byte   $0F
        brk
        bvs     L93FB
        sta     $81
        tsx
        sta     $81
        lda     $D4A0,y
        adc     $0188
        ora     $01
        cpx     $02AD
        php
L93FB:
L93FC           := * + 1
        sty     $2080
        bvs     L9415
        .byte   $73
        ora     #$00
        lda     $EE02
L9408           := * + 2
        adc     L2068
        bit     L0004
        and     $B2
        .byte   $D4
        asl     $03AD,x
        jsr     L02A2
L9415           := * + 1
        sty     L7361
        .byte   $02
        adc     ($01,x)
        cpx     $0188
        ora     L0020
        php
        sty     $ECED
        adc     ($00,x)
        .byte   $A7
        bvs     L9437
        jsr     L68ED
        txa
        cmp     $0973,x
        stx     $82
        .byte   $14
        lda     $0203
L9437           := * + 2
        sty     L7503
        php
        stx     $82
        .byte   $14
        .byte   $82
        sta     (zp_3E,x)
        php
        sta     L7500,x
        .byte   $0B
        stx     $82
        .byte   $14
        dey
        ora     ($05,x)
        tya
        brk
        adc     zp_0B,x
        stx     $82
        .byte   $14
        adc     $0E,x
        brk
        bvs     L9474
        brk
        .byte   $D3
        ora     #$01
        ldx     $01
        .byte   $04
        .byte   $02
        .byte   $0F
        brk
        bvs     L9473
        sta     $81
        ldy     $05D4,x
        stx     $82
        .byte   $14
        adc     $0E,x
        brk
        bvs     L948D
        brk
        .byte   $D3
        ora     #$01
L9473:
L9474           := * + 1
        ldx     $01
        .byte   $04
        .byte   $02
        .byte   $0F
        brk
        bvs     L948C
        stx     $06,y
        bit     $0507
        brk
        sta     $81
        .byte   $B7
        sbc     $85
        sta     ($B6,x)
        ldy     #$D5
        .byte   $83
        brk
L948C:  dey
L948D:  ora     ($05,x)
        ora     ($EC,x)
        lda     $0802
        sty     $2080
        bvs     L94AE
        brk
        lda     $EE02
        jmp     (L2068)

        bit     $B2
        .byte   $D4
        .byte   $1F
        lda     $2003
        ldx     #$02
        sty     L7361
        ora     $61
L94AE:  ora     ($EC,x)
        dey
        ora     ($05,x)
        jsr     L8C08
        .byte   $02
        ldx     #$EC
        adc     ($00,x)
        .byte   $A7
        bvs     L94CD
        jsr     L68ED
        txa
        .byte   $DC
        stx     $82
        .byte   $14
        lda     $0203
        sty     L7503
        php
L94CD:  stx     $82
        .byte   $14
        .byte   $82
        sta     (L0040,x)
        php
        sta     L7500,x
        .byte   $0B
        stx     $82
        .byte   $14
        dey
        ora     ($05,x)
        tya
        brk
        adc     zp_0B,x
        stx     $82
        .byte   $14
        adc     $0E,x
        brk
        bvs     L9508
        brk
        .byte   $D3
        ora     #$01
        ldx     $01
        .byte   $04
        .byte   $02
        bpl     L94F4
L94F4:  bvs     L9507
        sta     $81
        lda     $05D4,x
        stx     $82
        .byte   $14
        adc     $0E,x
        brk
        bvs     L9521
        brk
        .byte   $D3
        ora     #$01
L9507:
L9508           := * + 1
        ldx     $01
        bit     $0E
        .byte   $04
        .byte   $02
        bpl     L950F
L950F:  bvs     L9522
        sta     $81
        .byte   $B7
        sta     $81
        ldx     $A0,y
        .byte   $D4
        ror     $0188
        ora     $01
        cpx     $02AD
L9521:  php
L9522:  sty     $2080
        bvs     L953C
        .byte   $73
        ora     #$00
        lda     $EE02
        jmp     (L2068)

        bit     $B2
        .byte   $D4
        .byte   $1F
        lda     $2003
        ldx     #$02
        sty     L7361
L953C:  ora     $61
        ora     ($EC,x)
        dey
        ora     ($05,x)
        jsr     L8C08
        .byte   $02
        ldx     #$EC
        adc     ($00,x)
        .byte   $A7
        bvs     L955D
        jsr     L68ED
        txa
        .byte   $DC
        .byte   $73
        ora     #$86
        .byte   $82
        .byte   $14
        lda     $0203
L955D           := * + 2
        sty     L7503
        php
        stx     $82
        .byte   $14
        .byte   $82
        sta     ($42,x)
        php
        sta     L7500,x
        .byte   $0B
        stx     $82
        .byte   $14
        dey
        ora     ($05,x)
        tya
        brk
        adc     zp_0B,x
        stx     $82
        .byte   $14
        adc     $0E,x
        brk
        bvs     L959A
        brk
        .byte   $D3
        ora     #$01
        ldx     $01
        .byte   $04
        .byte   $02
        bpl     L9586
L9586:  bvs     L9599
        sta     $81
        ldy     $05D4,x
        stx     $82
        .byte   $14
        adc     $0E,x
        brk
        bvs     L95B3
        brk
        .byte   $D3
        ora     #$01
L9599:
L959A           := * + 1
        ldx     $01
        .byte   $04
        .byte   $02
        bpl     L959F
L959F:  bvs     L95B2
        stx     $05,y
        lsr     $0608
        brk
        sta     $81
        ldy     $E5,x
        sta     $81
        .byte   $B3
        ldy     #$D5
        .byte   $82
        brk
L95B2:  dey
L95B3:  ora     ($05,x)
        ora     ($EC,x)
        lda     $0802
        sty     $2080
        bvs     L95D4
        brk
        lda     $EE02
        adc     L2068
        and     $B2
        .byte   $D4
        asl     $03AD,x
        jsr     L02A2
        sty     L7361
        .byte   $03
L95D4           := * + 1
        adc     ($01,x)
        cpx     $0188
        ora     L0020
        php
        sty     $ECED
        adc     ($00,x)
        .byte   $A7
        bvs     L95F2
        jsr     L68ED
        txa
        cmp     L8286,x
        .byte   $14
        lda     $0203
        sty     L7503
        php
L95F2:  stx     $82
        .byte   $14
        .byte   $82
        sta     ($44,x)
        php
        sta     L7500,x
        .byte   $0B
        stx     $82
        .byte   $14
        dey
        ora     ($05,x)
        tya
        brk
        adc     zp_0B,x
        stx     $82
        bit     $18
        .byte   $14
        adc     $0E,x
        brk
        bvs     L962F
        brk
        .byte   $D3
        ora     #$01
        ldx     $01
        .byte   $04
        .byte   $02
        ora     ($00),y
        bvs     L962E
        sta     $81
        lda     $05D4,x
        stx     $82
        .byte   $14
        adc     $0E,x
        brk
        bvs     L9648
        brk
        .byte   $D3
        ora     #$01
L962E:
L962F           := * + 1
        ldx     $01
        .byte   $04
        .byte   $02
        ora     ($00),y
        bvs     L9647
        sta     $81
        ldy     $85,x
        sta     ($B3,x)
        ldy     #$D4
        adc     $0188
        ora     $01
        cpx     $02AD
        php
L9647:
L9648           := * + 1
        sty     $2080
        bvs     L9661
        .byte   $73
        ora     #$00
        lda     $EE02
        adc     L2068
        and     $B2
        .byte   $D4
        asl     $03AD,x
        jsr     L02A2
        sty     L7361
L9661:  .byte   $03
        adc     ($01,x)
        cpx     $0188
        ora     L0020
        php
L966B           := * + 1
        sty     $ECED
        adc     ($00,x)
        .byte   $A7
        bvs     L9681
        jsr     L68ED
        txa
        cmp     $0973,x
        stx     $82
        .byte   $14
        lda     $0203
L9681           := * + 2
        sty     L7503
        php
        stx     $82
        .byte   $14
        .byte   $82
        sta     ($46,x)
        php
        sta     L7500,x
        .byte   $0B
        stx     $82
        .byte   $14
        dey
        ora     ($05,x)
        tya
        .byte   $00,$75,$0B,$86,$82,$14,$75,$0E
        .byte   $00,$70,$1E,$00,$D3,$09,$01,$A6
        .byte   $01,$04,$02,$11,$00,$70,$11,$85
        .byte   $81,$BC,$D4,$05,$86,$82,$14,$75
        .byte   $0E,$00,$70,$1E,$00,$D3,$09,$01
        .byte   $A6,$01,$04,$02,$11,$00,$70,$11
        .byte   $96,$06,$47,$0A,$07,$00,$85,$81
        .byte   $B1,$E5,$85,$81,$B0,$A0,$D5,$ED
        .byte   $00,$88,$01,$05,$01,$EC,$AD,$02
        .byte   $08,$8C,$80,$20,$70,$15,$00,$AD
        .byte   $02,$EE,$6E,$68,$20,$26,$B2,$D5
        .byte   $88,$00,$AD,$03,$20,$A2,$02,$8C
        .byte   $61,$73,$04,$AD,$03,$20,$A2,$02
        .byte   $8C,$63,$73,$05,$61,$01,$EC,$A7
        .byte   $86,$83,$DB,$D0,$24,$05,$10,$10
        .byte   $DA,$D4,$0F,$88,$01,$05,$20,$08
        .byte   $8C,$ED,$EC,$61,$01,$EC,$A7,$C8
        .byte   $8A,$1B,$88,$01,$05,$20,$08,$8C
        .byte   $ED,$EC,$63,$01,$EC,$A7,$C8,$88
        .byte   $01,$05,$20,$08,$8C,$02,$A2,$EC
        .byte   $63,$02,$EC,$A7,$C8,$61,$02,$EC
        .byte   $A7,$86,$83,$DB,$D0,$10,$10,$DA
        .byte   $D4,$10,$88,$01,$05,$20,$08,$8C
        .byte   $05,$A2,$EC,$61,$02,$EC,$A7,$C8
        .byte   $8A,$1C,$88,$01,$05,$20,$08,$8C
        .byte   $05,$A2,$EC,$63,$03,$EC,$A7,$C8
        .byte   $88,$01,$05,$20,$08,$8C,$06,$A2
        .byte   $EC,$63,$04,$EC,$A7,$C8,$20,$ED
        .byte   $68,$8B,$72,$FF,$86,$82,$14,$AD
        .byte   $03,$02,$8C,$03,$75,$08,$86,$82
        .byte   $14,$82,$81,$48,$08,$9D,$00,$75
        .byte   $0B,$86,$82,$14,$88,$01,$05,$98
        .byte   $00,$75,$0B,$86,$82,$14,$75,$0E
        .byte   $00,$70,$1E,$00,$D3,$09,$01,$A6
        .byte   $01,$04,$02,$12,$00,$70,$11,$85
        .byte   $81,$BD,$D4,$05,$86,$82,$14,$75
        .byte   $0E,$00,$70,$1E,$00,$D3,$09,$01
        .byte   $A6,$01,$04,$02,$12,$00,$70,$11
        .byte   $85,$81,$B1,$85,$81,$B0,$A0,$D5
        .byte   $D8,$00,$88,$01,$05,$01,$EC,$AD
        .byte   $02,$08,$8C,$80,$20,$70,$15,$73
        .byte   $09,$00,$AD,$02,$EE,$6E,$68,$20
        .byte   $26,$B2,$D5,$88,$00,$AD,$03,$20
        .byte   $A2,$02,$8C,$61,$73,$04,$AD,$03
        .byte   $20,$A2,$02,$8C,$63,$73,$05,$61
        .byte   $01,$EC,$A7,$86,$83,$DB,$D0,$10
        .byte   $10,$DA,$D4,$0F,$24,$0F,$88,$01
        .byte   $05,$20,$08,$8C,$ED,$EC,$61,$01
        .byte   $EC,$A7,$C8,$8A,$1B,$88,$01,$05
        .byte   $20,$08,$8C,$ED,$EC,$63,$01,$EC
        .byte   $A7,$C8,$88,$01,$05,$20,$08,$8C
        .byte   $02,$A2,$EC,$63,$02,$EC,$A7,$C8
        .byte   $61,$02,$EC,$A7,$86,$83,$DB,$D0
        .byte   $10,$10,$DA,$D4,$10,$88,$01,$05
        .byte   $20,$08,$8C,$05,$A2,$EC,$61,$02
        .byte   $EC,$A7,$C8,$8A,$1C,$88,$01,$05
        .byte   $20,$08,$8C,$05,$A2,$EC,$63,$03
        .byte   $EC,$A7,$C8,$88,$01,$05,$20,$08
        .byte   $8C,$06,$A2,$EC,$63,$04,$EC,$A7
        .byte   $C8,$20,$ED,$68,$8B,$72,$FF,$73
        .byte   $09,$86,$82,$14,$AD,$03,$02,$8C
        .byte   $03,$75,$08,$86,$82,$14,$82,$81
        .byte   $4A,$08,$9D,$00,$75,$0B,$86,$82
        .byte   $14,$88,$01,$05,$98,$00,$75,$0B
        .byte   $86,$82,$14,$75,$0E,$00,$70,$1E
        .byte   $00,$D3,$09,$01,$A6,$01,$04,$02
        .byte   $12,$00,$70,$11,$85,$81,$BC,$D4
        .byte   $05,$86,$82,$14,$75,$0E,$00,$70
        .byte   $1E,$00,$D3,$09,$01,$A6,$01,$04
        .byte   $02,$12,$00,$70,$11,$96,$07,$00
        .byte   $85,$0B,$06,$00,$85,$81,$AE,$E5
        .byte   $85,$81,$AD,$A0,$D5,$8F,$00,$88
        .byte   $01,$05,$01,$EC,$AD,$02,$08,$8C
        .byte   $80,$20,$70,$15,$00,$AD,$02,$EE
        .byte   $6D,$68,$20,$25,$B2,$D4,$2B,$AD
        .byte   $03,$20,$A2,$02,$8C,$61,$73,$06
        .byte   $61,$01,$EC,$88,$01,$05,$20,$08
        .byte   $8C,$ED,$EC,$03,$70,$0F,$61,$04
        .byte   $EC,$88,$01,$05,$24,$19,$20,$08
        .byte   $8C,$05,$A2,$EC,$03,$70,$0F,$20
        .byte   $ED,$68,$8A,$D0,$86,$82,$14,$AD
        .byte   $03,$02,$8C,$03,$75,$08,$86,$82
        .byte   $14,$82,$81,$4C,$08,$9D,$00,$75
        .byte   $0B,$86,$82,$14,$88,$01,$05,$98
        .byte   $00,$75,$0B,$86,$82,$14,$75,$0E
        .byte   $00,$70,$1E,$00,$D3,$09,$01,$A6
        .byte   $01,$04,$02,$13,$00,$70,$11,$85
        .byte   $81,$BD,$D4,$05,$86,$82,$14,$75
        .byte   $0E,$00,$70,$1E,$00,$D3,$09,$01
        .byte   $A6,$01,$04,$02,$13,$00,$70,$11
        .byte   $85,$81,$AE,$E5,$85,$81,$AD,$A0
        .byte   $D4,$7A,$88,$01,$05,$01,$EC,$AD
        .byte   $02,$08,$8C,$80,$20,$70,$15,$73
        .byte   $09,$00,$AD,$02,$EE,$6D,$68,$20
        .byte   $25,$B2,$D4,$2B,$AD,$03,$20,$A2
        .byte   $02,$8C,$61,$73,$06,$61,$01,$EC
        .byte   $88,$01,$05,$20,$08,$8C,$ED,$EC
        .byte   $03,$70,$0F,$61,$04,$EC,$88,$01
        .byte   $05,$20,$08,$8C,$05,$A2,$EC,$03
        .byte   $70,$0F,$20,$ED,$68,$8A,$D0,$73
        .byte   $09,$86,$82,$14,$AD,$03,$02,$8C
        .byte   $03,$75,$08,$86,$82,$14,$82,$81
        .byte   $4E,$08,$9D,$00,$75,$0B,$86,$82
        .byte   $14,$88,$01,$05,$98,$00,$75,$0B
        .byte   $86,$82,$14,$75,$0E,$00,$70,$1E
        .byte   $00,$D3,$09,$01,$A6,$01,$04,$02
        .byte   $13,$00,$70,$11,$85,$81,$BC,$D4
        .byte   $05,$86,$82,$14,$75,$0E,$00,$70
        .byte   $1E,$00,$D3,$09,$01,$A6,$01,$04
        .byte   $02,$13,$00,$70,$11,$96,$06,$00
        .byte   $C3,$0C,$06,$00,$24,$06,$85,$81
        .byte   $AB,$E5,$85,$81,$AA,$A0,$D5,$8F
        .byte   $00,$88,$01,$05,$01,$EC,$AD,$02
        .byte   $08,$8C,$80,$20,$70,$15,$00,$AD
        .byte   $02,$EE,$6D,$68,$20,$25,$B2,$D4
        .byte   $2B,$AD,$03,$20,$A2,$02,$8C,$61
        .byte   $73,$07,$61,$01,$EC,$88,$01,$05
        .byte   $20,$08,$8C,$ED,$EC,$03,$70,$0F
        .byte   $61,$04,$EC,$88,$01,$05,$20,$08
        .byte   $8C,$05,$A2,$EC,$03,$70,$0F,$20
        .byte   $ED,$68,$8A,$D0,$86,$82,$14,$AD
        .byte   $03,$02,$8C,$03,$75,$08,$86,$82
        .byte   $14,$82,$81,$50,$08,$9D,$00,$75
        .byte   $0B,$86,$82,$14,$88,$01,$05,$98
        .byte   $00,$75,$0B,$86,$82,$14,$75,$0E
        .byte   $00,$70,$1E,$00,$D3,$09,$01,$A6
        .byte   $01,$04,$02,$14,$00,$70,$11,$85
        .byte   $81,$BD,$D4,$05,$86,$82,$14,$75
        .byte   $0E,$00,$70,$1E,$00,$D3,$09,$01
        .byte   $A6,$01,$04,$02,$14,$00,$70,$11
        .byte   $85,$81,$AB,$E5,$85,$81,$AA,$A0
        .byte   $D4,$7A,$88,$01,$05,$01,$EC,$AD
        .byte   $02,$08,$8C,$80,$20,$70,$15,$73
        .byte   $09,$00,$AD,$02,$EE,$6D,$68,$20
        .byte   $25,$B2,$D4,$2B,$AD,$03,$20,$A2
        .byte   $02,$8C,$61,$73,$07,$61,$01,$EC
        .byte   $88,$01,$05,$20,$08,$8C,$ED,$EC
        .byte   $03,$70,$0F,$61,$04,$EC,$88,$01
        .byte   $05,$20,$08,$8C,$05,$A2,$EC,$03
        .byte   $70,$0F,$20,$ED,$68,$8A,$D0,$73
        .byte   $09,$86,$82,$14,$AD,$03,$02,$8C
        .byte   $03,$75,$08,$86,$82,$14,$82,$81
        .byte   $52,$08,$9D,$00,$24,$10,$75,$0B
        .byte   $86,$82,$14,$88,$01,$05,$98,$00
        .byte   $75,$0B,$86,$82,$14,$75,$0E,$00
        .byte   $70,$1E,$00,$D3,$09,$01,$A6,$01
        .byte   $04,$02,$14,$00,$70,$11,$85,$81
        .byte   $BC,$D4,$05,$86,$82,$14,$75,$0E
        .byte   $00,$70,$1E,$00,$D3,$09,$01,$A6
        .byte   $01,$04,$02,$14,$00,$70,$11,$96
        .byte   $06,$00,$9A,$0D,$02,$00,$86,$82
        .byte   $14,$82,$81,$54,$08,$9D,$00,$75
        .byte   $0B,$00,$70,$1E,$00,$D3,$09,$01
        .byte   $A6,$01,$04,$02,$15,$00,$70,$11
        .byte   $85,$81,$C0,$05,$B2,$D4,$36,$00
        .byte   $85,$81,$C0,$EE,$69,$68,$20,$21
        .byte   $B2,$D4,$28
L9B78:  .byte   $86,$82,$14,$20,$02,$8C,$01,$75
        .byte   $08,$86,$82,$14,$82,$81,$57,$08
        .byte   $9D,$00,$75,$0B,$00,$70,$1E,$00
        .byte   $D3,$09,$01,$A6,$01,$04,$02,$15
        .byte   $00,$70,$11,$20,$ED,$68,$8A,$D3
        .byte   $8A,$65,$00,$04,$69,$68,$20,$21
        .byte   $B2,$D4,$28,$86,$82,$14,$20,$02
        .byte   $8C,$01,$75,$08,$86,$82,$14,$82
        .byte   $81,$5B,$08,$9D,$00,$75,$0B,$00
        .byte   $70,$1E,$00,$D3,$09,$01,$A6,$01
        .byte   $04,$02,$15,$00,$70,$11,$20,$ED
        .byte   $68,$8A,$D3,$05,$85,$81,$C0,$EE
        .byte   $69,$68,$20,$21,$B2,$D4,$28,$86
        .byte   $82,$14,$20,$02,$8C,$02,$75,$08
        .byte   $86,$82,$14,$82,$81,$5F,$08,$9D
        .byte   $00,$75,$0B,$00,$70,$1E,$00,$D3
        .byte   $09,$01,$A6,$01,$04,$02,$15,$00
        .byte   $70,$11,$20,$ED,$68,$8A,$D3,$86
        .byte   $82,$24,$1A,$14,$75,$0E,$00,$70
        .byte   $1E,$00,$D3,$09,$01,$A6,$01,$04
        .byte   $02,$15,$00,$70,$11,$96,$02,$3D
        .byte   $0F,$46,$00,$00,$6B,$90,$15,$23
        .byte   $D4,$0E,$82,$81,$63,$08,$9D,$00
        .byte   $70,$1E,$01,$91,$02,$8B,$88,$01
        .byte   $00,$81,$00,$01,$85,$81,$C0,$8D
        .byte   $EE,$A4,$46,$68,$20,$87,$46,$B2
        .byte   $D5,$B2,$00,$20,$85,$81,$C0,$8C
        .byte   $6A,$85,$81,$C0,$69,$64,$00,$21
        .byte   $08,$8C,$C8,$85,$81,$BB,$D4,$15
        .byte   $90,$0F,$23,$D4,$10,$82,$81,$73
        .byte   $08,$9D,$00,$70,$1E,$01,$91,$02
        .byte   $02,$0E,$00,$70,$11,$85,$81,$B5
        .byte   $D4,$15,$90,$11,$23,$D4,$10,$82
        .byte   $81,$83,$08,$9D,$00,$70,$1E,$01
        .byte   $91,$02,$02,$0E,$00,$70,$11,$85
        .byte   $81,$B8,$D4,$15,$90,$10,$23,$D4
        .byte   $10,$82,$81,$93,$08,$9D,$00,$70
        .byte   $1E,$01,$91,$02,$02,$0E,$00,$70
        .byte   $11,$85,$81,$B2,$D4,$15,$90,$12
        .byte   $23,$D4,$10,$82,$81,$A3,$08,$9D
        .byte   $00,$70,$1E,$01,$91,$02,$02,$0E
        .byte   $00,$70,$11,$85,$81,$AF,$D4,$15
        .byte   $90,$13,$23,$D4,$10,$82,$81,$B3
        .byte   $08,$9D,$00,$70,$1E,$01,$91,$02
        .byte   $02,$0E,$00,$70,$11,$85,$81,$AC
        .byte   $D4,$15,$90,$14,$23,$D4,$10,$82
        .byte   $81,$C3,$08,$9D,$00,$70,$1E,$01
        .byte   $91,$02,$02,$0E,$00,$70,$11,$20
        .byte   $ED,$68,$8B,$47,$FF,$81,$00,$01
        .byte   $85,$81,$C0,$8F,$00,$B2,$9F,$D5
L9D08:  .byte   $B6,$24,$07,$00,$81,$00,$01,$81
        .byte   $00,$01,$85,$81,$C0,$8F,$A3,$6A
        .byte   $81,$00,$01,$85,$81,$C0,$8F,$69
        .byte   $64,$00,$21,$08,$8C,$C8,$85,$81
        .byte   $BB,$D4,$15,$90,$0F,$23,$D4,$10
        .byte   $82,$81,$D3,$08,$9D,$00,$70,$1E
        .byte   $01,$91,$02,$02,$0E,$00,$70,$11
        .byte   $85,$81,$B5,$D4,$15,$90,$11,$23
        .byte   $D4,$10,$82,$81,$E3,$08,$9D,$00
        .byte   $70,$1E,$01,$91,$02,$02,$0E,$00
        .byte   $70,$11,$85,$81,$B8,$D4,$15,$90
        .byte   $10,$23,$D4,$10,$82,$81,$F3,$08
        .byte   $9D,$00,$70,$1E,$01,$91,$02,$02
        .byte   $0E,$00,$70,$11,$85,$81,$B2,$D4
        .byte   $15,$90,$12,$23,$D4,$10,$82,$82
        .byte   $03,$08,$9D,$00,$70,$1E,$01,$91
        .byte   $02,$02,$0E,$00,$70,$11,$85,$81
        .byte   $AF,$D4,$15,$90,$13,$23,$D4,$10
        .byte   $82,$82,$13,$08,$9D,$00,$70,$1E
        .byte   $01,$91,$02,$02,$0E,$00,$70,$11
        .byte   $85,$81,$AC,$D4,$15,$90,$14,$23
        .byte   $D4,$10,$82,$82,$23,$08,$9D,$00
        .byte   $70,$1E,$01,$91,$02,$02,$0E,$00
        .byte   $70,$11,$96,$46,$00,$3A,$10,$04
        .byte   $00,$85,$81,$C1,$81,$00,$02,$8D
        .byte   $69,$85,$81,$C1,$81,$00,$02,$8F
        .byte   $6A,$21,$00,$B2,$F1,$6F,$00,$21
        .byte   $EE,$6B,$68,$20,$23,$B2,$D4,$65
        .byte   $85,$81,$C3,$85,$81,$C2,$20,$81
        .byte   $00,$02,$8C,$A2,$9B,$04,$04,$00
        .byte   $81,$00,$02,$70,$0F,$86,$82,$14
        .byte   $82,$82,$33,$08,$9D,$00,$75,$0B
        .byte   $86
