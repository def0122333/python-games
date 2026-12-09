import pickle
import sys
import pygame
import random
from pygame.sprite import Sprite

pygame.init()
pygame.mixer.init()
PlayerBoom = pygame.mixer.Channel(0)
EnemyShoot = pygame.mixer.Channel(1)
PlayerShoot = pygame.mixer.Channel(2)
Game_over = pygame.mixer.Channel(3)
pygame.mixer.music.load('CORE.mp3')
pygame.mixer.music.set_volume(1)
pygame.mixer.music.play(-1)
enemy_shoot = pygame.mixer.Sound('A.wav')
player_shoot = pygame.mixer.Sound('Player_s.mp3')
pygame.mixer.music.set_volume(0.1)
BoomSouth = pygame.mixer.Sound('boom.mp3')
pygame.mixer.music.set_volume(0.1)
screen = pygame.display.set_mode((800, 800))
pygame.display.set_caption("坦克大战")
b_boom = [pygame.image.load('blast1.png').convert_alpha(),
          pygame.image.load('blast2.png').convert_alpha(),
          pygame.image.load('blast3.png').convert_alpha(),
          pygame.image.load('blast4.png').convert_alpha(),
          pygame.image.load('blast5.png').convert_alpha(),
          pygame.image.load('blast6.png').convert_alpha(),
          pygame.image.load('blast7.png').convert_alpha(),
          pygame.image.load('blast8.png').convert_alpha()]
draw = [pygame.image.load('tankD.png').convert_alpha(),
        pygame.image.load('tankL.png').convert_alpha(),
        pygame.image.load('tankR.png').convert_alpha(),
        pygame.image.load('tankU.png').convert_alpha()]
enemy_bullet_draw = (pygame.image.load('enemy_butter.png').convert_alpha())
player_bullet_draw = (pygame.image.load('Au.png').convert_alpha(),
                      pygame.image.load('Ad.png').convert_alpha(),
                      pygame.image.load('Al.png').convert_alpha(),
                      pygame.image.load('Ar.png').convert_alpha())
enemy_draw = [pygame.image.load('enemyD.png').convert_alpha(),
              pygame.image.load('enemyL.png').convert_alpha(),
              pygame.image.load('enemyR.png').convert_alpha(),
              pygame.image.load('enemyU.png').convert_alpha()]
BarrierRock = (pygame.image.load('rock.png').convert_alpha())
class TankBulletGroup(pygame.sprite.Group):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load('ground.png').convert_alpha()
        self.rect = self.image.get_rect(center=(400,400))
    def b(self):
        for sprite in  self.sprites():
            sprite.draw()
            sprite.move()
    def ground(self):
        screen.blit(self.image, self.rect)
class EnemyGroup(pygame.sprite.Group):
    def __init__(self):
        super().__init__()
    def b_new(self):
        for sprite in self.sprites():
            sprite.shoot()
    def enemy_turn(self):
        for sprite in self.sprites():
            sprite.turn()
            sprite.draw()
            sprite.move()
class EnemyBulletGroup(pygame.sprite.Group):
    def __init__(self):
        super().__init__()
    def b(self):
        for sprite in self.sprites():
            sprite.draw()
            sprite.move()
