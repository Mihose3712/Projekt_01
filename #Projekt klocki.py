#Projekt klocki 
import random
import time
class Block: #klocki na planszy
    def __init__(self,val,pos_x,pos_y):
        self.val = val
        self.pos_x = pos_x
        self.pos_y = pos_y
    
def find_block(blocks, x, y): #funkcja znajdująca blok na planszy na podstawie podanych koordynatów 
    for block in blocks:
        if block.pos_x == x and block.pos_y == y:
            return block #zwracany jest cały obiekt 
    return None

def change_pos(blocks, x1, y1, x2, y2): #funkcja zmamieniająca pozycje bloków na planszy 
    a = find_block(blocks, x1, y1)
    b = find_block(blocks, x2, y2)

    if a is None or b is None: #wyjątek dla niestniejących bloków
        return -1
    if a is b: #wyjątek gdy bloki są takie same
        return -1
    if abs(x1 - x2) + abs(y1 - y2) != 1:
        return -1
    if a.val != 0 and b.val != 0:
        return -1
    
    a.pos_x, b.pos_x = b.pos_x, a.pos_x
    a.pos_y, b.pos_y = b.pos_y, a.pos_y
    
    
    return 1

def draw_blocks(blocks):
    print()
    for block in sorted(blocks, key=lambda b: (b.pos_x, b.pos_y)): #funkcja sortująca bloki według pozycji najpierw x potem y 
        print(f"{block.val:2}", end=" ")
        if block.pos_y == 3:   # koniec wiersza
            print()

def is_sorted(blocks):
    ordered = sorted(blocks, key=lambda b: (b.pos_x, b.pos_y))  #sortowanie bloków według pozycji 
    for i in range(len(ordered) - 2):#-2 ponieważ zero w ostatnim polu planszy
        if ordered[i].val > ordered[i + 1].val:#sprawdzenie czy wartości bloków są w odpowiedniej kolejnosći 
            return False
    return True
values = [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
random.shuffle(values)#losowanie wartości początkowych 
blocks = [] #lista klocków
i = 0 #itertaor 
for x in range(4): #kreowanie planszy 
    for y in range(4):
        blocks.append(Block(values[i],x,y))
        i = i+1
while(is_sorted(blocks)==False):
    draw_blocks(blocks)
    print("Wybierz klocki do zamiany, wpisz ich współrzędne(rząd,kolumna,rząd,kolumna) od 0 do 3")
    text = input()
    x1, y1, x2, y2 = [int(n) for n in text.split(" ")] #przypisywanie wartości 
    change_pos(blocks,x1, y1, x2, y2)

