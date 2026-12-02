#Projekt klocki 
import pygame as py
import random
import time
class Block: #klocki na planszy
    def __init__(self,val,pos_x,pos_y):
        self.val = val
        self.pos_x = pos_x
        self.pos_y = pos_y
    
def find_block(blocks, x, y):
    for block in blocks:
        if block.pos_x == x and block.pos_y == y:
            return block
    return None

def change_pos(blocks, x1, y1, x2, y2):
    a = find_block(blocks, x1, y1)
    b = find_block(blocks, x2, y2)

    if a is None or b is None:
        return "ERROR: brak klocka na tej pozycji"
    if a is b:
        return "ERROR: wybrano ten sam klocek"
    if abs(x1 - x2) + abs(y1 - y2) != 1:
        return "ERROR: klocki muszą być w tym samym wierszu lub kolumnie"

    
    a.pos_x, b.pos_x = b.pos_x, a.pos_x
    a.pos_y, b.pos_y = b.pos_y, a.pos_y
    return "OK"

def draw_blocks(blocks):
    print()
    for block in sorted(blocks, key=lambda b: (b.pos_x, b.pos_y)):
        print(f"{block.val:2}", end=" ")
        if block.pos_y == 3:   # koniec wiersza
            print()

values = [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
random.shuffle(values)
blocks = [] #lista klocków
i = 0 #itertaor 
for x in range(4):
    for y in range(4):
        blocks.append(Block(values[i],x,y))
        i = i+1
while(True):
    draw_blocks(blocks)
    print("Wybierz klocki do zamiany, wpisz ich współrzędne(x,y,x,y) od 0 do 4")
    text = input()
    x1, y1, x2, y2 = [int(n) for n in text.split(" ")]
    change_pos(blocks,x1, y1, x2, y2)

