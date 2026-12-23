"""textpatch.py: proportional line renderer for the main program.
Uses 80015cdc-80016747: an unused function (80015cdc, see deadcode.py), the glyph function (80015e48) and the line function (800160a0).
BIOS kanji stay 16 px wide; ASCII 20-7A uses our own font. VRAM layout and callers are unchanged (28 cells of 16x16 a row).
Name and nickname inserts end at their real length instead of being padded to 3 letters."""
import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mips import asm
from makefont import glyphs,TOP,ROWS,CH
START,GLYPH,LINE,END=0x80015cdc,0x80015e48,0x800160a0,0x80016748
FRONT='''
; a0 = letter ptr -> v0 = BIOS picture ptr or -1
krom: lbu v0,0(a0)
 lbu a0,1(a0)
 sll v0,v0,8
 j 0x8005bc08
 or a0,a0,v0
; v1 = 16 pixels (bit 15 = left) -> 8 bytes at a1, a1 += 8. Uses t0-t3
expand: li t3,2
e1: li t2,1
 move t1,zr
e2: andi t0,v1,0x8000
 beq t0,zr,e3
 sll v1,v1,1
 or t1,t1,t2
e3: sll t2,t2,4
 bne t2,zr,e2
 nop
 sw t1,0(a1)
 addiu t3,t3,-1
 bne t3,zr,e1
 addiu a1,a1,4
 jr ra
 nop
; frame: 16 rect, 24 pixel rows (64), 88 VRAM cell (128, ends at 216), 216-248 saved registers
; send the finished 16 px cell (column s4) to VRAM and slide the next one into place
flush: sw ra,248(sp)
 addiu a1,sp,88
 move t6,s6
 li t5,16
f1: lw v1,0(t6)
 addiu t5,t5,-1
 sll v0,v1,16
 sw v0,0(t6)
 srl v1,v1,16
 jal expand
 addiu t6,t6,4
 bne t5,zr,f1
 sll v0,s4,2
 addiu v0,v0,512
 sh v0,16(sp)
 jal 0x8004f2d4
 move a0,zr
 addiu a0,sp,16
 jal 0x8004f580
 addiu a1,sp,88
 jal 0x8004f2d4
 move a0,zr
 lw ra,248(sp)
 addiu s4,s4,1
 jr ra
 nop
; end of a line: send what is left, blank the rest
finish: jal flush
 nop
 lh v0,106(gp)
 nop
 slt v0,s4,v0
 bne v0,zr,finish
 nop
done: lw ra,244(sp)
 lw s0,216(sp)
 lw s1,220(sp)
 lw s2,224(sp)
 lw s3,228(sp)
 lw s4,232(sp)
 lw s5,236(sp)
 lw s6,240(sp)
 jr ra
 addiu sp,sp,256
'''
MAIN='''
; glyph(a0 = letter ptr, a1 = 128 bytes out): same job as before, for the menus that call it directly
glyph: lb v0,0(a0)
 addiu sp,sp,-32
 bgez v0,gret
 sw ra,28(sp)
 jal krom
 sw a1,24(sp)
 lw a1,24(sp)
 li t4,15
 li t0,-1
 bne v0,t0,g1
 li t5,16
 move t4,zr
g1: move t6,v0
g2: beq t4,zr,g3
 move v1,zr
 lbu v1,0(t6)
 lbu t0,1(t6)
 sll v1,v1,8
 or v1,v1,t0
 addiu t6,t6,2
 addiu t4,t4,-1
g3: jal expand
 addiu t5,t5,-1
 bne t5,zr,g2
 nop
gret: lw ra,28(sp)
 li v0,1
 jr ra
 addiu sp,sp,32
; line(a0 = row). s0 text, s1 where to go back to after an insert, s2 insert letters left + 1, s3 pen in cell, s4 cell, s5 width, s6 pixel rows
line: addiu sp,sp,-256
 sw ra,244(sp)
 sw s0,216(sp)
 sw s1,220(sp)
 sw s2,224(sp)
 sw s3,228(sp)
 sw s4,232(sp)
 sw s5,236(sp)
 sw s6,240(sp)
 sll s0,a0,8
 lui v0,hi(0x80072e68)
 addiu v0,v0,lo(0x80072e68)
 addu s0,s0,v0
 sll v0,a0,4
 sh v0,18(sp)
 li v0,4
 sh v0,20(sp)
 li v0,16
 sh v0,22(sp)
 addiu s6,sp,24
 move s2,zr
 move s3,zr
 move s4,zr
 move t6,s6
l0: sw zr,0(t6)
 addiu v0,v0,-1
 bne v0,zr,l0
 addiu t6,t6,4
next: lh v0,106(gp)
 lbu s5,0(s0)
 slt v0,s4,v0
 beq v0,zr,done
 nop
 beq s2,zr,text
 addiu s2,s2,-1
 beq s2,zr,pop
 nop
 bne s5,zr,draw
 nop
pop: move s0,s1
 j next
 move s2,zr
text: beq s5,zr,finish
 move s2,zr
 lui a0,hi(0x8006fdc4)
 addiu a0,a0,lo(0x8006fdc4)
 move a1,s0
 jal 0x80058178
 li a2,4
 bne v0,zr,notname
 li v0,37
 addiu s1,s0,4
 addiu s0,gp,2404
 j next
 li s2,4
notname: bne s5,v0,draw
 li v1,101
 lbu v0,1(s0)
 addiu s1,s0,2
 beq v0,zr,finish
 nop
 bne v0,v1,next
 move s0,s1
 lui s0,hi(0x80073e68)
 addiu s0,s0,lo(0x80073e68)
 j next
 li s2,13
draw: sltiu v0,s5,128
 beq v0,zr,sjis
 addiu t0,s5,-32
 sltiu v0,t0,91
 bne v0,zr,a1
 addiu s0,s0,1
 move t0,zr
a1: lui t1,hi(WIDTHS)
 addiu t1,t1,lo(WIDTHS)
 lui t2,hi(FONT)
 addiu t2,t2,lo(FONT)
a2: lbu s5,0(t1)
 addiu t1,t1,1
 beq t0,zr,a3
 srl v0,s5,7
 beq v0,zr,a4
 addiu t2,t2,ROWS
 addiu t2,t2,ROWS
a4: j a2
 addiu t0,t0,-1
a3: andi s5,s5,127
 subu t3,zr,v0
 li t7,ROWS
 li t5,1
 li t4,ROWS
 j blit
 addiu t6,s6,TOP4
sjis: jal krom
 move a0,s0
 addiu s0,s0,2
 li t3,-1
 beq v0,t3,adv
 li s5,16
 move t2,v0
 li t7,1
 li t5,2
 li t4,15
 move t6,s6
blit: addu t0,t2,t7
 lbu t0,0(t0)
 lbu v1,0(t2)
 and t0,t0,t3
 sll v1,v1,8
 or v1,v1,t0
 sll v1,v1,16
 srlv v1,v1,s3
 lw t0,0(t6)
 addu t2,t2,t5
 or t0,t0,v1
 sw t0,0(t6)
 addiu t4,t4,-1
 bne t4,zr,blit
 addiu t6,t6,4
adv: addu s3,s3,s5
 sltiu v0,s3,16
 bne v0,zr,next
 nop
 jal flush
 addiu s3,s3,-16
 j next
 nop
'''
def build():
    """-> bytes for START..END"""
    g=glyphs();w=bytearray();f=bytearray()
    for c in CH:
        adv,rows=g[c];wide=any(r&255 for r in rows)
        w.append(adv|wide<<7);f+=bytes(r>>8 for r in rows)
        if wide:f+=bytes(r&255 for r in rows)
    out=bytearray(END-START)
    a,lab=asm(FRONT,START);wid=START+len(a);front=a+bytes(w)
    assert len(front)<=GLYPH-START,('front',len(front))
    sym={**lab,'WIDTHS':wid,'FONT':GLYPH,'ROWS':ROWS,'TOP4':TOP*4}
    m,lab2=asm(MAIN,GLYPH,sym);font=GLYPH+len(m)
    m,lab2=asm(MAIN,GLYPH,{**sym,'FONT':font})
    assert font+len(f)<=END,('main+font',font+len(f)-END)
    for ad,d in((START,front),(GLYPH,m),(font,f)): out[ad-START:ad-START+len(d)]=d
    print('front',len(front),'of',GLYPH-START,'| main+font',len(m)+len(f),'of',END-GLYPH)
    return bytes(out),{**lab2,'WIDTHS':wid,'FONT':font}
def patch(exe):
    """exe = whole SLPM file -> patched copy, same size"""
    import struct
    e=bytearray(exe);off=lambda a:a-0x80010000+0x800
    new,lab=build();e[off(START):off(END)]=new;n=0
    for a in range(0x80010000,0x80062000,4):
        if START<=a<END: continue
        x=struct.unpack_from('<I',e,off(a))[0]
        if x==3<<26|(LINE>>2&0x3ffffff): struct.pack_into('<I',e,off(a),3<<26|(lab['line']>>2&0x3ffffff));n+=1
    print('line callers moved:',n);assert n==18 and len(e)==len(exe)
    return bytes(e),lab
if __name__=='__main__': build()
