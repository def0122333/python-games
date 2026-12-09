def shoot_game_Normal():
    import pygame
    import sys
    from pygame.sprite import Sprite
    import random

    pygame.init()
    pygame.mixer.music.load('太空大战.mp3')
    pygame.mixer.music.set_volume(1)
    pygame.mixer.music.play(-1)
    screen = pygame.display.set_mode((800, 600))
    clock = pygame.time.Clock()
    enemyBoom = pygame.mixer.Channel(0)
    ShootA = pygame.mixer.Channel(1)
    ShootB = pygame.mixer.Channel(2)
    BoomSouth = pygame.mixer.Sound('boom.mp3')
    shoot = pygame.mixer.Sound('A.wav')
    playera_picture = pygame.image.load('spaceship_small_blue.png').convert_alpha()
    playerb_picture = pygame.image.load('spaceship_small_red.png').convert_alpha()
    butter_picture = pygame.image.load('enemy_butter.png').convert_alpha()
    enemy_picture = pygame.image.load('enemy_ship.png').convert_alpha()
    b_picture = pygame.image.load('gray_circle.png').convert_alpha()
    b_boom = [pygame.image.load('blast1.png').convert_alpha(),
              pygame.image.load('blast2.png').convert_alpha(),
              pygame.image.load('blast3.png').convert_alpha(),
              pygame.image.load('blast4.png').convert_alpha(),
              pygame.image.load('blast5.png').convert_alpha(),
              pygame.image.load('blast6.png').convert_alpha(),
              pygame.image.load('blast7.png').convert_alpha(),
              pygame.image.load('blast8.png').convert_alpha()]


    class TankButterGroup(pygame.sprite.Group):
        def __init__(self):
            super().__init__()
            self.image = pygame.image.load('太空背景.png').convert_alpha()
            self.rect = self.image.get_rect(center=(400,300))

        def butter(self):
            for sprite in self.sprites():
                sprite.move()
                sprite.draw()
        def ground(self):
            screen.blit(self.image, self.rect)

    class EnemyGroup(pygame.sprite.Group):
        def __init__(self):
            super().__init__()

        def enemy(self):
            for sprite in self.sprites():
                sprite.draw()


    class BGroup(pygame.sprite.Group):
        def __init__(self):
            super().__init__()

        def b(self):
            for sprite in self.sprites():
                sprite.move()
                sprite.draw()

    class TrailParticle:
        """表示拖尾中的一个粒子"""

        def __init__(self, x, y):
            self.x = x
            self.y = y
            # 给粒子一个随机的初速度，模拟扩散效果
            self.vx = random.uniform(-0.5, 0.5)
            self.vy = random.uniform(-0.5, 0.5)
            self.lifetime = 20  # 粒子存活的帧数
            self.max_lifetime = self.lifetime
            self.size = random.randint(2, 5)
            self.color = (255, 10, 10)  # 浅蓝色，类似能量轨迹

        def update(self):
            self.x += self.vx
            self.y += self.vy
            self.lifetime -= 1  # 生命周期递减

        def draw(self, screen):
            # 计算透明度，随着生命减少而变透明
            alpha = int(255 * (self.lifetime / self.max_lifetime))
            # 使用支持透明度的Surface绘制粒子[1](@ref)
            particle_surface = pygame.Surface((self.size * 2, self.size * 2), pygame.SRCALPHA)
            pygame.draw.circle(
                particle_surface,
                (*self.color, alpha),  # 设置带透明度的颜色
                (self.size, self.size),
                self.size
            )
            screen.blit(particle_surface, (int(self.x - self.size), int(self.y - self.size)))

        def is_alive(self):
            return self.lifetime > 0

    class TrailParticleSystem:
        """管理拖尾粒子的系统"""

        def __init__(self):
            self.particles = []

        def emit(self, x, y):
            """在给定位置发射新的粒子"""
            # 每帧可以发射多个粒子，这里发射1个，你可以调整
            for _ in range(1):
                self.particles.append(TrailParticle(x, y))

        def update(self):
            """更新所有粒子，移除已经消亡的"""
            for particle in self.particles:
                particle.update()
            self.particles = [p for p in self.particles if p.is_alive()]

        def draw(self, screen):
            """绘制所有粒子"""
            for particle in self.particles:
                particle.draw(screen)


    class PlayerA(Sprite):
        def __init__(self):
            super().__init__()
            self.angle = 0
            self.original_image = playera_picture
            self.image = pygame.transform.rotate(self.original_image, self.angle)
            self.rect = self.image.get_rect(center=(20, 20))
            self.original_center = self.rect.center
            self.min_angle = -90
            self.max_angle = 0

        def rotate(self):
            keys = pygame.key.get_pressed()
            if keys[pygame.K_w]:
                self.angle += 0.2
            if keys[pygame.K_s]:
                self.angle -= 0.2

            self.angle = max(self.min_angle, min(self.angle, self.max_angle))
            self.image = pygame.transform.rotate(self.original_image, self.angle)
            self.rect = self.image.get_rect(center=self.original_center)

        def draw(self):
            screen.blit(self.image, self.rect)


    class PlayerB(Sprite):
        def __init__(self):
            super().__init__()
            self.angle = 0
            self.original_image = playerb_picture
            self.image = pygame.transform.rotate(self.original_image, self.angle)
            self.rect = self.image.get_rect(center=(780, 20))
            self.original_center = self.rect.center
            self.min_angle = 0
            self.max_angle = 90

        def rotate(self):
            keys = pygame.key.get_pressed()
            if keys[pygame.K_DOWN]:
                self.angle += 0.2
            if keys[pygame.K_UP]:
                self.angle -= 0.2

            self.angle = max(self.min_angle, min(self.angle, self.max_angle))
            self.image = pygame.transform.rotate(self.original_image, self.angle)
            self.rect = self.image.get_rect(center=self.original_center)

        def draw(self):
            screen.blit(self.image, self.rect)


    class Enemy(Sprite):
        def __init__(self, y):
            super().__init__()
            self.x = 900
            self.y = y
            self.dx = random.randint(300, 1000) / 1000
            self.draw_ = enemy_picture
            self.rect = self.draw_.get_rect(center=(self.x, self.y))
            self.health = 4  # 添加生命值属性
            self.flash_timer = 0  # 闪烁计时器
            self.visible = True  # 控制是否可见

        def draw(self):
            # 处理闪烁效果
            if self.flash_timer > 0:
                self.flash_timer -= 1
                # 闪烁效果：每2帧切换一次可见性
                self.visible = (self.flash_timer // 3) % 2 == 0
            else:
                self.visible = True

            self.x -= self.dx
            if self.x <= -100:  # 飞出屏幕左侧时移除
                self.kill()

            self.rect = self.draw_.get_rect(center=(self.x, self.y))

            # 只在可见时绘制敌人
            if self.visible:
                screen.blit(self.draw_, self.rect)

            # 绘制生命条（可选，便于调试）
            health_width = 40
            health_height = 5
            health_bg_rect = pygame.Rect(self.x - health_width // 2, self.y - 40, health_width, health_height)
            health_rect = pygame.Rect(self.x - health_width // 2, self.y - 40, health_width * (self.health / 4),
                                      health_height)
            pygame.draw.rect(screen, (255, 0, 0), health_bg_rect)  # 红色背景
            pygame.draw.rect(screen, (0, 255, 0), health_rect)  # 绿色生命值

        def hit(self):
            """敌人被击中时调用"""
            hurt(self.x, self.y)
            if self.health > 0:
                self.health -= 1
                self.flash_timer = 30

            if self.health <= 0:
                # 创建爆炸效果
                n_boom = Boom(self.x, self.y)
                boom.add(n_boom)
                enemyBoom.play(BoomSouth)
                self.kill()  # 生命值为0时移除敌人
                return True  # 返回True表示敌人被摧毁
            return False  # 返回False表示敌人还活着


    class ButterA(Sprite):
        def __init__(self, angle):
            super().__init__()
            self.angle = angle
            self.x, self.y = 20, 20
            self.gravity = 0
            self.original_image = butter_picture
            self.image = pygame.transform.rotate(self.original_image, self.angle)
            self.rect = self.image.get_rect(center=(self.x, self.y))
            self.original_center = self.rect.center
            self.trail_system = TrailParticleSystem()

        def move(self):
            self.image = pygame.transform.rotate(self.original_image, self.angle)
            self.rect = self.image.get_rect(center=(self.x, self.y))
            self.x += (self.angle + 90) / 30
            self.y += -self.angle / 30
            self.y += self.gravity
            self.gravity += 0.005
            self.trail_system.emit(self.x, self.y)

        def draw(self):
            self.trail_system.update()
            self.trail_system.draw(screen)
            screen.blit(self.image, self.rect)
            if 0 > self.x or self.x > 800 or self.y > 600:
                self.kill()
    class ButterB(Sprite):
        def __init__(self, angle):
            super().__init__()
            self.angle = angle
            self.x, self.y = 780, 20
            self.gravity = 0
            self.original_image = butter_picture
            self.image = pygame.transform.rotate(self.original_image, self.angle)
            self.rect = self.image.get_rect(center=(self.x, self.y))
            self.original_center = self.rect.center
            self.trail_system = TrailParticleSystem()

        def move(self):
            self.image = pygame.transform.rotate(self.original_image, self.angle)
            self.rect = self.image.get_rect(center=(self.x, self.y))
            self.x -= (90 - self.angle) / 30
            self.y += self.angle / 30
            self.y += self.gravity
            self.gravity += 0.005
            self.trail_system.emit(self.x, self.y)

        def draw(self):
            self.trail_system.update()
            self.trail_system.draw(screen)
            screen.blit(self.image, self.rect)
            if 0 > self.x or self.x > 800 or self.y > 600:
                self.kill()


    class Ba(Sprite):
        def __init__(self, angle):
            super().__init__()
            self.angle = angle
            self.x, self.y = 20, 20
            self.gravity = 0
            self.original_image = b_picture
            self.image = pygame.transform.rotate(self.original_image, self.angle)
            self.rect = self.image.get_rect(center=(self.x, self.y))
            self.original_center = self.rect.center

        def move(self):
            self.image = pygame.transform.rotate(self.original_image, self.angle)
            self.rect = self.image.get_rect(center=(self.x, self.y))
            self.x += self.angle + 90
            self.y += -self.angle
            self.y += self.gravity
            self.gravity += 5

        def draw(self):
            screen.blit(self.image, self.rect)
            if 0 > self.x or self.x > 800 or 0 > self.y or self.y > 600:
                self.kill()


    class Bb(Sprite):
        def __init__(self, angle):
            super().__init__()
            self.angle = angle
            self.x, self.y = 780, 20
            self.gravity = 0
            self.original_image = b_picture
            self.image = pygame.transform.rotate(self.original_image, self.angle)
            self.rect = self.image.get_rect(center=(self.x, self.y))
            self.original_center = self.rect.center

        def move(self):
            self.image = pygame.transform.rotate(self.original_image, self.angle)
            self.rect = self.image.get_rect(center=(self.x, self.y))
            self.x -= (90 - self.angle)
            self.y += self.angle
            self.y += self.gravity
            self.gravity += 5

        def draw(self):
            screen.blit(self.image, self.rect)
            if 0 > self.x or self.x > 800 or 0 > self.y or self.y > 600:
                self.kill()


    class Boom(Sprite):
        def __init__(self, x, y):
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

    class DamageText(Sprite):
        def __init__(self, x, y, damage=-1):
            super().__init__()
            self.x = x
            self.y = y
            self.damage = damage
            self.font = pygame.font.SysFont("SimHei", 30)
            self.image = self.font.render(str(damage), True, (255, 215, 0))
            self.rect = self.image.get_rect(center=(x, y))
            self.lifetime =200
            self.x_ = random.uniform(-1,0.1)
            self.y_ = 2
            self.alpha = 255  # 透明度控制
            self.fade_speed = 2.25  # 淡出速度

        def update(self):
            self.lifetime -= 1
            if self.lifetime <= 0:
                self.kill()
            else:
                self.x += self.x_
                self.y -= self.y_
                self.y_ -= 0.02
                self.rect.center = (self.x, self.y)

                # 淡出效果
                if self.lifetime < 100:  # 后半段开始淡出
                    self.alpha = max(0, self.alpha - self.fade_speed)
                    self.image.set_alpha(self.alpha)

        def draw(self, screen):
            screen.blit(self.image, self.rect)


    playera = PlayerA()
    playerb = PlayerB()
    buttera_group = TankButterGroup()
    butterb_group = TankButterGroup()
    enemy_group = EnemyGroup()
    damage_text_group = pygame.sprite.Group()
    boom = pygame.sprite.Group()
    font = pygame.font.SysFont("SimHei", 100)
    font_chose = pygame.font.SysFont("SimHei", 50)
    buttera_clock = 0
    butterb_clock = 0
    enemy_clock = 10
    die_clock = 0
    b_group = BGroup()
    A_kill = 0
    B_kill = 0
    B_kill_size = 10
    B_size = 725
    def hurt(x, y):
        damage_text = DamageText(x, y, -1)
        damage_text_group.add(damage_text)
    t = True
    while t:
        keys = pygame.key.get_pressed()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        buttera_group.ground()
        score_text = font.render("太空射击(一般)", True, (0,0,255))
        score_rect = score_text.get_rect(topleft=(100,200))
        screen.blit(score_text, score_rect)
        score_text = font_chose.render("单人模式(A)", True, (0,0,255))
        score_rect = score_text.get_rect(topleft=(100,400))
        screen.blit(score_text, score_rect)
        score_text = font_chose.render("双人模式(B)", True, (0,0,255))
        score_rect = score_text.get_rect(topleft=(450,400))
        screen.blit(score_text, score_rect)

        if keys[pygame.K_a]:
            AorB = 'A'
            t = False
        if keys[pygame.K_b]:
            AorB = 'B'
            t = False
        pygame.display.flip()
        clock.tick(500)
        screen.fill((0, 0, 0))

    font = pygame.font.SysFont("SimHei", 20)

    while True:
        keys = pygame.key.get_pressed()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        if keys[pygame.K_d] and buttera_clock <= 0:
            butter_a = ButterA(playera.angle)
            buttera_group.add(butter_a)
            ShootA.play(shoot)
            buttera_clock = 100
        else:
            buttera_clock -= 1

        if keys[pygame.K_LEFT] and butterb_clock <= 0 and AorB == 'B':
            butter_b = ButterB(playerb.angle)
            butterb_group.add(butter_b)
            ShootB.play(shoot)
            butterb_clock = 70
        else:
            butterb_clock -= 1

        if enemy_clock <= 0:
            enemy = Enemy(random.randint(300, 540))
            enemy_group.add(enemy)
            enemy_clock = random.randint(10, 200)
        else:
            enemy_clock -= 1

        # 检测子弹和敌人的碰撞
        hits_a = pygame.sprite.groupcollide(buttera_group, enemy_group, True, False)
        if AorB == 'B':
            hits_b = pygame.sprite.groupcollide(butterb_group, enemy_group, True, False)

        # 处理碰撞结果
        for bullet, enemies in hits_a.items():
            for enemy in enemies:
                e = enemy.hit()  # 调用敌人的hit方法
                if e == True :A_kill += 1

        if AorB == 'B':
            for bullet, enemies in hits_b.items():
                for enemy in enemies:
                    e = enemy.hit()  # 调用敌人的hit方法
                    bullet.kill()  # 移除子弹
                    if e == True :B_kill += 1

        # 更新和绘制所有对象
        buttera_group.ground()
        buttera_group.butter()
        playera.rotate()
        playera.draw()
        ba = Ba(playera.angle)
        b_group.add(ba)
        damage_text_group.update()
        damage_text_group.draw(screen)
        if AorB == 'B':
            butterb_group.butter()
            playerb.rotate()
            playerb.draw()
            bb = Bb(playerb.angle)
            b_group.add(bb)
        enemy_group.enemy()
        boom.update()
        boom.draw(screen)
        b_group.b()

        score_text = font.render(f"kill: {A_kill}", False, (0,0,255))
        score_rect = score_text.get_rect(topleft=(5,45))
        screen.blit(score_text, score_rect)

        if AorB == 'B':
            if B_kill >= B_kill_size:
                B_size -= 10
                B_kill_size *= 10
            score_text = font.render(f"kill: {B_kill}", False, (255,0,0))
            score_rect = score_text.get_rect(topleft=(B_size,45))
            screen.blit(score_text, score_rect)

        pygame.display.flip()
        clock.tick(500)
        screen.fill((0, 0, 0))