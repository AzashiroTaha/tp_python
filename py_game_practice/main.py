import pygame
import random
import math
import time
import spaccin_func 

#initialize the game
pygame.init()

#screen set up
screen = pygame.display.set_mode((1000,600))

#Changing title and icon
pygame.display.set_caption("Space Invaders")
icon = pygame.image.load('images\main_icon.png')
pygame.display.set_icon(icon)

#background
background = pygame.image.load('images\imback.png')

#setting the score
score_value = 0
font = pygame.font.Font('freesansbold.ttf', 32)
textX = 10
textY = 10

def show_score(x,y):
    score = font.render("Score :"  + str(score_value), True, (255,255,255))
    screen.blit(score, (x, y))

#game Over
over = pygame.font.Font(None, 200)
overX = 200
overY = 300

def say_over(x,y):
    text_over = over.render("Game Over", True, (255,100,100))
    screen.blit(text_over, (x, y))


#player's section
player_x = 480  # Half of screen width (1000/2)
player_y = 495  # Near bottom (600 - 50 for image height)
player_mvX = 0
player_mvY = 0

#Enemy's section
enemy_x = []
enemy_y = []
enemy_mvY = []
enemy_mvX = []
enemyImg = []
num_enemy = 6

for i in range(num_enemy):
    enemyImg.append(pygame.image.load('images\enemy.png'))
    enemy_x.append(random.randint(0,938)) #480  # Half of screen width (1000/2)
    enemy_y.append(random.randint(5, 150)) #25  # Near bottom (600 - 50 for image height)
    enemy_mvX.append(3)
    enemy_mvY.append(40)


def enemy(x,y, i):
    screen.blit(enemyImg[i], (x, y))



#Weapon section lol
bullet_x = 0
bullet_y = 495 #player's position to match
bullet_mvX = 0 
bullet_mvY = 10 #40
bullet_state = "ready"
bulletImg = pygame.image.load("images\fruit.png")
def bullet(x,y):
    global bullet_state 
    bullet_state = "fire"
    screen.blit(bulletImg, (x + 16.9, y + 10)) #so the bullet may appeara little bit above the player


#collision detection
def collide(enemy_x,enemy_y,bullet_x,bullet_y):
    dist = math.sqrt(math.pow(enemy_x-bullet_x,2) + math.pow(enemy_y-bullet_y,2))
    if dist < 27:
        return True
    else:
        return False

#while the game is running
in_game = True


while in_game:
    screen.fill((0, 0, 0))
    #background
    screen.blit(background, (0,0))
    #Capture events in pygame.event in order to quit, etc
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            in_game = False
        
        # keys = pygame.key.get_pressed()
        # if keys[pygame.K_LEFT]:
        #     player_x -= 5
        # elif keys[pygame.K_RIGHT]:
        #     player_x += 5
        # elif keys[pygame.K_UP]:
        #     player_y -= 5
        # elif keys[pygame.K_DOWN]:
        #     player_y += 5
#The above dynamic is actually not as smooth as I want so let's try the one below
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:      
                player_mvX -= 4
            elif event.key == pygame.K_RIGHT:
                player_mvX += 4
            elif event.key == pygame.K_UP:
                player_mvY -= 4
            elif event.key == pygame.K_DOWN:
                player_mvY += 4
            elif event.key == pygame.K_SPACE:
                if bullet_state == "ready":
                    bullet_x = player_x
                    bullet(bullet_x, bullet_y)
        elif event.type == pygame.KEYUP:
            player_mvX = 0
            player_mvY = 0
        

    #Change the background color and then update the displaying screen
    #screen.fill((0, 0, 0))

    #Icon movement
    player_x += player_mvX
    player_y += player_mvY

    #setting up boundaries
    if player_x <= 0:
        player_x = 0
    if player_y <= 0:
        player_y = 0
    elif player_x >= 938:
        player_x = 938
    if player_y >= 538:
        player_y = 538

    #enemy movement
    # if enemy_y == 495
    # enemy_x += enemy_mvX
    # enemy_y += enemy_mvY

    #bullet movement
    if bullet_y <= 0:
        bullet_y = 495
        bullet_state = "ready"
    if bullet_state is "fire":
        bullet(bullet_x,bullet_y)
        bullet_y -= bullet_mvY

    #Collision
    collision = collide(enemy_x[i],enemy_y[i],bullet_x,bullet_y)
    if collision:
        bullet_y = 495
        bullet_state = "ready"
        #once enemy down +1 score
        score_value += 1
        # print("[DEBUG] score =",score_value)
        enemy_x[i] = random.randint(0,938) 
        enemy_y[i] = random.randint(5, 150)    

    #setting up boundaries
    for i in range(num_enemy):
        if enemy_x[i] <= 0:
            enemy_mvX[i] = 3
            enemy_y[i] += enemy_mvY[i]
        # if enemy_y[i] <= 25:
        #     enemy_mvY[i] = 0.2
        elif enemy_x[i] >= 938:
            enemy_mvX[i] = -3
            enemy_y[i] += enemy_mvY[i]
        # if enemy_y[i] >= 360:
        #     enemy_mvY[i] = -0.2

        enemy_x[i] += enemy_mvX[i]            


        # if enemy_y[i] == 495:
        #     say_over(overX, overY)
        #     time.sleep(2.5)
        #     in_game = False

        collision_over = collide(enemy_x[i],enemy_y[i],player_x,player_y)
        if collision_over:
            say_over(overX, overY)
            in_game = False

        collision = collide(enemy_x[i],enemy_y[i],bullet_x,bullet_y)
        if collision:
            bullet_y = 495
            bullet_state = "ready"
            #once enemy down +1 score
            score_value += 1
            print("[DEBUG] score =",score_value)
            enemy_x[i] = random.randint(0,938) 
            enemy_y[i] = random.randint(5, 150)

        enemy(enemy_x[i],enemy_y[i], i)
    #player icon (function) must be call after the color fill
    spaccin_func.player(player_x,player_y)
    #enemy
    show_score(textX, textY)
    pygame.display.update()
        
time.sleep(2)