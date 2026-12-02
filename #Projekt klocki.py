#Projekt klocki 
import pygame as py
import random
import time
class Block: #klocki na planszy
    def __init__(self,val,pos_x,pos_y):
        self.val = val
        self.pos_x = pos_x
        self.pos_y = pos_y
values = [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
random.shuffle(values)
blocks = [] #lista klocków
i = 0
for x in range(4):
    for y in range(4):
        blocks.append(Block(values[i],x,y))
        i = i+1
for block in blocks:
    print(block.val)