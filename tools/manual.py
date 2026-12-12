import re
from reportlab.lib.pagesizes import letter
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Image,
    Table, TableStyle, PageBreak, NextPageTemplate, KeepTogether)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
B='/home/claude/txh/build/'
OUT=B+'TexasHangman99-Manual.pdf'
BROWN=colors.HexColor('#5a3414'); DARK=colors.HexColor('#3b2210'); GOLD=colors.HexColor('#d9a83a')
CREAM=colors.HexColor('#fbf3e0'); SKY=colors.HexColor('#2a6fa8')
W,Hh=letter
ss=getSampleStyleSheet()
H1=ParagraphStyle('H1',parent=ss['Heading1'],fontSize=19,leading=23,textColor=BROWN,spaceBefore=6,spaceAfter=8)
H2=ParagraphStyle('H2',parent=ss['Heading2'],fontSize=12.5,textColor=SKY,spaceBefore=8,spaceAfter=3)
P=ParagraphStyle('P',parent=ss['BodyText'],fontSize=10.5,leading=14.5,spaceAfter=6)
BL=ParagraphStyle('BL',parent=P,leftIndent=16,bulletIndent=4,spaceAfter=3)
CAP=ParagraphStyle('CAP',parent=P,fontSize=9,leading=12,alignment=1,textColor=colors.HexColor('#555555'),spaceAfter=10)
TC=ParagraphStyle('TC',parent=P,fontSize=9.5,leading=12.5,spaceAfter=0)
TH=ParagraphStyle('TH',parent=TC,textColor=DARK,fontName='Helvetica-Bold')
CT=ParagraphStyle('CT',parent=P,alignment=1,textColor=colors.white,fontSize=13)
def p(t): return Paragraph(t,P)
def bl(items): return [Paragraph(i,BL,bulletText='•') for i in items]
def tbl(rows,widths):
    d=[[Paragraph(c,TH if r==0 else TC) for c in row] for r,row in enumerate(rows)]
    t=Table(d,colWidths=[w*inch for w in widths],repeatRows=1)
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),GOLD),('GRID',(0,0),(-1,-1),0.5,colors.HexColor('#b9a27a')),
      ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,CREAM]),('VALIGN',(0,0),(-1,-1),'TOP'),
      ('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)]))
    return [t,Spacer(1,8)]
def shot(name,cap,w=4.4):
    return [KeepTogether([Image(B+'sc_%s.png'%name,width=w*inch,height=w*0.75*inch),Paragraph(cap,CAP)])]
def callout(text):
    t=Table([[Paragraph(text,P)]],colWidths=[6.5*inch])
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),CREAM),('BOX',(0,0),(-1,-1),1.2,GOLD),
      ('LEFTPADDING',(0,0),(-1,-1),10),('RIGHTPADDING',(0,0),(-1,-1),10),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),2)]))
    return [t,Spacer(1,8)]

def cover(c,d):
    c.saveState(); c.setFillColor(DARK); c.rect(0,0,W,Hh,fill=1,stroke=0)
    c.setFillColor(GOLD); c.rect(0,Hh-0.5*inch,W,0.5*inch,fill=1,stroke=0); c.rect(0,0,W,0.5*inch,fill=1,stroke=0)
    c.setFillColor(DARK); c.setFont('Helvetica-Bold',11)
    c.drawCentredString(W/2,Hh-0.32*inch,'FOR THE TI-99/4A  •  PICO9918  •  PICOPEB / FINALGROM99')
    c.drawCentredString(W/2,0.2*inch,'100% FREE AND OPEN SOURCE')
    c.setFillColor(colors.white); c.setFont('Helvetica-Bold',40); c.drawCentredString(W/2,Hh-1.7*inch,'TEXAS HANGMAN 99')
    c.setFillColor(GOLD); c.setFont('Helvetica',16); c.drawCentredString(W/2,Hh-2.1*inch,'A family-friendly word game of the Old West')
    iw=6.0*inch; ih=iw*0.75; x=(W-iw)/2; y=Hh-2.5*inch-ih
    c.setFillColor(GOLD); c.rect(x-6,y-6,iw+12,ih+12,fill=1,stroke=0)
    c.drawImage(B+'sc_title.png',x,y,iw,ih)
    c.setFillColor(colors.white); c.setFont('Helvetica-Bold',18); c.drawCentredString(W/2,y-0.6*inch,'USER MANUAL')
    c.setFont('Helvetica',12); c.drawCentredString(W/2,y-0.95*inch,'Four levels  •  1,024 words  •  Animated gallows, jail and audience')
    c.setFillColor(GOLD); c.setFont('Helvetica-Oblique',12); c.drawCentredString(W/2,0.85*inch,'Created by Claude for The Classic Geek 2026')
    c.restoreState()
