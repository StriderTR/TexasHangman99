import sys
sys.path.insert(0,'/home/claude/txh/tools')
import mkart, tmsemu
from PIL import Image
def palrgb(i, custom=True):
    if custom:
        w=mkart.CUSTOM_PAL[i]; return (((w>>8)&15)*17,((w>>4)&15)*17,(w&15)*17)
    return tmsemu.TI_PALETTE[i]
def render(base, sprites, custom=True):
    flat=[]
    for i in range(16): flat+=list(palrgb(i,custom))
    im=base.copy(); im.putpalette(flat+[0]*(768-len(flat))); rgb=im.convert('RGB'); px=rgb.load()
    for (spimg,x,y) in sprites:
        sp=spimg.load()
        for yy in range(spimg.size[1]):
            for xx in range(spimg.size[0]):
                v=sp[xx,yy]
                if v and 0<=x+xx<256 and 0<=y+yy<192: px[x+xx,y+yy]=palrgb(v,custom)
    return rgb
if __name__=='__main__':
    base=mkart.new_scene()
    sprites=[(mkart.hanged_stage(8),160,60),(mkart.walker_frame('front'),204,106),(mkart.walker_frame('r1'),140,106),(mkart.walker_frame('wave1'),176,106)]
    render(base,sprites).resize((768,576),Image.NEAREST).save('/home/claude/txh/build/preview_custom.png')
    # sprite sheet
    sheet=Image.new('RGB',(16*15+20,100),(110,190,240))
    frames=[mkart.hanged_stage(k) for k in range(1,9)]+[mkart.walker_frame(n) for n in ['front','r1','r2','l1','l2','wave1','wave2']]
    b=Image.new('P',(16*15+20,48),7)
    sprites=[(f,i*17+2,0) for i,f in enumerate(frames)]
    render(b,sprites).resize((4*(16*15+20),4*48),Image.NEAREST).save('/home/claude/txh/build/sprites.png')
