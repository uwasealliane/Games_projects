import pygame
import sys
import random
import math
import time

pygame.init()
pygame.mixer.init()

# ---------------- WINDOW ----------------
WIDTH, HEIGHT = 420, 650
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Word Quest")

# ---------------- FILES ----------------
bg_img = pygame.image.load("background.jpeg")
click_sound = pygame.mixer.Sound("click.mp3")
win_sound = pygame.mixer.Sound("win.mp3")

# ---------------- COLORS ----------------
WHITE=(255,255,255)
YELLOW=(255,215,0)
GREEN=(0,200,0)
BLUE=(0,150,255)
RED=(255,80,80)
DARK=(40,40,40)
ORANGE=(230,150,70)

# ---------------- FONTS ----------------
font_big = pygame.font.SysFont("arial",34)
font_mid = pygame.font.SysFont("arial",24)
font_small = pygame.font.SysFont("arial",18)

# ---------------- LEVELS ----------------
levels = [

{"letters":["C","A","T","S"],
 "words":["CAT","ACT","SAT","CAST"]},

{"letters":["B","I","R","D"],
 "words":["BIRD","DRIB","RID"]},

{"letters":["F","I","S","H","E"],
 "words":["FISH","HIS","SHE","HI"]},

{"letters":["P","L","A","N","T"],
 "words":["PLANT","PLAN","ANT","TAN"]},

{"letters":["S","T","O","R","M","S"],
 "words":["STORM","SORT","MOST","MOSS"]},

{"letters":["G","A","R","D","E","N"],
 "words":["GARDEN","RANGE","AGED","NEAR"]},

{"letters":["S","I","L","E","N","T","S"],
 "words":["SILENT","LISTEN","TINSEL"]},

{"letters":["T","H","E","A","T","R","E"],
 "words":["THEATRE","HEART","EARTH"]},

{"letters":["R","E","A","C","T","I","O","N"],
 "words":["REACTION","ACTION","REACT"]},

{"letters":["S","T","R","E","A","M","L","I","N"],
 "words":["STREAM","MASTER","TRAIN","LINE"]}
]

level_index=0
found_words=[]
current_word=""
coins=0

# ---------------- TIMER ----------------
level_time=120
start_time=time.time()

# ---------------- CONFETTI ----------------
confetti=[]

def spawn_confetti():
    confetti.clear()
    for _ in range(120):
        x=random.randint(0,WIDTH)
        y=random.randint(-HEIGHT,0)
        speed=random.uniform(0.3,0.7)
        color=random.choice([RED,BLUE,YELLOW,GREEN])
        confetti.append([x,y,color,speed])

def draw_confetti():
    for c in confetti:
        pygame.draw.circle(screen,c[2],(c[0],int(c[1])),4)
        c[1]+=c[3]

# ---------------- POSITIONS ----------------
def get_positions(n):
    cx,cy=WIDTH//2,470
    r=90
    pos=[]
    for i in range(n):
        ang=i*(360/n)
        x=cx+r*math.cos(math.radians(ang))
        y=cy+r*math.sin(math.radians(ang))
        pos.append((int(x),int(y)))
    return pos

# ---------------- UI ----------------
def draw_top():
    pygame.draw.rect(screen,DARK,(0,0,WIDTH,50))

    lvl=font_small.render(f"Level {level_index+1}",True,WHITE)
    coin=font_small.render(f"Coins: {coins}",True,YELLOW)

    time_left=max(0,int(level_time-(time.time()-start_time)))
    timer=font_small.render(f"Time: {time_left}",True,WHITE)

    screen.blit(lvl,(10,15))
    screen.blit(coin,(160,15))
    screen.blit(timer,(300,15))

def draw_grid():
    y=80
    for w in levels[level_index]["words"]:
        for i in range(len(w)):
            rect=pygame.Rect(70+i*30,y,28,28)
            pygame.draw.rect(screen,WHITE,rect,2)

            if w in found_words:
                t=font_small.render(w[i],True,GREEN)
                screen.blit(t,(75+i*30,y+3))
        y+=40

def draw_letters():
    letters=levels[level_index]["letters"]
    pos=get_positions(len(letters))

    for i,l in enumerate(letters):
        x,y=pos[i]
        pygame.draw.rect(screen,ORANGE,(x-25,y-25,50,50),border_radius=10)
        t=font_mid.render(l,True,WHITE)
        screen.blit(t,(x-12,y-15))

    return pos

# ---------------- MESSAGE ----------------
message=""
msg_time=0

def show_message(text,color=RED):
    global message,msg_time
    message=text
    msg_time=time.time()