def body(c,d):
    c.saveState(); c.setFillColor(BROWN); c.rect(0,Hh-0.55*inch,W,0.55*inch,fill=1,stroke=0)
    c.setFillColor(GOLD); c.rect(0,Hh-0.58*inch,W,0.03*inch,fill=1,stroke=0)
    c.setFillColor(colors.white); c.setFont('Helvetica-Bold',11)
    c.drawString(0.8*inch,Hh-0.35*inch,'TEXAS HANGMAN 99  |  User Manual')
    c.setFillColor(colors.HexColor('#555555')); c.setFont('Helvetica',9)
    c.drawCentredString(W/2,0.45*inch,'Page %d'%(d.page-1))
    c.restoreState()

class Doc(BaseDocTemplate):
    def __init__(s,*a,**k):
        BaseDocTemplate.__init__(s,*a,**k); s.toc={}
    def afterFlowable(s,f):
        if isinstance(f,Paragraph) and f.style.name=='H1':
            s.toc[re.sub(r'^\d+\. ','',f.getPlainText())]=s.page-1

SECS=['Introduction','What You Need','Files and Loading','Starting a Game','The Game Screen','How to Play',
 'Controls','Words and Levels','Help, Quit and Exit','Sound','Tested On','Troubleshooting','Credits and License']

