"""PyQuest: keyboard and mouse-friendly Pygame learning adventure."""
import asyncio
import math
import pygame
from lessons import LESSONS, check, choice_code

W,H=1040,720
INK=(29,43,65)
NAVY=(23,35,58)
WHITE=(255,255,255)
MINT=(153,234,201)
GOLD=(255,207,83)
THEMES=[(83,173,223),(54,174,143),(151,120,219),(63,166,191),(229,139,96)]

class Game:
    def __init__(self):
        pygame.init()
        self.screen=pygame.display.set_mode((W,H))
        pygame.display.set_caption("PyQuest | Learn Python through play")
        self.clock=pygame.time.Clock()
        self.fonts={s:pygame.font.Font(None,s) for s in (20,24,28,32,38,48)}
        self.mono=pygame.font.SysFont("monospace",24)
        self.level=0
        self.unlocked=0
        self.stars=set()
        self.mode="guided"
        self.hint=0
        self.source=LESSONS[0].starter
        self.cursor=len(self.source)
        self.ok=False
        self.feedback="Choose a code piece, then Run."
        self.output=[]
        self.buttons=[]
        self.running=True
        self.anim=0
    def text(self,s,x,y,size=24,color=INK,mono=False):
        self.screen.blit((self.mono if mono else self.fonts[size]).render(str(s),True,color),(x,y))
    def wrap(self,s,x,y,width,size=24,color=INK):
        line=""
        for word in s.split():
            trial=(line+" "+word).strip()
            if self.fonts[size].size(trial)[0]>width and line:
                self.text(line,x,y,size,color); y+=size
                line=word
            else: line=trial
        if line:self.text(line,x,y,size,color)
    def panel(self,x,y,w,h,c,r=18):
        pygame.draw.rect(self.screen,c,(x,y,w,h),border_radius=r)
    def button(self,label,x,y,w,h,callback,color=WHITE,enabled=True):
        rect=pygame.Rect(x,y,w,h)
        active=enabled and rect.collidepoint(pygame.mouse.get_pos())
        c=tuple(min(255,v+15) for v in color) if active else color
        self.panel(x,y,w,h,c if enabled else (205,212,220),12)
        t=self.fonts[24].render(label,True,INK)
        self.screen.blit(t,t.get_rect(center=rect.center))
        if enabled:self.buttons.append((rect,callback))
    def load(self,i):
        self.level=i; self.source=LESSONS[i].starter; self.cursor=len(self.source)
        self.hint=0; self.ok=False; self.output=[]; self.feedback="Try your code, then press Run."
    def choose(self,c):
        self.source=choice_code(self.level,c); self.cursor=len(self.source); self.ok=False; self.output=[]; self.feedback="Nice choice! Press Run to test it."
    def run_code(self):
        self.ok,self.feedback,self.output=check(self.level,self.source)
        if self.ok:
            self.stars.add(self.level)
            self.unlocked=max(self.unlocked,min(4,self.level+1))
            self.anim=90
    def toggle(self):
        self.mode="typing" if self.mode=="guided" else "guided"
        self.feedback="Type Python in the editor." if self.mode=="typing" else "Pick a code piece."
    def robot(self,x,y):
        bounce=int(math.sin(pygame.time.get_ticks()/250)*5)
        if self.anim:bounce-=int(abs(math.sin(self.anim/7))*23)
        y+=bounce
        pygame.draw.ellipse(self.screen,(41,72,99),(x-45,y+80,100,15))
        self.panel(x-32,y+13,70,62,(69,100,150),16)
        self.panel(x-46,y-40,100,64,WHITE,19)
        self.panel(x-36,y-30,80,44,NAVY,12)
        for dx in (-19,23):
            pygame.draw.circle(self.screen,MINT,(x+dx,y-9),7)
        pygame.draw.line(self.screen,WHITE,(x+4,y-40),(x+4,y-56),5)
        pygame.draw.circle(self.screen,GOLD,(x+4,y-59),8)
        pygame.draw.circle(self.screen,GOLD,(x+3,y+45),12)
        for dx in (-43,43):
            pygame.draw.circle(self.screen,WHITE,(x+dx,y+36),12)
    def draw(self):
        self.buttons=[]
        s=self.screen; s.fill((237,243,251))
        l=LESSONS[self.level]
        self.panel(0,0,W,81,NAVY,0)
        self.text("PyQuest",28,13,48,WHITE)
        self.text("PYTHON ADVENTURES",31,55,20,MINT)
        self.text(f"Stars: {len(self.stars)} / 5",850,28,28,GOLD)
        for i in range(5):
            self.button(f"{i+1}  {LESSONS[i].concept}",24+i*200,94,192,44,lambda i=i:self.load(i),MINT if i==self.level else WHITE,i<=self.unlocked)
        theme=THEMES[self.level]
        self.panel(24,151,362,341,theme)
        self.text(f"MISSION {self.level+1}",44,168,20,WHITE)
        self.text(l.title,44,193,38,WHITE)
        self.wrap(l.story,44,244,318,28,WHITE)
        # Original vector scenery, no external assets.
        for j in range(6):
            pygame.draw.circle(s,(255,255,255),(54+j*60,340+int(math.sin(j)*17)),9)
        # Each mission has a distinct illustrated prop.
        if self.level==0:
            self.panel(246,310,115,48,WHITE,14)
            self.text("Hello!" if self.ok else "Hi?",263,323,28)
        elif self.level==1:
            self.panel(278,373,78,55,(133,83,57),9)
            pygame.draw.rect(s,GOLD,(278,392,78,8))
            for k in range(5 if self.ok else 2):
                x=287+k*13
                pygame.draw.polygon(s,GOLD,[(x,370),(x+7,361),(x+14,370),(x+7,380)])
        elif self.level==2:
            self.panel(279,329,70,112,(97,69,139),10)
            self.panel(286,336,56,105,(203,182,245) if self.ok else (112,77,66),7)
            pygame.draw.circle(s,GOLD,(329,391),6)
            self.text("OPEN" if self.ok else "LOCK",290,414,20,WHITE)
        elif self.level==3:
            pygame.draw.rect(s,(34,113,166),(35,438,340,18),border_radius=8)
            for k in range(3):
                pygame.draw.ellipse(s,(224,239,246),(72+k*100,427,66,19))
        else:
            pygame.draw.circle(s,(48,54,80),(312,365),27,6)
            pygame.draw.line(s,(48,54,80),(331,384),(351,405),9)
        self.robot(163,374)
        if self.ok:
            self.text("MISSION COMPLETE!",75,463,24,WHITE)
        self.panel(24,505,362,187,WHITE)
        self.text("Think of it like...",44,522,28)
        self.wrap(l.analogy,44,562,320,24)
        self.text("Learn by trying, not memorizing.",44,659,20)
        self.panel(400,151,616,541,WHITE)
        self.text("Your Python code",420,169,32)
        self.button("Type code" if self.mode=="guided" else "Guided mode",826,164,170,38,self.toggle,(222,233,251))
        self.panel(420,215,576,207,NAVY,12)
        lines=self.source.split("\n")
        before=self.source[:self.cursor].split("\n")
        start=max(0,len(before)-7) if self.mode=="typing" else 0
        for j,line in enumerate(lines[start:start+7]):
            self.text(str(start+j+1),432,229+j*26,20,(130,150,183))
            self.text(line[:34],468,229+j*26,color=MINT,mono=True)
        if self.mode=="typing" and pygame.time.get_ticks()%1000<500:
            row=len(before)-1-start; col=min(34,len(before[-1]))
            x=468+self.mono.size("M"*col)[0]
            if 0<=row<7:pygame.draw.line(s,GOLD,(x,229+row*26),(x,252+row*26),2)
        if self.mode=="guided":
            self.text("Pick the missing or corrected code:",420,432,24)
            for j,c in enumerate(l.choices):
                self.button(c,420+j*194,461,184,44,lambda c=c:self.choose(c),(221,238,255))
        else:
            self.text("Type here. Enter adds a line; Tab adds spaces.",420,440,24)
            self.text("Arrow keys move the cursor. Backspace edits.",420,471,20)
        self.button("Run code",420,516,180,47,self.run_code,MINT)
        self.button("Hint",610,516,110,47,lambda:setattr(self,"hint",min(self.hint+1,2)),GOLD)
        self.button("Reset",730,516,110,47,lambda:self.load(self.level),(232,237,246))
        self.button("Next >" if self.level<4 else "Replay",850,516,146,47,lambda:self.load((self.level+1)%5),MINT,self.ok)
        self.wrap(self.feedback,420,574,570,24,(24,113,83) if self.ok else INK)
        if self.output:self.text("Output: "+" | ".join(self.output)[:52],420,625,24)
        if self.hint:self.wrap("Hint: "+l.hints[self.hint-1],420,654,570,20)
        if self.anim:self.anim-=1
        pygame.display.flip()
    def edit(self,event):
        k=event.key
        if k==pygame.K_LEFT:self.cursor=max(0,self.cursor-1);return
        if k==pygame.K_RIGHT:self.cursor=min(len(self.source),self.cursor+1);return
        if k==pygame.K_HOME:self.cursor=0;return
        if k==pygame.K_END:self.cursor=len(self.source);return
        if k==pygame.K_BACKSPACE:
            if self.cursor:self.source=self.source[:self.cursor-1]+self.source[self.cursor:];self.cursor-=1
        elif k==pygame.K_DELETE:self.source=self.source[:self.cursor]+self.source[self.cursor+1:]
        else:
            char="\n" if k==pygame.K_RETURN else "    " if k==pygame.K_TAB else event.unicode
            if char and (char.isprintable() or char=="\n") and len(self.source)+len(char)<2400:
                self.source=self.source[:self.cursor]+char+self.source[self.cursor:];self.cursor+=len(char)
        self.ok=False; self.output=[]; self.feedback="Press Run to test your code."
    async def loop(self):
        while self.running:
            for e in pygame.event.get():
                if e.type==pygame.QUIT:self.running=False
                elif e.type==pygame.MOUSEBUTTONDOWN and e.button==1:
                    for r,cb in self.buttons:
                        if r.collidepoint(e.pos):cb();break
                elif e.type==pygame.KEYDOWN and self.mode=="typing":self.edit(e)
            self.draw();self.clock.tick(30)
            await asyncio.sleep(0)
        pygame.quit()

if __name__=="__main__":
    asyncio.run(Game().loop())
