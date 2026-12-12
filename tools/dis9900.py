"""Tiny TMS9900 disassembler (for inspecting ROMs)."""
F1={0x4:'SZC',0x5:'SZCB',0x6:'S',0x7:'SB',0x8:'C',0x9:'CB',0xA:'A',0xB:'AB',0xC:'MOV',0xD:'MOVB',0xE:'SOC',0xF:'SOCB'}
J={0x10:'JMP',0x11:'JLT',0x12:'JLE',0x13:'JEQ',0x14:'JHE',0x15:'JGT',0x16:'JNE',0x17:'JNC',0x18:'JOC',0x19:'JNO',0x1A:'JL',0x1B:'JH',0x1C:'JOP',0x1D:'SBO',0x1E:'SBZ',0x1F:'TB'}
F3={0x8:'COC',0x9:'CZC',0xA:'XOR',0xB:'XOP',0xE:'MPY',0xF:'DIV'}
SH={8:'SRA',9:'SRL',0xA:'SLA',0xB:'SRC'}
F6={0x10:'BLWP',0x11:'B',0x12:'X',0x13:'CLR',0x14:'NEG',0x15:'INV',0x16:'INC',0x17:'INCT',0x18:'DEC',0x19:'DECT',0x1A:'BL',0x1B:'SWPB',0x1C:'SETO',0x1D:'ABS'}
F8={0x10:'LI',0x11:'AI',0x12:'ANDI',0x13:'ORI',0x14:'CI'}
def gen(t,r,rd,pc):
    if t==0: return 'R%d'%r,pc
    if t==1: return '*R%d'%r,pc
    if t==3: return '*R%d+'%r,pc
    w=rd(pc); pc+=2
    return ('@>%04X'%w if r==0 else '@>%04X(R%d)'%(w,r)),pc
def dis(rd,pc):
    w=rd(pc); pc+=2; op=w>>12
    if op>=4:
        s,pc=gen((w>>4)&3,w&15,rd,pc); d,pc=gen((w>>10)&3,(w>>6)&15,rd,pc)
        return F1[op]+' '+s+','+d,pc
    h=w>>8
    if 0x10<=h<=0x1F:
        disp=w&0xFF; disp-=256 if disp>127 else 0
        if h>=0x1D: return '%s %d'%(J[h],disp),pc
        return '%s >%04X'%(J[h],(pc+disp*2)&0xFFFF),pc
    if op in (2,3):
        sub=(w>>10)&15
        if op==2 or sub>=0xE or True:
            n=(w>>10)&0xF
            if w&0xF000==0x3000 and (w>>10)&3==0: # LDCR/STCR
                s,pc=gen((w>>4)&3,w&15,rd,pc)
                return ('LDCR' if (w>>10)&0xF==0xC else 'STCR')+' '+s+',%d'%((w>>6)&15),pc
            if w&0xF800==0x3000 or w&0xFC00 in(0x3000,0x3400):
                s,pc=gen((w>>4)&3,w&15,rd,pc)
                return ('LDCR' if w&0xFC00==0x3000 else 'STCR')+' '+s+',%d'%((w>>6)&15),pc
            if n in F3:
                s,pc=gen((w>>4)&3,w&15,rd,pc)
                return F3[n]+' '+s+',%d'%((w>>6)&15),pc
    if op==0:
        if 0x0800<=w<0x0C00:
            return '%s R%d,%d'%(SH[(w>>8)&15],w&15,(w>>4)&15),pc
        k=w>>6
        if 0x10<=k<=0x1D:
            s,pc=gen((w>>4)&3,w&15,rd,pc); return F6[k]+' '+s,pc
        k=w>>5
        if k in F8:
            i=rd(pc); pc+=2; return '%s R%d,>%04X'%(F8[k],w&15,i),pc
        if k in (0x15,0x16): return ('STWP' if k==0x15 else 'STST')+' R%d'%(w&15),pc
        if k in (0x17,0x18):
            i=rd(pc); pc+=2; return ('LWPI' if k==0x17 else 'LIMI')+' >%04X'%i,pc
        names={0x340:'IDLE',0x360:'RSET',0x380:'RTWP',0x3A0:'CKON',0x3C0:'CKOF',0x3E0:'LREX'}
        if (w&0xFFE0) in names: return names[w&0xFFE0],pc
    return 'DATA >%04X'%w,pc
if __name__=='__main__':
    import sys
    d=open(sys.argv[1],'rb').read(); base=int(sys.argv[2],16); start=int(sys.argv[3],16); n=int(sys.argv[4])
    boff=int(sys.argv[5],16) if len(sys.argv)>5 else 0
    rd=lambda a:(d[boff+a-base]<<8)|d[boff+a-base+1]
    pc=start
    for _ in range(n):
        s,np=dis(rd,pc); print('%04X  %s  %s'%(pc,' '.join('%04X'%rd(a) for a in range(pc,np,2)),s)); pc=np
