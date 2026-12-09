import pygame
import sys
from ShootGameNormalMode import *
from ShootGameLaserMode import *

pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

font = pygame.font.SysFont("SimHei", 100)
font_chose = pygame.font.SysFont("SimHei", 50)

t = True
while t:
    keys = pygame.key.get_pressed()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    score_text = font.render("太空射击", True, (0, 0, 255))
    score_rect = score_text.get_rect(topleft=(200, 200))
    screen.blit(score_text, score_rect)
    score_text = font_chose.render("普通模式(N)", True, (0, 0, 255))
    score_rect = score_text.get_rect(topleft=(100, 400))
    screen.blit(score_text, score_rect)
    score_text = font_chose.render("激光模式(L)", True, (0, 0, 255))
    score_rect = score_text.get_rect(topleft=(450, 400))
    screen.blit(score_text, score_rect)

    if keys[pygame.K_n]:
        LorN = 'N'
        t = False
    if keys[pygame.K_l]:
        LorN = 'L'
        t = False
    pygame.display.flip()
    clock.tick(60)
    screen.fill((0, 0, 0))
if LorN == 'L':
    shoot_game_Laster()
else:
    shoot_game_Normal()