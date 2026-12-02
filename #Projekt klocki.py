#Projekt klocki 
import pygame as py
import random
import time
class Block: #klocki na planszy
    def __init__(self,val,pos_x,pos_y):
        self.val = val
        self.pos_x = pos_x
        self.pos_y = pos_y
    def change_pos(self,x,y,new_x,new_y):
        if(x!=new_x and y != new_y):
            return "ERROR"
        else:
            self.x , new_x = new_x ,self.x
            self.y , new_y = new_y ,self.y


def draw_blocks(blocks):
    i = 0
    for block in blocks:
        if i % 4 == 0:
            print("\n")
        print(block.val,end=" ")
        i += 1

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
    

