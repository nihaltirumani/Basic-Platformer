import pygame
from sys import exit

class Player:
    def __init__(self, x, y):
        self.spawnx = x
        self.spawny = y
        self.spawn_level = level_no
        self.rect = pygame.Rect(self.spawnx, self.spawny, 25, 50)
        self.jump_height = 15
        self.walking_speed = 7
        self.gravity = .98
        self.friction = 0.5
        self.speedx = 0 
        self.speedy = 0
        self.ground_touch = 0

    def update(self, screen, keys, platforms):
        self.controls(keys)
        self.movement_and_collision(platforms)
        self.draw(screen)

    def draw(self, screen):
        pygame.draw.rect(screen, (240, 81, 81), self.rect)

    def kill(self):
        global level_no

        if level_no != self.spawn_level:
            level_no = self.spawn_level

        self.rect.x, self.rect.y = self.spawnx, self.spawny
        self.speedy = 0 

    def controls(self, keys):
        if (keys[pygame.K_w] or keys[pygame.K_UP] or keys[pygame.K_SPACE]) and self.ground_touch:
            self.speedy = -self.jump_height
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.speedx = -self.walking_speed
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.speedx = self.walking_speed
        # if keys[pygame.K_s] or keys[pygame.K_DOWN]:
        #     self.rect.height = 25
        # else:
        #     self.rect.height = 50

    def movement_and_collision(self, platforms):
        global level_no

        self.rect.x += self.speedx
        for platform in platforms: 
            if self.rect.colliderect(platform.rect):
                if self.speedx < 0:
                    self.speedx = 0
                    self.rect.left = platform.rect.right

                elif self.speedx > 0:
                    self.speedx = 0
                    self.rect.right = platform.rect.left
        
        self.ground_touch = 0
        self.rect.y += self.speedy
        for platform in platforms:
            if self.rect.colliderect(platform.rect):
                if self.speedy > 0:
                    self.speedy = 0
                    self.rect.bottom = platform.rect.top
                    self.ground_touch = 1
                elif self.speedy < 0:
                    self.speedy = 0
                    self.rect.top = platform.rect.bottom  

        if self.rect.right < 0 and level_no > 1:
            level_no -= 1
            self.rect.x = WIDTH - self.rect.width
        if self.rect.left > WIDTH and level_no < len(levels):
            level_no += 1
            self.rect.x = self.rect.width
            
        if self.rect.bottom > HEIGHT + self.rect.height:
            self.kill()

        self.speedy += self.gravity
        self.speedx *= self.friction
        if abs(self.speedx) < 0.1:
            self.speedx = 0

class Platform:
    def __init__(self, x, y, width, height):
        self.rect = pygame.Rect(x, y, width, height)

    def update(self, screen):
        self.draw(screen)

    def draw(self, screen):
        pygame.draw.rect(screen, (105, 184, 72), self.rect)

class Coin:
    def __init__(self, x, y):
        self.radius = 16
        self.rect = pygame.Rect(x, y, self.radius * 2, self.radius * 2)
    
    def update(self, screen):
        self.draw(screen)

    def draw(self, screen):
        pygame.draw.circle(screen, "gold", self.rect.topleft, self.radius)

class Danger:
    def __init__(self, x, y, width, height):
        self.rect = pygame.Rect(x, y, width, height)

    def update(self, screen):
        self.draw(screen)

    def draw(self, screen):
        pygame.draw.rect(screen, (255, 0, 0), self.rect)

class CheckPoint:
    def __init__(self, x, y):
        self.x = x 
        self.y = y
        self.rect = pygame.Rect(self.x, self.y, 50, 50)

    def update(self, screen):
        self.draw(screen)

    def draw(self, screen):
        pygame.draw.rect(screen, (165, 207, 131), self.rect)

pygame.init()

WIDTH = 800
HEIGHT = 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Basic Platformer")
clock = pygame.time.Clock()
font1 = pygame.font.Font(None, 30)

coins_counter = font1.render("0", True, (255, 255, 255))
coins_counter_rect = coins_counter.get_rect(topleft = (10, 10))

debug_text = font1.render("", True, (255, 255, 255))
debug_text_rect = debug_text.get_rect(topleft = (10, 40))

level_no = 1

player = Player(25, 300)
coins = 0


