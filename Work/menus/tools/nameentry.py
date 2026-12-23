"""nameentry.py: English name entry. patch(exe) -> exe, run after textpatch and exetext.
Names are kept as one byte per letter: 6 letters each in the same 6-byte fields (80070678 surname, 80070670 given name), so saves keep their layout.
Left panel = capitals, digits, marks; right panel = small letters. Choosing a letter on the left jumps to the right panel; a finished name jumps back.
New code sits in 80024ff4-800255ec, the old kanji candidate code, which is no longer used."""
import struct,sys,os
H=os.path.dirname(os.path.abspath(__file__));R=H+'/../../..';sys.path[:0]=[R+'/Work/tools']
import textpatch
from mips import asm
B=0x80010000;F0,F1=0x80024ff4,0x800255ec;CELL=10;NAMEW=176
PROMPT=["What's your surname? ","Your first name?","All right?"];LABEL='Name: '
W=lambda s:''.join('　' if c==' ' else {'-':'－',"'":'’','.':'．'}.get(c,chr(ord(c)+0xfee0)) for c in s)
LEFT=['ABCDEFGHIJ','KLMNOPQRST',"UVWXYZ - '",'0123456789',".!?&,- ' ."]
RIGHT=['abcdefghi','jklmnopqr',"stuvwxyz'",'-.       ']+[' '*9]*2
MARK="-'.,!?&"
CODE='''
glyph: lb v0,0(a0)
 lbu t0,0(a0)
 bgez v0,nar
 lbu t9,1(a0)
 j 0x80015e48
 nop
nar: lui t8,hi(ST)
 addiu t8,t8,lo(ST)
 bne s4,zr,n1
 li t1,17
 move t2,t8
n0: sw zr,0(t2)
 addiu t1,t1,-1
 bne t1,zr,n0
 addiu t2,t2,4
n1: addiu t0,t0,-32
 lui t1,hi(WIDTHS)
 addiu t1,t1,lo(WIDTHS)
 lui t2,hi(FONT)
 addiu t2,t2,lo(FONT)
n2: lbu t3,0(t1)
 addiu t1,t1,1
 beq t0,zr,n4
 srl v0,t3,7
 beq v0,zr,n3
 addiu t2,t2,13
 addiu t2,t2,13
n3: j n2
 addiu t0,t0,-1
n4: andi t3,t3,127
 subu t7,zr,v0
 li t0,2
 bne t9,t0,n5
 move t9,zr
 li t0,CELL
 subu t9,t0,t3
 bgez t9,n6
 sra t9,t9,1
 move t9,zr
n6: move t3,t0
n5: lw t0,64(t8)
 li t4,13
 addu t9,t9,t0
 addu t3,t3,t0
 addiu t5,t8,8
n7: lbu v0,0(t2)
 lbu v1,13(t2)
 sll v0,v0,8
 and v1,v1,t7
 or v0,v0,v1
 sll v0,v0,16
 srlv v0,v0,t9
 lw v1,0(t5)
 addiu t2,t2,1
 or v0,v0,v1
 sw v0,0(t5)
 addiu t4,t4,-1
 bne t4,zr,n7
 addiu t5,t5,4
 andi t0,t3,3
 sw t0,64(t8)
 subu t3,t3,t0
 sw t3,20(s2)
 li t4,16
n8: lw t6,0(t8)
 li t9,2
 sllv v0,t6,t3
 sw v0,0(t8)
 srl v1,t6,16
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
 addiu t9,t9,-1
 bne t9,zr,e1
 addiu a1,a1,4
 addiu t4,t4,-1
 bne t4,zr,n8
 addiu t8,t8,4
 jr ra
 nop
; full-width letter a0 a1 -> ASCII in v0, 0 if none
asc: li v0,0x82
 bne a0,v0,p0
 sltiu v0,a1,0x81
 bne v0,zr,p1
 addiu v0,a1,-31
 addiu v0,a1,-32
p1: jr ra
 nop
p0: lui v1,hi(PUN)
 addiu v1,v1,lo(PUN)
p2: lbu v0,0(v1)
 nop
 beq v0,zr,p1
 nop
 bne v0,a1,p2
 addiu v1,v1,2
 lbu v0,-1(v1)
 jr ra
 nop
; a0 = show the letter under the cursor (a1 a2) or the dash
comp: addiu sp,sp,-24
 sw ra,16(sp)
 move t9,a0
 move a0,a1
 jal asc
 move a1,a2
 bne t9,zr,c0
 move t7,v0
 move t7,zr
c0: lui t0,hi(NAME)
 addiu t0,t0,lo(NAME)
 lui t1,hi(OUT2)
 addiu t1,t1,lo(OUT2)
 move t2,zr
 lw t3,2532(gp)
c1: lbu t4,0(t0)
 bne t2,t3,c2
 li t5,1
 move t4,t7
 li t5,2
c2: bne t4,zr,c3
 sltiu v0,t4,128
 li t4,95
 li v0,1
 li t5,2
c3: bne v0,zr,c4
 nop
 lbu t5,1(t0)
 addiu t0,t0,1
 addiu t2,t2,1
c4: sb t4,0(t1)
 sb t5,1(t1)
 addiu t1,t1,2
 addiu t0,t0,1
 addiu t2,t2,1
 li v0,6
 bne t2,v0,c5
 li v0,12
 li t6,32
 sb t6,0(t1)
 sb v0,1(t1)
 addiu t1,t1,2
c5: sltu v1,t2,v0
 bne v1,zr,c1
 nop
 sb zr,0(t1)
 sb zr,1(t1)
 lw ra,16(sp)
 addiu sp,sp,24
 jr ra
 nop
; add the letter at a0 -> v0: 1 more letters, 0 name full, -1 refused
add: addiu sp,sp,-24
 sw ra,16(sp)
 lbu a1,1(a0)
 lbu a0,0(a0)
 jal asc
 nop
 lw v1,2532(gp)
 beq v0,zr,abad
 slti t0,v1,12
 beq t0,zr,abad
 lui t0,hi(NAME)
 addiu t0,t0,lo(NAME)
 addu t0,t0,v1
 sb v0,0(t0)
 addiu v1,v1,1
 sw v1,2532(gp)
 sw zr,2540(gp)
 jal 0x8001ccbc
 sw zr,2544(gp)
 lw v1,2532(gp)
 li t0,6
 beq v1,t0,aend
 move v0,zr
 li t0,12
 beq v1,t0,aend
 nop
 j aend
 li v0,1
abad: jal 0x8001cd28
 nop
 li v0,-1
aend: lw ra,16(sp)
 addiu sp,sp,24
 jr ra
 nop
; O button in the left panel, in the right panel
st0: jal add
 addiu a0,sp,16
 li t0,1
 bne v0,t0,back
 nop
 j 0x80025ab4
 li s3,1
back: j 0x800265ec
 nop
st1: jal add
 addiu a0,sp,16
 beq v0,zr,s1a
 nop
 j 0x80026474
 nop
s1a: jal left
 nop
 j 0x800265ec
 nop
; cursor back to the left panel
left: lw a2,12(s1)
 lw a3,16(s1)
 move s3,zr
 slti v0,a2,5
 bne v0,zr,l1
 sw zr,2544(gp)
 addiu a2,a2,1
l1: sll t0,a2,2
 addu t0,t0,a2
 sll t0,t0,2
 addiu t0,t0,49
 sw t0,2568(gp)
 sll t0,a3,2
 addu t0,t0,a3
 sll t0,t0,2
 addiu t0,t0,103
 sw t0,2572(gp)
 lw t0,2560(gp)
 lw t1,2564(gp)
 sw t0,2576(gp)
 sw t1,2580(gp)
 li t0,16
 sw t0,2584(gp)
 sw zr,12(s2)
 sw zr,16(s2)
 sll t0,a3,1
 addu t0,t0,a3
 sll t0,t0,2
 addu t0,t0,a2
 sll t0,t0,1
 lui t1,0x8006
 addu t0,t0,t1
 lbu v0,14976(t0)
 lbu v1,14977(t0)
 sb v0,16(sp)
 jr ra
 sb v1,17(sp)
; X button
del: lw v1,2532(gp)
 lui t0,hi(NAME)
 beq v1,zr,dbad
 addiu t0,t0,lo(NAME)
 addu t0,t0,v1
d1: addiu v1,v1,-1
 addiu t0,t0,-1
 lbu v0,0(t0)
 beq v1,zr,d2
 nop
 beq v0,zr,d1
 andi v0,v1,1
 beq v0,zr,d2
 lb v0,-1(t0)
 nop
 bgez v0,d2
 nop
 sb zr,0(t0)
 addiu v1,v1,-1
 addiu t0,t0,-1
d2: sb zr,0(t0)
 j 0x8001cc4c
 sw v1,2532(gp)
dbad: j 0x8001cd28
 nop
; Exit / triangle: this name is done
fin: lw v1,2532(gp)
 sw zr,2540(gp)
 li v0,2
 sh v0,2590(gp)
 li t0,12
 bne v1,t0,f1
 slti t1,v1,6
 lw v0,1448(gp)
 nop
 addiu v0,v0,1
 j 0x8001ccbc
 sw v0,1448(gp)
f1: beq v1,zr,dbad
 li t0,6
 beq v1,t0,dbad
 nop
 beq t1,zr,f2
 li v1,12
 li v1,6
 sw v1,2532(gp)
 move t9,ra
 jal left
 nop
 move ra,t9
 j 0x8001ccbc
 nop
f2: j 0x8001ccbc
 sw v1,2532(gp)
; put prompt a0 in the title box
setp: lui t0,hi(PSTR)
 addiu t0,t0,lo(PSTR)
q0: beq a0,zr,q2
 lui t1,hi(PBUF)
q1: lbu v0,0(t0)
 addiu t0,t0,1
 bne v0,zr,q1
 nop
 j q0
 addiu a0,a0,-1
q2: addiu t1,t1,lo(PBUF)
 li t2,1
q3: lbu v0,0(t0)
 addiu t0,t0,1
 sb v0,0(t1)
 beq v0,zr,q4
 sb t2,1(t1)
 j q3
 addiu t1,t1,2
q4: jr ra
 sb zr,1(t1)
; store both names
store: lui t0,hi(NAME)
 addiu t0,t0,lo(NAME)
 lui t1,0x8007
 addiu t1,t1,0x670
 li t2,6
t1: lbu v0,0(t0)
 lbu v1,6(t0)
 sb v0,8(t1)
 sb v1,0(t1)
 addiu t0,t0,1
 addiu t2,t2,-1
 bne t2,zr,t1
 addiu t1,t1,1
 sb zr,8(t1)
 jr ra
 sb zr,0(t1)
'''
pair=lambda s,k:b''.join(bytes([ord(c),k]) for c in s)
def patch(exe):
    e=bytearray(exe);off=lambda a:a-B+0x800
    _,lab=textpatch.build();sym={'WIDTHS':lab['WIDTHS'],'FONT':lab['FONT'],'CELL':CELL,'NAME':0x8007a5f8}
    dat=['ST','OUT','OUT2','PBUF','PSTR','PUN'];code,_=asm(CODE,F0,{**sym,**{k:F0 for k in dat}})
    p=F0+len(code);D=bytearray();S={}
    def put(k,d,al=4):
        while (p+len(D))%al: D.append(0)
        S[k]=p+len(D);D.extend(d)
    put('ST',bytes(68));put('OUT',pair(LABEL,1)+bytes(26+2));S['OUT2']=S['OUT']+2*len(LABEL)
    S['PBUF']=0x80010ed8;pb=pair(PROMPT[0],1);assert 2*max(map(len,PROMPT))+2<=0x80010f0c-0x80010ed8    # room of the three Japanese prompts
    assert e[off(0x80010ed8):off(0x80010ed8)+2]=='君'.encode('cp932');e[off(0x80010ed8):off(0x80010f0a)]=pb+bytes(50-len(pb))
    put('PSTR',b''.join(x.encode()+b'\0' for x in PROMPT),1)
    put('PUN',b''.join(bytes([W(c).encode('cp932')[1],ord(c)]) for c in MARK)+b'\0',1)
    assert all(W(c).encode('cp932')[0]==0x81 for c in MARK)
    code,L=asm(CODE,F0,{**sym,**S});new=code+bytes(D);print('name entry code',len(new),'of',F1-F0);assert len(new)<=F1-F0
    e[off(F0):off(F1)]=new+bytes(F1-F0-len(new))
    def at(a,src,was=None,n=None):
        """write code at a; n = pad with nops to this many instructions; was = the instruction that must be there"""
        if was is not None: assert e[off(a):off(a)+4]==asm(was,a)[0],(hex(a),was)
        w,_=asm(src,a,{**sym,**S,**L})
        if n: assert len(w)<=4*n,(hex(a),len(w)//4);w+=bytes(4*n-len(w))
        e[off(a):off(a)+len(w)]=w
    for a in(0x80024894,0x80024940,0x800249e8,0x80024d10,0x800258d8,0x80025c24,0x80025e9c,0x80026130,0x80026594): at(a,'nop','jal 0x80024ff4')
    at(0x80025a84,'sw zr,2552(gp)','jal 0x8002532c');at(0x800258f0,'sw zr,2552(gp)','sw s2,2552(gp)')
    at(0x80026b34,'jal store','jal 0x800254f8');at(0x80019aec,'jal glyph','jal 0x80015e48')
    # set-up: text buffers, box widths, no template writes
    at(0x8002564c,'lui s1,hi(PBUF)\naddiu s1,s1,lo(PBUF)','lui s1,0x8006')
    at(0x80025680,'lui v1,hi(OUT)\naddiu s6,v1,lo(OUT)','lui v1,0x8006')
    at(0x800256b8,'sll v1,v1,3','sll v1,v1,4');at(0x8002570c,'li v1,%d'%NAMEW,'sll v1,v1,4')
    at(0x80025844,'nop',n=4);at(0x80025864,'nop',n=4);at(0x80025998,'nop',n=4);at(0x800259b8,'nop',n=4)
    assert e[off(0x80010ec8):off(0x80010ec8)+12]=='＿＿＿＿＿＿'.encode('cp932');e[off(0x80010ec8):off(0x80010ec8)+12]=bytes(12)
    at(0x80025980,'li v0,12','li v0,6')
    # buttons
    at(0x80025aac,'j st0','jal 0x8001ccbc',2)
    at(0x80025adc,'jal del\nnop\nj 0x80025b54','lw v0,2532(gp)',4)
    at(0x80025e0c,'jal del\nnop\nj 0x80025e84','lw v0,2532(gp)',4)
    at(0x800260a0,'jal del\nnop\nj 0x80026118','lw v0,2532(gp)',4)
    at(0x80025fe0,'jal fin\nnop\nj 0x800265ec','lw v0,2532(gp)',4)
    at(0x8002660c,'jal fin\nnop\nj 0x800266b8','lw v0,2532(gp)',4)
    at(0x80026250,'j st1','lw v0,2532(gp)',2)
    # spoken prompts when a name is finished
    at(0x800266c0,'slti v0,v0,6','slti v0,v0,3');at(0x800266d0,'addiu v0,v0,-3','nop')
    at(0x80026710,'slti v0,v0,12','slti v0,v0,6');at(0x80026718,'li v0,12','li v0,6')
    # title box text
    at(0x800267e4,'slti v0,v1,6','slti v0,v1,3')
    at(0x800267f0,'sw zr,1448(gp)\njal setp\nmove a0,zr\nj 0x800268f8','lui v1,0x8006',17)
    at(0x80026838,'slti v0,v1,12','slti v0,v1,6')
    at(0x80026844,'sw v0,1448(gp)\njal setp\nli a0,1\nj 0x800268f8','lui v1,0x8006',18)
    at(0x8002689c,'''nop
 jal setp
 li a0,2
 li s3,3
 li v0,224
 sw v0,2568(gp)
 li v0,206
 sw v0,2572(gp)
 lw a0,2560(gp)
 lw a1,2564(gp)
 sw s4,2584(gp)
 sw fp,1448(gp)
 sw a0,2576(gp)
 sw a1,2580(gp)''','li v0,224',23)
    at(0x800268f8,'lui a0,hi(PBUF)\naddiu a0,a0,lo(PBUF)','lui a0,0x8006')
    at(0x8002691c,'lui t7,hi(PBUF)\naddiu t7,t7,lo(PBUF)','lui t7,0x8006');at(0x80026950,'sll v1,v1,3','sll v1,v1,4')
    # name line: phase in a1 -> compose
    at(0x80026990,'slti a0,a1,26\nlbu a1,16(sp)\nlbu a2,17(sp)\njal comp\nnop\nlw v1,2540(gp)','slti a1,a1,26',45)
    # longer insert in story text
    i=lab['next'];n=0
    for a in range(i,i+0x200,4):
        if e[off(a):off(a)+4]==asm('li s2,4',0)[0]: at(a,'li s2,7');n+=1
    assert n==1
    # panels and button hints
    l='\n\n'.join(W(r[:5]+' '+r[5:]) for r in LEFT).encode('cp932');r='\n\n'.join(W(x) for x in RIGHT).encode('cp932')
    for a,s,z in((0x80063a80,l,118),(0x80063b0c,r,118)):
        assert len(s)==z,(len(s),z);assert e[off(a)+z] in(0,10);e[off(a):off(a)+z]=s
    o=off(0x80063d48);h='　　…決定　　　…戻る　\n\n　　…終了'.encode('cp932');assert e[o:o+len(h)+4]==h+bytes(4)
    k='　　…ＯＫ　　　…Ｄｅｌ\n\n　　…Ｅｎｄ'.encode('cp932');assert len(k)==len(h)+2;e[o:o+len(k)]=k
    assert len(e)==len(exe);return bytes(e)
