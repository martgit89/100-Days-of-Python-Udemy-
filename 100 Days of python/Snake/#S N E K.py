import math
import random
import pygame
import tkinter as tk
from tkinter import messagebox
import os

# --- NEW HIGH SCORE UTILITIES ---
def get_high_score():
    if not os.path.exists("highscore.txt"):
        return 0
    with open("highscore.txt", "r") as f:
        try:
            return int(f.read())
        except:
            return 0

def save_high_score(score):
    high_score = get_high_score()
    if score > high_score:
        with open("highscore.txt", "w") as f:
            f.write(str(score))
        return True # New record
    return False

class cube(object):
    rows = 20
    w = 500
    def __init__(self, start, dirnx=1, dirny=0, color=(139, 117, 0)):
        self.pos = start
        self.dirnx = dirnx
        self.dirny = dirny
        self.color = color

    def move(self, dirnx, dirny):
        self.dirnx = dirnx
        self.dirny = dirny
        self.pos = (self.pos[0] + self.dirnx, self.pos[1] + self.dirny)

    def draw(self, surface, eyes=False):
        dis = self.w // self.rows
        i, j = self.pos
        pygame.draw.rect(surface, self.color, (i*dis+1, j*dis+1, dis-2, dis-2))
        if eyes:
            centre = dis // 2
            radius = 3
            circleMiddle = (i*dis + centre - radius, j*dis + 8)
            circleMiddle2 = (i*dis + dis - radius*2, j*dis + 8)
            pygame.draw.circle(surface, (0, 0, 0), circleMiddle, radius)
            pygame.draw.circle(surface, (0, 0, 0), circleMiddle2, radius)

class snake(object):
    body = []
    turns = {}
    def __init__(self, color, pos):
        self.color = color
        self.head = cube(pos)
        self.body = [self.head]
        self.dirnx = 0
        self.dirny = 1

    def move(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit() # Ensure script stops

            keys = pygame.key.get_pressed()
            for key in keys:
                if keys[pygame.K_LEFT]:
                    self.dirnx, self.dirny = -1, 0
                    self.turns[self.head.pos[:]] = [self.dirnx, self.dirny]
                elif keys[pygame.K_RIGHT]:
                    self.dirnx, self.dirny = 1, 0
                    self.turns[self.head.pos[:]] = [self.dirnx, self.dirny]
                elif keys[pygame.K_UP]:
                    self.dirnx, self.dirny = 0, -1
                    self.turns[self.head.pos[:]] = [self.dirnx, self.dirny]
                elif keys[pygame.K_DOWN]:
                    self.dirnx, self.dirny = 0, 1
                    self.turns[self.head.pos[:]] = [self.dirnx, self.dirny]

        for i, c in enumerate(self.body):
            p = c.pos[:]
            if p in self.turns:
                turn = self.turns[p]
                c.move(turn[0], turn[1])
                if i == len(self.body) - 1:
                    self.turns.pop(p)
            else:
                if i == 0:
                    if (c.dirnx == -1 and c.pos[0] <= 0) or \
                       (c.dirnx == 1 and c.pos[0] >= c.rows-1) or \
                       (c.dirny == 1 and c.pos[1] >= c.rows-1) or \
                       (c.dirny == -1 and c.pos[1] <= 0):
                        return True 
                c.move(c.dirnx, c.dirny)
        return False

    def reset(self, pos):
        self.head = cube(pos)
        self.body = [self.head]
        self.turns = {}
        self.dirnx = 0
        self.dirny = 1

    def addCube(self):
        tail = self.body[-1]
        dx, dy = tail.dirnx, tail.dirny
        if dx == 1 and dy == 0: self.body.append(cube((tail.pos[0]-1, tail.pos[1])))
        elif dx == -1 and dy == 0: self.body.append(cube((tail.pos[0]+1, tail.pos[1])))
        elif dx == 0 and dy == 1: self.body.append(cube((tail.pos[0], tail.pos[1]-1)))
        elif dx == 0 and dy == -1: self.body.append(cube((tail.pos[0], tail.pos[1]+1)))
        self.body[-1].dirnx, self.body[-1].dirny = dx, dy

    def draw(self, surface):
        for i, c in enumerate(self.body):
            c.draw(surface, eyes=(i == 0))

def drawGrid(w, rows, surface):
    sizeBtwn = w // rows
    for l in range(rows):
        x, y = l * sizeBtwn, l * sizeBtwn
        pygame.draw.line(surface, (84, 139, 84), (x, 0), (x, w))
        pygame.draw.line(surface, (84, 139, 84), (0, y), (w, y))

def drawScore(surface, score):
    font = pygame.font.SysFont('arial', 20, bold=True)
    high_score = get_high_score()
    
    label = font.render(f'Score: {score}', 1, (255, 255, 255))
    high_label = font.render(f'High Score: {high_score}', 1, (255, 255, 0))
    
    surface.blit(label, (10, 10))
    surface.blit(high_label, (10, 35))

def redrawWindow(surface, score):
    global rows, width, s, snack
    surface.fill((84, 139, 84))
    s.draw(surface)
    snack.draw(surface)
    drawGrid(width, rows, surface)
    drawScore(surface, score)
    pygame.display.update()

def randomSnack(rows, item):
    positions = item.body
    while True:
        x, y = random.randrange(rows), random.randrange(rows)
        if len(list(filter(lambda z: z.pos == (x,y), positions))) > 0: continue
        else: break
    return (x, y)

def message_box(subject, content):
    root = tk.Tk()
    root.attributes("-topmost", True)
    root.withdraw()
    messagebox.showinfo(subject, content)
    try: root.destroy()
    except: pass

def main():
    pygame.font.init()
    global width, rows, s, snack
    width, rows = 500, 20
    win = pygame.display.set_mode((width, width))
    pygame.display.set_caption("Snake High Score Challenge")
    
    s = snake((205, 102, 29), (10, 10))
    snack = cube(randomSnack(rows, s), color=(0, 255, 0))
    clock = pygame.time.Clock()
    
    while True:
        pygame.time.delay(50)
        clock.tick(10)
        
        current_score = len(s.body)
        hit_wall = s.move()
        
        # Check collision with self
        hit_self = False
        for x in range(len(s.body)):
            if s.body[x].pos in list(map(lambda z: z.pos, s.body[x+1:])):
                hit_self = True
                break

        if hit_wall or hit_self:
            # Check for new high score
            is_new_record = save_high_score(current_score)
            msg = f'Final Score: {current_score}'
            if is_new_record:
                msg += "\nNEW HIGH SCORE! 🎉"
            
            message_box('Game Over', msg)
            s.reset((10, 10))
            continue 

        if s.body[0].pos == snack.pos:
            s.addCube()
            snack = cube(randomSnack(rows, s), color=(0, 255, 0))

        redrawWindow(win, len(s.body))
        
# --- UPDATED HIGH SCORE UTILITIES ---
# Define the specific directory and file path
FILE_PATH = r"C:\Users\marty\OneDrive\Desktop\100 Days of python\Snake\highscore.txt"

def get_high_score():
    if not os.path.exists(FILE_PATH):
        return 0
    with open(FILE_PATH, "r") as f:
        try:
            return int(f.read())
        except:
            return 0

def save_high_score(score):
    # Ensure the directory exists before saving
    directory = os.path.dirname(FILE_PATH)
    if not os.path.exists(directory):
        os.makedirs(directory)
        
    high_score = get_high_score()
    if score > high_score:
        with open(FILE_PATH, "w") as f:
            f.write(str(score))
        return True # New record
    return False


if __name__ == "__main__":
    main()
