import pygame
from random import randint


class Sprite:
    def __init__(self, center, image):
        self.image = image
        self.rect = self.image.get_frect()
        self.rect.center = center

    def render(self):
        surface.blit(self.image, self.rect)


class Player(Sprite):
    def __init__(self, center, image, speed, health):
        super().__init__(center, image)
        self.speed = speed
        self.health = health

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.rect.x -= self.speed
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.rect.x += self.speed


class Bullet(Sprite):
    def __init__(self, center, image, speed, damage):
        super().__init__(center, image)
        self.speed = speed
        self.damage = damage

    def update(self):
        self.rect.y -= self.speed


class Enemy(Sprite):
    def __init__(self, center, image, speed, health):
        super().__init__(center, image)
        self.speed = speed
        self.health = health

    def update(self):
        self.rect.y += self.speed


pygame.init()

window = pygame.Window("Стрелялка", (700, 500))
surface = window.get_surface()
clock = pygame.Clock()

background_image = pygame.image.load("galaxy.jpg").convert_alpha()
background_image = pygame.transform.scale(background_image, [700, 500])

bullet_image = pygame.image.load("bullet.png").convert_alpha()
bullet_image = pygame.transform.scale(bullet_image, [10, 20])

enemy_image = pygame.image.load("ufo.png").convert_alpha()
enemy_image = pygame.transform.scale(enemy_image, [100, 80])

player_image = pygame.image.load("rocket.png").convert_alpha()
player_image = pygame.transform.scale(player_image, [80, 100])
player = Player((350, 450), player_image, 7, 10)

enemies = []
bullets = []
running = True
for y in range(-100, -600, -100):
    x = randint(100, 600)
    enemy = Enemy([x, y], enemy_image, randint(100, 400) / 100, 1)
    enemies.append(enemy)

while running:
    for event in pygame.event.get():
        if event.type == pygame.WINDOWCLOSE:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bullet = Bullet(player.rect.center, bullet_image, 10, 1)
                bullets.append(bullet)

    player.update()
    for bullet in bullets:
        bullet.update()
        if bullet.rect.bottom <= 0:
            bullets.remove(bullet)
    for enemy in enemies:
        enemy.update()
        if enemy.rect.top >= 500 or enemy.rect.colliderect(player.rect):
            enemies.remove(enemy)
            x = randint(100, 600)
            enemy = Enemy([x, -100], enemy_image, randint(100, 400) / 100, 1)
            enemies.append(enemy)
            if enemy.rect.colliderect(player.rect):
                player.health -= 1

    for bullet in bullets:
        for enemy in enemies:
            if bullet.rect.colliderect(enemy.rect):
                bullets.remove(bullet)
                enemy.health -= bullet.damage
                if enemy.health <= 0:
                    enemies.remove(enemy)
                    x = randint(100, 600)
                    enemy = Enemy([x, -100], enemy_image, randint(100, 400) / 100, 1)
                    enemies.append(enemy)
                break

    surface.fill("purple")
    surface.blit(background_image, (0, 0))
    for bullet in bullets:
        bullet.render()
    for enemy in enemies:
        enemy.render()
    player.render()
    window.flip()

    clock.tick(60)