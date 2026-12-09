import pygame
import sys
from pygame.sprite import Sprite
import random
import math

pygame.init()
pygame.mixer.music.load('Dummy.mp3')
pygame.mixer.music.set_volume(1)
pygame.mixer.music.play(-1)
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
snake = pygame.image.load('red_circle.png').convert_alpha()
apple_p = pygame.image.load('apple.png').convert_alpha()


class AppleGroup(pygame.sprite.Group):
    def __init__(self):
        super().__init__()

    def apple(self):
        for sprite in self.sprites():
            sprite.rotate()


class PlayerBodyGroup(pygame.sprite.Group):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load('grass_ground.jpg').convert_alpha()
        self.rect = self.image.get_rect(center=(400, 300))

    def body_rotate(self):
        for sprite in self.sprites():
            sprite.rotate()

    def time_b_up(self, time_up):
        for sprite in self.sprites():
            sprite.rotate(time_up)

    def ground(self):
        screen.blit(self.image, self.rect)

    def ttl_1(self):
        for sprite in self.sprites():
            sprite.ttl_1()


class Player(Sprite):
    def __init__(self):
        super().__init__()
        self.x = 50
        self.y = 400
        self.x_ = 17
        self.y_ = 0
        self.ttl = 5
        self.speed = 17
        self.speed_clock = 5
        self.image = snake
        self.rect = self.image.get_rect(center=(self.x, self.y))

    def rotate(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.x_ = 0
            self.y_ = -17
        if keys[pygame.K_a]:
            self.x_ = -17
            self.y_ = 0
        if keys[pygame.K_d]:
            self.x_ = 17
            self.y_ = 0
        if keys[pygame.K_s]:
            self.x_ = 0
            self.y_ = 17

        self.speed_clock -= 1
        if self.speed_clock == 0:
            self.x += self.x_
            self.y += self.y_
            self.speed_clock = 5

        # 边界检查
        if self.x > 792:
            self.x = 792
            self.x_ = -17
            self.y_ = 0
        if self.x < 8:
            self.x = 8
            self.x_ = 17
            self.y_ = 0
        if self.y > 592:
            self.y = 592
            self.x_ = 0
            self.y_ = -17
        if self.y < 8:
            self.y = 8
            self.x_ = 0
            self.y_ = 17

        self.rect = self.image.get_rect(center=(self.x, self.y))
        screen.blit(self.image, self.rect)

    def ttl_1(self):
        self.ttl += 1


class PlayerBody(Sprite):
    def __init__(self, x, y, ttl):
        super().__init__()
        self.x = x
        self.y = y
        self.TTL = ttl
        self.speed_clock = 5
        self.image = snake
        self.rect = self.image.get_rect(center=(self.x, self.y))

    def rotate(self, time_up=0):
        self.speed_clock -= 1
        if self.speed_clock == 0:
            self.TTL -= 1
            self.speed_clock = 5

        self.TTL += time_up
        if self.TTL <= 0:
            self.kill()

        self.rect = self.image.get_rect(center=(self.x, self.y))
        screen.blit(self.image, self.rect)

    def ttl_1(self):
        self.TTL += 1

class Apple(Sprite):
    def __init__(self):
        super().__init__()
        self.x = random.randint(50, 750)
        self.y = random.randint(50, 550)
        self.image = apple_p
        self.rect = self.image.get_rect(center=(self.x, self.y))

    def rotate(self):
        self.rect = self.image.get_rect(center=(self.x, self.y))
        screen.blit(self.image, self.rect)


# 初始化游戏对象
player = Player()
player_group = pygame.sprite.Group()
playerbodygroup = PlayerBodyGroup()
apple_group = AppleGroup()
font = pygame.font.SysFont("SimHei", 40)
player_group.add(player)

# 游戏参数
new_body_clock = 0
new_apple_clock = 60
MAX_APPLES = 5  # 最大苹果数量

while True:
    keys = pygame.key.get_pressed()
    new_apple_clock -= 1

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # 生成新身体段
    if new_body_clock <= 0:
        x = player.x
        y = player.y
        ttl = player.ttl
        new_body_clock = player.speed_clock
        playerbodygroup.add(PlayerBody(x, y, ttl))


    # 只在苹果数量未达上限时生成新苹果
    if new_apple_clock <= 0 and len(apple_group) < MAX_APPLES:
        apple = Apple()
        apple_group.add(apple)
        new_apple_clock = random.randint(300, 600)  # 延长生成间隔

    if len(apple_group) > 0:
        # 玩家与苹果碰撞
        eat = pygame.sprite.spritecollide(player, apple_group, True, pygame.sprite.collide_mask)
        if eat:
            player.ttl_1()
            playerbodygroup.ttl_1()
        body_eat = pygame.sprite.spritecollideany(player, apple_group, pygame.sprite.collide_mask)
        if body_eat:
            apple_group.remove(body_eat)
            player.ttl_1()
            playerbodygroup.ttl_1()

    # 更新和绘制
    playerbodygroup.ground()
    score_text = font.render(f"body: {player.ttl}", True, (0, 0, 255))
    score_rect = score_text.get_rect(topleft=(10, 10))
    screen.blit(score_text, score_rect)
    playerbodygroup.body_rotate()
    apple_group.apple()
    player.rotate()

    new_body_clock -= 1
    pygame.display.flip()
    clock.tick(60)
    screen.fill((0, 0, 0))