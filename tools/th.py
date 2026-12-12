import sys; sys.path.insert(0,'/home/claude/txh/tools')
import tmsemu
from PIL import Image
B='/home/claude/txh/build/'
class Game:
    def __init__(s):
        rom=open(B+'TexasHangman8.bin','rb').read()
        s.m=tmsemu.Machine(rom,4); s.m.pc=0x7F80; s.m.wp=0x83E0
        s.shots=[]
    def word(s): return bytes(s.m.ram[0x2130:0x2138]).split(b'\0')[0].decode()
    def go(s,n): s.m.run(max_instr=600_000_000, until_frame=s.m.frame+n)
    def key(s,k,wait=10): s.m.press(k,hold=3); s.go(wait)
    def shot(s,tag=''):
        s.m.screenshot(B+'_tmp.png',1); s.shots.append((Image.open(B+'_tmp.png').convert('RGB').copy(),tag,s.m.frame))
    def sheet(s,name,cols=4,crop=None,scale=0.75):
        ims=[]
        for im,t,f in s.shots:
            im=im.copy()
            if crop: im=im.crop(crop)
            w,h=im.size; im=im.resize((int(w*scale*2),int(h*scale*2)))
            ims.append(im)
        w,h=ims[0].size; rows=(len(ims)+cols-1)//cols
        sh=Image.new('RGB',(w*cols,h*rows))
        for i,im in enumerate(ims): sh.paste(im,((i%cols)*w,(i//cols)*h))
        sh.save(B+name); s.shots=[]
