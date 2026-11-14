import pygame

pygame.init()
screen = pygame.display.set_mode((600, 600))
pygame.display.set_caption("Krizic-kruzic")

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((95, 119, 212))
    # Grid
    pygame.draw.line(screen, (0, 0, 0), (30, 200), (570, 200), 10)
    pygame.draw.line(screen, (0, 0, 0), (30, 400), (570, 400), 10)
    pygame.draw.line(screen, (0, 0, 0), (200, 30), (200, 570), 10)
    pygame.draw.line(screen, (0, 0, 0), (400, 30), (400, 570), 10)

    # Krizic
    pygame.draw.line(screen, (0, 0, 0), (220, 220), (380, 380), 7)
    pygame.draw.line(screen, (0, 0, 0), (380, 220), (220, 380), 7)

    # Kruzic
    pygame.draw.circle(screen, (0, 0, 0), (300, 500), 85, 7)

    pygame.display.flip()

pygame.quit()