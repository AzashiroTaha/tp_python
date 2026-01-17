import pygame
screen = pygame.display.set_mode((1000,600))

### functions for our game named spaced invaders

### Player's section
playerImg = pygame.image.load('images\space-invaders.png')

def player(x,y):
    #to `drop` the player's image (image,x-value,y-value)
    # screen.blit(playerImg,player_x,player_y)
    screen.blit(playerImg, (x, y))


### Enemy section
# enemyImg = []
# enemyImg = pygame.image.load('images\enemy.png')
# def enemy(x,y):
#     screen.blit(enemyImg, (x, y))
    
### Weapon section
# bulletImg = pygame.image.load("images\wbullets.png")
# bullet_state = "ready" #ready(nothing)/fire(shooting)
# def bullet(x,y):
#     global bullet_state 
#     bullet_state = "fire"
#     screen.blit(bulletImg, (x + 16.9, y + 10)) #so the bullet may appeara little bit above the player
