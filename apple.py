from ti_draw import *
from ti_system import *
from random import *
spawnposlist = [30,40,50,60,70,80,90,100,110,120,130,140,150,160,170,180,190,200,210,220,230,240,250,260]
playerx = 50
playery = 50
applex = spawnposlist[randint(0,27)]
appley = spawnposlist[randint(0,15)]
score = 0
while not escape():
    clear()
    set_color(255,0,0)
    fill_rect(applex, appley, 30, 30)
    set_color(0,0,0)
    fill_rect(playerx, playery, 30, 30)
    draw_text(10,30,str(score))
    key=wait_key()
    if key==25:
        playery-=10
    if key==34:
        playery+=10
    if key==24:
        playerx-=10
    if key==26:
        playerx+=10
    if applex==playerx and appley==playery:
        score+=1
        applex = spawnposlist[randint(0,23)]
        appley = spawnposlist[randint(0,15)]
    if escape():
        break