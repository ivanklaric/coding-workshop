import pygame

pygame.init()
screen = pygame.display.set_mode((600, 600))
pygame.display.set_caption("Krizic-kruzic")

def krizic(screen, r, s):
    pygame.draw.line(screen, (0, 0, 0), (s*200 + 20, r*200 + 20), (s*200 + 180, r*200 + 180), 7)
    pygame.draw.line(screen, (0, 0, 0), (s*200 + 180, r*200 + 20), (s*200 + 20, r*200 + 180), 7)

def kruzic(screen, r, s):
    pygame.draw.circle(screen, (0, 0, 0), (s*200 + 100, r*200 +100), 85, 7)

running = True
s = -1
r = -1
polje = [ [0, 0, 0] , 
          [0, 0, 0] , 
          [0, 0, 0] ]
next_player = 1
winner = 0
font = pygame.font.Font(None, 48) 

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # 1 = left, 2 = middle, 3 = right
                if winner == 0:
                    s = event.pos[0] // 200
                    r = event.pos[1] // 200
                    if polje[r][s] == 0:
                        polje[r][s] = next_player
                        if next_player == 1:
                            next_player = 2
                        else:
                            next_player = 1
                else:
                    polje = [ [0, 0, 0] , 
                            [0, 0, 0] , 
                            [0, 0, 0] ]
                    next_player = 1
                    winner = 0



    ## Check if someone won
    # Check the rows
    for r in range(3):
        if polje[r][0] > 0 and polje[r][0] == polje[r][1] and polje[r][1] == polje[r][2]:
            winner = polje[0][0]
    # Check the columns
    for s in range(3):
        if polje[0][s] > 0 and polje[0][s] == polje[1][s] and polje[1][s] == polje[2][s]:
            winner = polje[0][s]
    # Check the diagonals
    if polje[0][0] == polje[1][1] and polje[1][1] == polje[2][2] and polje[0][0] > 0:
        winner = polje[0][0]
    if polje[0][2] == polje[1][1] and polje[1][1] == polje[2][0] and polje[2][0] > 0:
        winner = polje[0][2]

    screen.fill((95, 119, 212))
    for r in range(0,3):
        for s in range(0,3):
            if polje[r][s] == 1:
                krizic(screen, r, s)
            elif polje[r][s] == 2:
                kruzic(screen, r, s)

    # Grid
    pygame.draw.line(screen, (0, 0, 0), (30, 200), (570, 200), 10)
    pygame.draw.line(screen, (0, 0, 0), (30, 400), (570, 400), 10)
    pygame.draw.line(screen, (0, 0, 0), (200, 30), (200, 570), 10)
    pygame.draw.line(screen, (0, 0, 0), (400, 30), (400, 570), 10)

    if winner > 0:
        winner_name = "T"
        if winner == 1:
            winner_name = "X"
        else:
            winner_name = "O"
        text = font.render("The winner is: " + winner_name, True, (255, 255, 255))
        screen.blit(text, (150, 250))


    pygame.display.flip()

pygame.quit()