def story(toc):
    S=[NextPageTemplate('body'),PageBreak()]
    S+=[Paragraph('Contents',H1)]
    rows=[['#','Section','Page']]+[[str(i+1),n,str(toc.get(n,''))] for i,n in enumerate(SECS)]
    S+=tbl(rows,[0.5,5.0,1.0])
    S+=callout('<b>Freeware.</b> Texas Hangman 99 is 100% free and open source. It may be copied and shared freely, and the complete source code is included in the package. Please do not sell it.')
    S+=[PageBreak()]
    n=[0]
    def sec(t):
        n[0]+=1; return Paragraph(t,H1)
    S+=[Paragraph('1. Introduction',H1) ]
    S[-1]=Paragraph('1. Introduction',H1)
    S+=[p('Texas Hangman 99 is the classic word-guessing game set in a small Old West town. A hangman sits in the jail beside the gallows. You guess the secret word one letter at a time. Every wrong guess adds a part to the hangman, and after <b>8</b> misses the trapdoor opens. Find every letter first and he walks free.'),
        p('The game has four difficulty levels, 256 family-friendly words in each level, a title screen with a swinging noose, drifting clouds, an audience of silhouettes, music and sound effects, and a built-in help screen. It runs from a single banked cartridge image, <b>TexasHangman8.bin</b>.'),
        p('It was written for a TI-99/4A fitted with a Pico9918 video card (F18A compatible), and uses its custom colour palette to get a more detailed picture than the stock console can show.')]
    S+=shot('start','The game screen at the start of a round (Medium level).')
    S+=[Paragraph('2. What You Need',H1)]
    S+=tbl([['Item','Requirement'],
      ['Computer','TI-99/4A console'],
      ['Video','<b>Pico9918</b> (or another F18A-compatible VDP) recommended. The game programs a custom palette through the F18A palette registers. On a standard TMS9918A the game still loads and plays, but the colours look different because the custom palette is not available (tested in the JS99\'er emulator only, not on real hardware).'],
      ['Memory','<b>32K memory expansion required.</b> The game copies itself into expansion RAM at start-up. A PicoPEB provides this.'],
      ['Loader','A device that can load a banked 32KB cartridge image, such as a <b>PicoPEB</b>, <b>FinalGROM99</b>, or an emulator that supports banked cartridges (for example JS99\'er).'],
      ['Input','The console keyboard. No joystick is needed.'],
      ['Sound','The standard TI sound chip. Speech synthesis is not used.']],[1.2,5.3])
    S+=[Paragraph('3. Files and Loading',H1)]
    S+=tbl([['File','What it is'],
      ['TexasHangman8.bin','The game: a 32KB banked cartridge image'],
      ['TexasHangman99-Manual.pdf','This manual'],
      ['README.txt','Short summary and build notes'],
      ['src/','TMS9900 assembly source code'],
      ['tools/','Python art, word, music and build tools']],[2.4,4.1])
    S+=bl(['Copy <b>TexasHangman8.bin</b> to your loader (SD card or device storage). Keep the <b>8</b> at the end of the file name: it tells the loader the image uses the standard banked-ROM layout.',
           'On the TI-99/4A, select the cartridge from the loader menu. It appears as <b>TexasHangman8</b>.',
           'From the TI master title screen choose the game from the cartridge list (press any key, then the number shown).',
           'The game takes a moment to copy itself into expansion RAM, then the title screen appears.'])
    S+=[Spacer(1,6),Paragraph('4. Starting a Game',H1)]
    S+=[p('The title screen shows the game logo and the level list. Press a number key:')]
    S+=tbl([['Key','Choice','Word length'],['1','Easy','4-5 letters'],['2','Medium','5-6 letters'],['3','Hard','6-7 letters'],['4','Advanced','7-8 letters'],['5','Exit Game','Returns to the TI master title screen']],[0.7,2.0,3.8])
    S+=[p('After you choose a level the hangman walks from the gallows into the jail and the round begins. Press <b>FCTN+7</b> at any time for help.')]
    S+=shot('title','The title screen. The noose swings while you choose.')
    S+=[Paragraph('5. The Game Screen',H1)]
    S+=[p('The wild-west scene fills the left of the screen and the game panel is on the right.')]
    S+=tbl([['Area','What it shows'],
      ['Word blanks','One dash per letter. Correct letters fill in everywhere they appear.'],
      ['NOT IN WORD','The wrong letters you have guessed so far.'],
      ['Alphabet','White letters are available; letters you have used are dimmed. Correct guesses show green, wrong guesses show red.'],
      ['GUESSES LEFT','Starts at 8 and counts down with each miss.'],
      ['Gallows and jail','The hangman, the trapdoor and the jail. Clouds drift across the sky and a crowd of silhouettes watches from the bottom of the screen.']],[1.5,5.0])
    S+=shot('play','Mid-game: three right letters and three misses, the hangman is taking shape on the gallows.')
    S+=[Paragraph('6. How to Play',H1)]
    S+=[p('Press a letter key <b>A-Z</b> to guess. A right letter is filled in everywhere it appears. A wrong letter adds a part to the hangman, in this order:')]
    S+=tbl([['Miss','Part added','Miss','Part added'],['1','Rope noose','5','Left arm'],['2','Head','6','Right arm'],['3','Neck','7','Left leg'],['4','Body','8','Right leg']],[0.7,2.5,0.7,2.6])
    S+=[Paragraph('Winning',H2),p('Find every letter before the 8th miss. The hangman walks out of the jail and waves, and a happy jingle plays.')]
    S+=shot('win','You win! The hangman is free and waving.')
    S+=[Paragraph('Losing',H2),p('On the 8th miss the trapdoor opens and a sad jingle plays. The hangman stays in the noose and the answer is shown until you decide what to do next. If you choose <b>Play Again</b>, he is lowered through the trapdoor and walks back into the jail. If you choose <b>Main Menu</b> or <b>Exit</b>, he is lowered and walks off the left side of the screen before the game moves on.')]
    S+=shot('lose','You lose. The secret word is revealed.')
    S+=[Paragraph('After a Game',H2)]
    S+=tbl([['Key','Choice'],['1','Play Again: go to the level screen (it also offers 5, Main Menu)'],['2','Main Menu: return to the title screen (after a loss, the hangman walks off first)'],['3','Exit: return to the TI master title screen (after a loss, the hangman walks off first)']],[0.7,5.8])
    S+=shot('sel','Choosing a level to play again. Option 5 returns to the main menu.')
    S+=[Paragraph('7. Controls',H1)]
    S+=tbl([['Key','Action'],['A - Z','Guess a letter'],['1 - 4','Choose a level'],['5','Exit Game (title screen) or Main Menu (level screen after a game)'],
      ['1 / 2 / 3','After a game: Play Again / Main Menu / Exit'],['FCTN + 7','Help screen'],['ENTER','Leave the help screen']],[1.4,5.1])
    S+=[Paragraph('8. Words and Levels',H1)]
    S+=tbl([['Level','Word length','Words'],['Easy','4-5 letters','256'],['Medium','5-6 letters','256'],['Hard','6-7 letters','256'],['Advanced','7-8 letters','256']],[1.6,2.0,2.9])
    S+=[p('Every word is family-friendly. Within a play session the game does not repeat a word in a level until all 256 have been used. The word lists are plain text in <b>tools/words.py</b> and can be edited and rebuilt.')]
    S+=[Paragraph('9. Help, Quit and Exit',H1)]
    S+=shot('help','The help screen, opened with FCTN+7.')
    S+=bl(['<b>FCTN+7</b> opens the help screen. <b>ENTER</b> returns to the game.',
           'To leave the game, choose <b>Exit Game</b> on the title screen or <b>3 Exit</b> after a game.',
           'Choosing Exit Game from the title screen sends the hangman walking off the left side of the screen before the game exits.',
           'On exit the game restores the standard video palette and returns to the TI master title screen.'])
    S+=[Paragraph('10. Sound',H1)]
    S+=tbl([['Moment','Sound'],['Title and menu','Wild-west title music'],['Right letter','Bright blip'],['Wrong letter','Low buzz'],['Win','Happy jingle'],['Lose','Sad jingle as the trapdoor drops'],['Play again','Short cheerful jingle']],[2.0,4.5])
    S+=[Paragraph('11. Tested On',H1)]
    S+=[p('The game was developed and tested in a custom TMS9900 / TMS9918A / F18A emulator written for this project, and then checked by The Classic Geek on a real TI-99/4A with a Pico9918 and a PicoPEB, where the display, colours, keyboard, sound and clean exit back to the master title screen were confirmed, and in the JS99\'er web emulator as listed below.')]
    S+=tbl([['Platform','Status'],['TI-99/4A + Pico9918 + PicoPEB (32K RAM)','Tested, working'],['JS99\'er emulator (js99er.visrealm.au), Pico9918 core: all Pico9918 and V9938 modes','Tested, working'],['JS99\'er emulator, F18A mode: Pico9918 core and JS99\'er core','Tested, working'],['Project emulator (used during development)','Tested, working'],['JS99\'er emulator, standard TMS9918A video','Loads and plays; colours look different'],['Standard TMS9918A video on real hardware','Not tested'],['Other loaders and emulators','Not tested']],[4.6,1.9])
    S+=[Paragraph('12. Troubleshooting',H1)]
    S+=tbl([['Problem','What to try'],
      ['Game does not start or the screen is blank','Check that the 32K expansion is enabled and the file name still ends in 8 (TexasHangman8.bin).'],
      ['Colours look different from the screenshots','The game was made for the Pico9918 / F18A custom palette. On a standard TMS9918A it plays, but with the console colours. On a Pico9918, check that its firmware is current.'],
      ['Keys do nothing','If the help screen is showing, press ENTER to leave it. Otherwise check the keyboard connection.'],
      ['Screen palette looks odd after exiting','Reset the console or reload the cartridge.'],
      ['No sound','Check the TV or monitor audio connection.']],[2.4,4.1])
    S+=[Paragraph('13. Credits and License',H1)]
    S+=[p('<b>Texas Hangman 99</b> was created by Claude for The Classic Geek, 2026, as a fan project in the tradition of the classic hangman word game.'),
        p('It is 100% free and open source. You may copy, study, change and share it. Please do not sell it, and if you share a modified version please credit the original authors.'),
        p('Thanks to the TI-99/4A community, and to the makers of the Pico9918, the PicoPEB and FinalGROM99 for keeping the 99/4A alive.')]
    S+=callout('<b>Created by Claude for The Classic Geek 2026</b>')
    return S

def make(toc):
    d=Doc(OUT,pagesize=letter,title='Texas Hangman 99 Manual',author='Claude for The Classic Geek')
    d.addPageTemplates([PageTemplate('cover',[Frame(0,0,W,Hh)],onPage=cover),
      PageTemplate('body',[Frame(0.8*inch,0.75*inch,W-1.6*inch,Hh-1.6*inch)],onPage=body)])
    d.build(story(toc)); return d.toc
t=make({}); t=make(t); make(t)
print(t)