class ExplosiveBarrel(Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load('反坦克地雷.png').convert_alpha()
        self.rect = self.image.get_rect(center=(x, y))
        self.x = x
        self.y = y
class Barrier(Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = BarrierRock
        self.rect = self.image.get_rect(center=(x, y))
class TankMedKit(Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load('血包.png').convert_alpha()
        self.rect = self.image.get_rect(center=(430, 400))
class Tank(Sprite):
    def __init__(self, name, score, x = 400, y = 750, speed=0.5):  # speed值
        self.name = name
        self.hp = score
        self.x = x
        self.y = y
        self.speed = speed
        self.level = 1
        self.old_x = x
        self.old_y = y
        super().__init__()
        self.frames = draw
        self.frame_index = 2
        self.image = self.frames[self.frame_index]
        self.rect = self.image.get_rect(center=(self.x,self.y))

    def move(self):
        p = self.frame_index
        x = self.x
        y = self.y
        return x, y, p
    def draw(self):
        keys = pygame.key.get_pressed()
        x = 0
        y = 0
        if keys[pygame.K_w]:
            x = 0
            y = -self.speed
            if self.speed < 5:
                self.speed = self.speed + 0.001
            self.frame_index = 3
        if keys[pygame.K_s]:
            x = 0
            y = self.speed
            if self.speed < 5:
                self.speed = self.speed + 0.001
            self.frame_index = 0
        if keys[pygame.K_a]:
            x = -self.speed
            y = 0
            if self.speed < 5:
                self.speed = self.speed + 0.001
            self.frame_index = 1
        if keys[pygame.K_d]:
            x = self.speed
            y = 0
            if self.speed < 5:
                self.speed = self.speed + 0.001
            self.frame_index = 2
        if not (keys[pygame.K_d] or keys[pygame.K_a] or keys[pygame.K_s] or keys[pygame.K_w]):
            self.speed = 0.5
        self.image = self.frames[self.frame_index]
        self.rect = self.image.get_rect(center=(self.x, self.y))
        screen.blit(self.image, self.rect)
        if pygame.sprite.spritecollide(self, barrier_group, False):
            self.x = self.old_x
            self.y = self.old_y
            self.speed = 0.5
        if self.x < 770:
            if self.x > 30:
                self.old_x = self.x
                self.x += x
            else:
                self.x = self.old_x
                self.speed = 0.5
        else:
            self.x = self.old_x
            self.speed = 0.5
        if self.y < 770:
            if self.y > 30:
                self.old_y = self.y
                self.y += y
            else:
                self.y = self.old_y
                self.speed = 0.5
        else:
            self.y = self.old_y
            self.speed = 0.5
        self.rect = self.image.get_rect(center=(self.x, self.y))
        screen.blit(self.image, self.rect)
    def __str__(self):
        return f"玩家：{self.name}，HP：{self.hp}，位置：x={self.x}, y={self.y}"
class Enemy(Sprite):
    def __init__(self,x,y):
        super().__init__()
        self.x = x
        self.y = y
        self.dx = 0
        self.dy = 0
        self.old_x = self.x
        self.old_y = self.y
        self.draw_ = enemy_draw
        self.turn_ = 0
        self.time = 0
        self.e_o = 0
        self.image = self.draw_[self.turn_]
        self.rect = self.image.get_rect(center=(self.x,self.y))
    def draw(self):
        self.image = self.draw_[self.turn_]
        self.rect = self.image.get_rect(center=(self.x, self.y))
        screen.blit(self.image, self.rect)
    def tur(self):
        turn_ = random.randint(0, 4)
        if turn_ == 0:
            self.dx, self.dy, self.turn_ = 0, 0.5, turn_  # 下
        elif turn_ == 1:
            self.dx, self.dy, self.turn_ = -0.5, 0, turn_  # 左
        elif turn_ == 2:
            self.dx, self.dy, self.turn_ = 0.5, 0, turn_  # 右
        elif turn_ == 3:
            self.dx, self.dy, self.turn_ = 0, -0.5, turn_  # 上
        else:
            self.dx, self.dy = 0, 0
        self.image = self.draw_[self.turn_]
        screen.blit(self.image, self.rect)
    def turn(self):
        turn_ = random.randint(0, 4)
        if self.e_o > 0:
            self.e_o -= 1
        else:
            if   turn_ == 0:self.dx, self.dy ,self.turn_= 0, 0.5 ,turn_  # 下
            elif turn_ == 1:self.dx, self.dy ,self.turn_= -0.5, 0,turn_  # 左
            elif turn_ == 2:self.dx, self.dy ,self.turn_ = 0.5, 0,turn_  # 右
            elif turn_ == 3:self.dx, self.dy ,self.turn_= 0, -0.5,turn_  # 上
            else:self.dx, self.dy = 0, 0
            self.image = self.draw_[self.turn_]
            screen.blit(self.image, self.rect)
            self.e_o = random.randint(300, 1000)
    def move(self):
        self.rect = self.image.get_rect(center=(self.x, self.y))
        if pygame.sprite.spritecollide(self, barrier_group, False):
            self.x = self.old_x
            self.y = self.old_y
            self.tur()
            return
        if self.x < 770 :
            if self.x > 30:
                self.old_x = self.x
                self.x += self.dx
            else:
                self.x = self.old_x
                self.turn_ = random.randint(0, 2)
                if   self.turn_ == 0:self.dx, self.dy= 0, 0.5  # 下
                elif self.turn_ == 1:self.dx, self.dy= 0.5, 0  # 右
                elif self.turn_ == 2:self.dx, self.dy= 0, -0.5 # 上
                self.draw()
        else:
            self.x = self.old_x
            self.turn_ = random.randint(0, 2)
            if   self.turn_ == 0:self.dx, self.dy= 0, 0.5   # 下
            elif self.turn_ == 1:self.dx, self.dy= -0.5, 0  # 左
            elif self.turn_ == 2:self.dx, self.dy= 0, -0.5  # 上
            self.draw()
        if self.y < 770 :
            if self.y > 30:
                self.old_y = self.y
                self.y += self.dy
            else:
                self.y = self.old_y
                self.turn_ = random.randint(0, 2)
                if   self.turn_ == 0:self.dx, self.dy= -0.5, 0  # 左
                elif self.turn_ == 1:self.dx, self.dy= 0.5, 0   # 右
                elif self.turn_ == 0:self.dx, self.dy= 0, 0.5  # 下
                self.draw()
        else:
            self.y = self.old_y
            self.turn_ = random.randint(0, 2)
            if   self.turn_ == 0:self.dx, self.dy= -0.5, 0 # 左
            elif self.turn_ == 1:self.dx, self.dy= 0.5, 0  # 右
            elif self.turn_ == 2:self.dx, self.dy= 0, -0.5 # 上
            self.draw()
    def shoot(self):
        n = random.randint(0, 500)
        if n == 0:
            n = EnemyBullet(self.x,self.y,self.turn_ )
            enemy_b.add(n)
            EnemyShoot.play(enemy_shoot)
class Bullet(Sprite):
    def __init__(self,x,y,p):
        super().__init__()
        self.x = x
        self.y = y
        self.dx = 0
        self.dy = 0
        self.frames = player_bullet_draw
        self.frame_index = 0
        self.image = self.frames[self.frame_index]
        self.time = 0
        self.boom = 0
        self.rect = self.image.get_rect(center=(self.x, self.y))
        self.turn(p)
    def turn(self,p):
        if   p == 0: self.dx, self.dy, self.frame_index=  0,2,1 # 下
        elif p == 1: self.dx, self.dy, self.frame_index= -2,0,2 # 左
        elif p == 2: self.dx, self.dy, self.frame_index=  2,0,3  # 右
        else: self.dx, self.dy, self.frame_index= 0,-2,0 # 上
    def move(self):
        self.rect = self.image.get_rect(center=(self.x, self.y))
        if pygame.sprite.spritecollide(self, barrier_group, False):
            n_boom = Boom(self.x,self.y)
            boom.add(n_boom)
            PlayerBoom.play(BoomSouth)
            self.kill()
        self.x += self.dx
        self.y += self.dy
    def draw(self):
        self.image = self.frames[self.frame_index]
        self.rect = self.image.get_rect(center=(self.x, self.y))
        screen.blit(self.image, self.rect)
        if 0 > self.x or self.x > 800 or 0 > self.y or self.y > 800: self.kill()
class EnemyBullet(Sprite):
    def __init__(self,x,y,p):
        super().__init__()
        self.x = x
        self.y = y
        self.dx = 0
        self.dy = 0
        self.image = enemy_bullet_draw
        self.rect = self.image.get_rect(center=(self.x, self.y))
        self.turn(p)
    def turn(self,p):
            if   p == 0: self.dx, self.dy = 0, 2  # 下
            elif p == 1: self.dx, self.dy = -2, 0 # 左
            elif p == 2: self.dx, self.dy = 2, 0  # 右
            elif p == 3: self.dx, self.dy = 0, -2 # 上
    def move(self):
        self.rect = self.image.get_rect(center=(self.x, self.y))
        if pygame.sprite.spritecollide(self, barrier_group, False):
            self.kill()
        self.x += self.dx
        self.y += self.dy
    def draw(self):
        self.rect = self.image.get_rect(center=(self.x, self.y))
        screen.blit(self.image, self.rect)
        if 0 > self.x or self.x > 800 or 0 > self.y or self.y > 800: self.kill()
class Boom(Sprite):
    def __init__(self,x,y):
        super().__init__()
        self.frames = b_boom
        self.index = 0
        self.image = self.frames[self.index]
        self.rect = self.image.get_rect(center=(x, y))
        self.animation_speed = 10
        self.frame_count = 0
    def update(self):
        self.frame_count += 1
        if self.frame_count >= self.animation_speed:
            self.frame_count = 0
            self.index += 1
            if self.index >= len(self.frames):
                self.kill()
            else:
                self.image = self.frames[self.index]


name = 'R'
hp = 3
speed = 5
pygame.init()
clock = pygame.time.Clock()


# 游戏主循环
kill = 0
score = 3
ExplosiveBarrel_group = pygame.sprite.Group()
barrier_group = pygame.sprite.Group()
Tank_medKit = pygame.sprite.Group()
barrier1 = Barrier(650,200)
barrier2 = Barrier(330,450)
barrier3 = Barrier(690,440)
barrier4 = Barrier(550,440)
barrier5 = Barrier(200,260)
barrier6 = Barrier(600,600)
barrier7 = Barrier(200,500)
barrier8 = Barrier(209,660)
barrier9 = Barrier(420,190)
barrier_group.add(barrier1, barrier2, barrier3, barrier4,barrier5,barrier6,barrier7,barrier8,barrier9)
player_bullet = TankBulletGroup()
player = pygame.sprite.Group()
boom = pygame.sprite.Group()
enemy_b = EnemyBulletGroup()
enemy = EnemyGroup()
tank = Tank(name, hp)
player.add(tank)
x,y,p = tank.move()
butter = Bullet(x,y,p)
enemy1 = Enemy(50,50)
enemy2 = Enemy(50,50)
enemy3 = Enemy(50,50)
enemy4 = Enemy(50,50)
enemy.add(enemy1,enemy2,enemy3,enemy4)
font = pygame.font.SysFont("SimHei", 36)
b_o = 0
e_o = 0
m_o = random.randint(5000, 20000)
bar = 0
bullet_shoot = "按P发射"
E_shoot = "按L埋下"
running = True

while running:
    # 处理事件
    player_bullet.ground()
    barrier_group.draw(screen)
    Tank_medKit.draw(screen)
    ExplosiveBarrel_group.draw(screen)
    keys = pygame.key.get_pressed()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    if m_o > 1:
        m_o -= 1
    elif len(Tank_medKit) == 0:
        TankMedKit1 = TankMedKit()
        Tank_medKit.add(TankMedKit1)
        m_o = random.randint(5000, 20000)
    if b_o > 0:
        b_o -= 1
        bullet_shoot = b_o // 10
    elif keys[pygame.K_p]:
        bullet_shoot = "按P发射"
        player_bullet.add(Bullet(x,y,p))
        PlayerShoot.play(player_shoot)
        b_o = 1500
    else:
        bullet_shoot = "按P发射"

    if bar > 0:
        bar -= 1
        E_shoot = bar // 10
    elif keys[pygame.K_l]:
        E_shoot = "按L埋下"
        ExplosiveBarrel_group.add(ExplosiveBarrel(x,y))
        bar = 2000
    else:
        E_shoot = "按L埋下"
    enemy.b_new()
    enemy_b.b()
    enemy.enemy_turn()
    player_bullet.b()
    x,y,p = tank.move()
    tank.draw()
    boom.update()
    boom.draw(screen)
    score_text = font.render(f"HP: {score}", True, (0,255,0))
    score_rect = score_text.get_rect(topleft=(10,7))
    screen.blit(score_text, score_rect)
    score_text = font.render(f"kill: {kill}", False, (255,0,0))
    score_rect = score_text.get_rect(topleft=(10,35))
    screen.blit(score_text, score_rect)
    score_text = font.render(f"导弹: {bullet_shoot}", False, (0,0,255))
    score_rect = score_text.get_rect(topleft=(5,75))
    screen.blit(score_text, score_rect)
    score_text = font.render(f"地雷: {E_shoot}", False, (0,0,255))
    score_rect = score_text.get_rect(topleft=(5,115))
    screen.blit(score_text, score_rect)
    pygame.sprite.groupcollide(boom, enemy_b, False,True)
    b_e = pygame.sprite.groupcollide(boom,enemy,False,True)
    hits = pygame.sprite.groupcollide(player_bullet, enemy, False,True)
    b_b = pygame.sprite.groupcollide(player_bullet,enemy_b, False,True)
    hp_down = pygame.sprite.groupcollide(player,enemy_b, False,True)
    hp_up = pygame.sprite.groupcollide(player,Tank_medKit, False,True)
    ExplosiveBarrelBoom_enemy = pygame.sprite.groupcollide(ExplosiveBarrel_group,enemy, False,False)
    #ExplosiveBarrelBoom_boom = pygame.sprite.groupcollide(ExplosiveBarrel_group, boom, False, False)
    if hp_down:
        if score <= 1:
            over = 1000
            font = pygame.font.SysFont("SimHei", 100)
            over_sound = pygame.mixer.Sound('game_over.mp3')
            PlayerBoom.play(over_sound)
            while True:
                if over >= 1:
                    score_text = font.render("GAME OVER", True, (255,0,0))
                    score_rect = score_text.get_rect(topleft=(200,400))
                    screen.blit(score_text, score_rect)
                    over -= 1
                    pygame.display.flip()  # 更新屏幕
                    clock.tick(500)  # 控制帧率
                    screen.fill((0, 0, 0))
                else:
                    pygame.quit()
                    sys.exit()
        else:
            for play,enem_b in hp_down.items():
                n_boom = Boom(play.x, play.y)
                boom.add(n_boom)
                PlayerBoom.play(BoomSouth)
                score -= 1
    if hp_up:
        score += 1
    if hits:
        for bullet ,enem in hits.items():
            n_boom = Boom(bullet.x,bullet.y)
            boom.add(n_boom)
            PlayerBoom.play(BoomSouth)
            bullet.kill()
            kill += 1
    if ExplosiveBarrelBoom_enemy:
        for boom_, enem in ExplosiveBarrelBoom_enemy.items():
            n_boom = Boom(boom_.x, boom_.y)
            boom.add(n_boom)
            PlayerBoom.play(BoomSouth)
            boom_.kill()
    # if ExplosiveBarrelBoom_boom:
    #     for explosive, boom_ in ExplosiveBarrelBoom_boom.items():
    #         n_boom = Boom(explosive.x, explosive.y)
    #         boom.add(n_boom)
    #         PlayerBoom.play(BoomSouth)
    #         explosive.kill()
    if b_b:
        for bullet ,enem in b_b.items():
            n_boom = Boom(bullet.x,bullet.y)
            boom.add(n_boom)
            PlayerBoom.play(BoomSouth)
            bullet.kill()
    if b_e:
        kill += 1
    if len(enemy) == 0:
        enemy1 = Enemy(50,50)
        enemy2 = Enemy(750,50)
        enemy3 = Enemy(50,750)
        enemy4 = Enemy(750,750)
        enemy.add(enemy1, enemy2, enemy3, enemy4)
        e_o = 0
    pygame.display.flip()  # 更新屏幕
    clock.tick(500)  # 控制帧率
    screen.fill((0, 0, 0))
pygame.quit()
sys.exit()
