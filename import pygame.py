import pygame
import random
import math

# Başlatma
pygame.init()
width, height = 800, 600
screen = pygame.display.set_mode((width, height))
clock = pygame.time.Clock()


class Particle:
    def __init__(self):
        self.x = random.randint(0, width)
        self.y = random.randint(0, height)
        self.vx = random.uniform(-1, 1)
        self.vy = random.uniform(-1, 1)

    def move(self, mouse_pos):
        # Antigravity Mantığı: Fare yaklaştıkça ters yöne itme
        dx = self.x - mouse_pos[0]
        dy = self.y - mouse_pos[1]
        dist = math.hypot(dx, dy)

        if dist < 150:  # Etki alanı
            self.vx += dx / dist * 0.5
            self.vy += dy / dist * 0.5

        self.x += self.vx
        self.y += self.vy

        # Ekran sınırları kontrolü
        if self.x < 0 or self.x > width: self.vx *= -1
        if self.y < 0 or self.y > height: self.vy *= -1


# Ana Döngü
particles = [Particle() for _ in range(50)]
running = True
while running:
    screen.fill((20, 20, 30))  # Koyu modern tema
    mouse_p = pygame.mouse.get_pos()

    for p in particles:
        p.move(mouse_p)
        pygame.draw.circle(screen, (0, 255, 200), (int(p.x), int(p.y)), 4)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    pygame.display.flip()
    clock.tick(60)

pygame.quit()