levels = [

# LEVEL 1 - INTRODUCTION
[
    [
        Platform(-100, 350, 1000, 50),

        Platform(150, 280, 120, 20),
        Platform(350, 230, 120, 20),
        Platform(550, 180, 120, 20),
    ],

    [
        Coin(200, 240),
        Coin(400, 190),
        Coin(600, 140),
    ],

    [
    ],

    [
        CheckPoint(360, 170)
    ]
],


# LEVEL 2 - STAIRS
[
    [
        Platform(-100, 350, 1000, 50),

        Platform(80, 300, 100, 20),
        Platform(200, 260, 100, 20),
        Platform(320, 220, 100, 20),
        Platform(440, 180, 100, 20),
        Platform(560, 140, 100, 20),
    ],

    [
        Coin(120, 260),
        Coin(240, 220),
        Coin(360, 180),
        Coin(480, 140),
        Coin(600, 100),
    ],

    [
        Danger(300, 340, 100, 10)
    ],

    [
        CheckPoint(450, 120)
    ]
],


# LEVEL 3 - SPLIT PATH
[
    [
        Platform(-100, 350, 1000, 50),

        Platform(120, 270, 120, 20),
        Platform(320, 270, 120, 20),
        Platform(520, 270, 120, 20),

        Platform(220, 170, 120, 20),
        Platform(420, 120, 120, 20),
    ],

    [
        Coin(160, 230),
        Coin(360, 230),
        Coin(560, 230),

        Coin(260, 130),
        Coin(460, 80),
    ],

    [
        Danger(250, 340, 120, 10),
        Danger(450, 340, 120, 10),
    ],

    [
        CheckPoint(440, 60)
    ]
],


# LEVEL 4 - TOWER
[
    [
        Platform(-100, 350, 1000, 50),

        Platform(80, 300, 70, 15),
        Platform(200, 250, 70, 15),
        Platform(320, 200, 70, 15),
        Platform(440, 150, 70, 15),
        Platform(560, 100, 70, 15),
        Platform(680, 50, 70, 15),
    ],

    [
        Coin(105, 260),
        Coin(225, 210),
        Coin(345, 160),
        Coin(465, 110),
        Coin(585, 60),
        Coin(705, 10),
    ],

    [
        Danger(150, 340, 100, 10),
        Danger(400, 340, 100, 10),
        Danger(650, 340, 100, 10),
    ],

    [
        CheckPoint(450, 90)
    ]
],


# LEVEL 5 - PRECISION JUMPS
[
    [
        Platform(-100, 350, 1000, 50),

        Platform(120, 280, 50, 15),
        Platform(240, 240, 50, 15),
        Platform(360, 200, 50, 15),
        Platform(480, 160, 50, 15),
        Platform(600, 120, 50, 15),
        Platform(720, 80, 50, 15),
    ],

    [
        Coin(135, 240),
        Coin(255, 200),
        Coin(375, 160),
        Coin(495, 120),
        Coin(615, 80),
        Coin(735, 40),
    ],

    [
        Danger(180, 340, 120, 10),
        Danger(420, 340, 120, 10),
        Danger(620, 340, 120, 10),
    ],

    [
        CheckPoint(500, 100)
    ]
],


# LEVEL 6 - FINAL CHALLENGE
[
    [
        Platform(-100, 350, 1000, 50),

        Platform(80, 280, 80, 15),
        Platform(200, 220, 80, 15),
        Platform(320, 280, 80, 15),
        Platform(440, 180, 80, 15),
        Platform(560, 120, 80, 15),
        Platform(680, 60, 80, 15),

        Platform(500, 250, 60, 15),
        Platform(620, 200, 60, 15),
    ],

    [
        Coin(110, 240),
        Coin(230, 180),
        Coin(350, 240),
        Coin(470, 140),
        Coin(590, 80),
        Coin(710, 20),

        Coin(520, 210),
        Coin(640, 160),
    ],

    [
        Danger(150, 340, 80, 10),
        Danger(280, 340, 80, 10),
        Danger(410, 340, 80, 10),
        Danger(540, 340, 80, 10),
        Danger(670, 340, 80, 10),

        Danger(520, 240, 20, 10),
        Danger(640, 190, 20, 10),
    ],

    [
        CheckPoint(350, 220),
        CheckPoint(700, 0)
    ]
]

]

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    screen.fill((130, 178, 255))

    keys = pygame.key.get_pressed()

    for platform in levels[level_no - 1][0]:
        platform.update(screen)
    for coin in levels[level_no - 1][1].copy():
        if coin.rect.colliderect(player.rect):
            coins += 1
            levels[level_no - 1][1].remove(coin)
        else:
            coin.draw(screen)
    for danger in levels[level_no - 1][2]:
        if danger.rect.colliderect(player.rect):
            player.kill()
        danger.draw(screen)
    for check_point in levels[level_no - 1][3]:
        if check_point.rect.colliderect(player.rect):
            player.spawnx, player.spawny = check_point.x, check_point.y
            player.spawn_level = level_no
        check_point.draw(screen)

    player.update(screen, keys, levels[level_no - 1][0])

    coins_counter = font1.render(f"Coins: {coins}", True, (255, 255, 255))
    coins_counter_rect = coins_counter.get_rect(topleft = (10, 10))
    # debug_text = font1.render(f"{player.spawnx, player.spawny}", True, (255, 255, 255))
    # debug_text_rect = debug_text.get_rect(topleft = (10, 40))

    screen.blit(coins_counter, coins_counter_rect)
    # screen.blit(debug_text, debug_text_rect)

    pygame.display.update()
    clock.tick(60)
