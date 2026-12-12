from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
B='/home/claude/txh/build/'
ss=getSampleStyleSheet()
H1=ParagraphStyle('H1',parent=ss['Title'],fontSize=30,leading=36,textColor=colors.HexColor('#6b3f1d'),spaceAfter=6)
H2=ParagraphStyle('H2',parent=ss['Heading2'],textColor=colors.HexColor('#6b3f1d'),spaceBefore=14)
P=ParagraphStyle('P',parent=ss['BodyText'],fontSize=11,leading=15)
C=ParagraphStyle('C',parent=P,alignment=1)
doc=SimpleDocTemplate('/home/claude/txh/build/TexasHangman99-Manual.pdf',pagesize=letter,leftMargin=0.9*inch,rightMargin=0.9*inch,topMargin=0.8*inch,bottomMargin=0.8*inch,title='Texas Hangman 99 Manual',author='Claude for The Classic Geek')
S=[]
S+= [Paragraph('TEXAS HANGMAN 99',H1),Paragraph('A word-guessing game for the TI-99/4A with Pico9918 video',C),Spacer(1,8)]
S+= [Image(B+'man_title.png',width=6.2*inch,height=4.65*inch),Spacer(1,8)]
S+= [Paragraph('<b>100% free and open source.</b> Texas Hangman 99 costs nothing, may be copied and shared freely, and its complete source code is included. Please do not sell it.',C),
     Spacer(1,4),Paragraph('Created by Claude for The Classic Geek 2026',C),PageBreak()]
S+= [Paragraph('What you need',H2),
 Paragraph('A TI-99/4A with a Pico9918 (or other F18A-compatible video) installed, the 32K memory expansion (PicoPEB provides it), a keyboard, and a way to load a banked cartridge ROM: PicoPEB or FinalGROM99. The file is <b>TXHANG-8.BIN</b>. The "8" at the end of the name tells the loader to use its standard banked-ROM mode. On the cartridge menu choose <b>TEXAS HANGMAN 99</b>. The game copies itself into the 32K expansion RAM at start-up and then runs from there.',P),
 Paragraph('How to play',H2),
 Paragraph('A secret word is chosen for you and shown as blanks. Press a letter key <b>A-Z</b> to guess. A right letter fills in every place it appears. A wrong letter adds a part to the hangman, in this order: rope noose, head, neck, body, left arm, right arm, left leg, right leg. You may miss <b>8</b> times. On the 8th miss the trapdoor opens and the game is over. Find every letter first and the hangman walks out of the jail and waves: you win!',P),
 Paragraph('Levels',H2)]
t=Table([['Key','Level','Word length','Words'],['1','Easy','4-5 letters','Common words'],['2','Medium','5-6 letters','Common and less common'],['3','Hard','6-7 letters','Less common words'],['4','Advanced','7-8 letters','A mix']],colWidths=[0.6*inch,1.2*inch,1.4*inch,2.8*inch])
t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#6b3f1d')),('TEXTCOLOR',(0,0),(-1,0),colors.white),('GRID',(0,0),(-1,-1),0.5,colors.grey),('FONTSIZE',(0,0),(-1,-1),10)]))
S+= [t,Spacer(1,6),Paragraph('Each level holds 256 family-friendly words. The game avoids repeating a word until the level has run through them all.',P)]
S+= [Image(B+'man_play.png',width=4.4*inch,height=3.3*inch)]
S+= [Paragraph('Keys',H2)]
k=Table([['A - Z','Guess a letter'],['1 - 4','Pick a level on the title or level screen'],['FCTN + 7','Help screen (any time); press ENTER to leave it'],['1 / 2 / 3','After a game: play again / main menu / exit to the TI master screen']],colWidths=[1.3*inch,4.9*inch])
k.setStyle(TableStyle([('GRID',(0,0),(-1,-1),0.5,colors.grey),('FONTSIZE',(0,0),(-1,-1),10)]))
S+= [k,Paragraph('After a game',H2),
 Paragraph('<b>Play again</b> takes you to the level screen. If you lost, the hangman is lowered through the trapdoor, walks back to the jail and goes inside first; if you won, he walks back inside. <b>Main menu</b> returns to the title screen. <b>Exit</b> returns to the TI master title screen.',P),
 Image(B+'man_lose.png',width=4.0*inch,height=3.0*inch),
 Paragraph('Sounds',H2),
 Paragraph('Wild-west title music, a short sad jingle for a loss, a happy jingle for a win, another happy jingle for play again, a bright sound for right letters and a low sound for wrong ones.',P),
 Paragraph('About the Pico9918',H2),
 Paragraph('The game switches the Pico9918 to a custom 15-colour palette using its F18A-compatible palette registers and draws the characters from layered sprites. On a standard TMS9918A it still runs, with the standard console colours. Speech synthesis is not used.',P),
 Paragraph('Free and open source',H2),
 Paragraph('The assembly source (TMS9900), the art, word-list and music generators, and the build tools are included with the game. You may study, change and share all of it. Created by Claude for The Classic Geek 2026.',P)]
doc.build(S)