# ---------------- CHECK WORD ----------------
def check_word():
    global current_word,coins

    if current_word=="":   # 🔧 prevents WRONG when empty
        return

    if current_word in levels[level_index]["words"]:
        if current_word not in found_words:
            found_words.append(current_word)
            coins+=5
            click_sound.play()
    else:
        show_message("WRONG!",RED)

    current_word=""

    if len(found_words)==len(levels[level_index]["words"]):
        win_screen()

# ---------------- WIN ----------------
def win_screen():
    global level_index,found_words,start_time

    win_sound.play()
    spawn_confetti()

    while True:
        screen.blit(bg_img,(0,0))
        draw_confetti()

        t1=font_big.render("LEVEL COMPLETE!",True,YELLOW)
        btn=pygame.Rect(120,300,180,50)

        pygame.draw.rect(screen,BLUE,btn,border_radius=10)
        t2=font_mid.render("NEXT LEVEL",True,WHITE)

        screen.blit(t1,(60,200))
        screen.blit(t2,(145,315))

        for e in pygame.event.get():
            if e.type==pygame.QUIT:
                pygame.quit(); sys.exit()

            if e.type==pygame.MOUSEBUTTONDOWN:
                if btn.collidepoint(e.pos):
                    if level_index < len(levels)-1:
                        level_index+=1
                        found_words.clear()
                        start_time=time.time()
                        return
                    else:
                        score_screen()

        pygame.display.update()

# ---------------- LOSE SCREEN ----------------
def lose_screen():
    global found_words,start_time

    while True:
        screen.blit(bg_img,(0,0))

        t1=font_big.render("TIME OVER!",True,RED)
        t2=font_mid.render("Retry Level?",True,WHITE)

        retry_btn=pygame.Rect(120,300,180,50)
        quit_btn=pygame.Rect(120,370,180,50)

        pygame.draw.rect(screen,BLUE,retry_btn,border_radius=10)
        pygame.draw.rect(screen,DARK,quit_btn,border_radius=10)

        screen.blit(t1,(110,200))
        screen.blit(t2,(125,250))

        r=font_small.render("RETRY",True,WHITE)
        q=font_small.render("QUIT",True,WHITE)

        screen.blit(r,(185,315))
        screen.blit(q,(195,385))

        for e in pygame.event.get():
            if e.type==pygame.QUIT:
                pygame.quit(); sys.exit()

            if e.type==pygame.MOUSEBUTTONDOWN:
                if retry_btn.collidepoint(e.pos):
                    found_words.clear()
                    start_time=time.time()
                    return
                if quit_btn.collidepoint(e.pos):
                    pygame.quit(); sys.exit()

        pygame.display.update()

# ---------------- SCORE ----------------
def score_screen():
    while True:
        screen.blit(bg_img,(0,0))

        t1=font_big.render("YOU FINISHED!",True,YELLOW)
        t2=font_mid.render(f"Coins: {coins}",True,WHITE)

        screen.blit(t1,(90,220))
        screen.blit(t2,(150,280))

        for e in pygame.event.get():
            if e.type==pygame.QUIT:
                pygame.quit(); sys.exit()

        pygame.display.update()

# ---------------- GAME LOOP ----------------
def game_loop():
    global current_word

    swipe_path=[]
    mouse_down=False

    while True:
        screen.blit(bg_img,(0,0))

        # ⏰ TIME CHECK
        if time.time()-start_time > level_time:
            lose_screen()

        draw_top()
        draw_grid()
        pos=draw_letters()

        t=font_mid.render(current_word,True,WHITE)
        screen.blit(t,(160,400))

        if message and time.time()-msg_time<1.5:
            m=font_mid.render(message,True,RED)
            screen.blit(m,(150,440))

        if len(swipe_path)>1:
            pygame.draw.lines(screen,YELLOW,False,swipe_path,4)

        for e in pygame.event.get():

            if e.type==pygame.QUIT:
                pygame.quit(); sys.exit()

            if e.type==pygame.MOUSEBUTTONDOWN:
                mouse_down=True
                swipe_path=[]

            if e.type==pygame.MOUSEMOTION and mouse_down:
                mx,my=e.pos
                for i,l in enumerate(levels[level_index]["letters"]):
                    x,y=pos[i]
                    if (mx-x)**2+(my-y)**2<=30**2:
                        if (x,y) not in swipe_path:
                            swipe_path.append((x,y))
                            current_word+=l

            if e.type==pygame.MOUSEBUTTONUP:
                mouse_down=False
                swipe_path=[]
                check_word()

        pygame.display.update()

# ---------------- START ----------------
game_loop()
