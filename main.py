import pygame

pygame.init()

# Fenster
RESOLUTION = WIDTH, HEIGHT = (1024, 768)

fenster = pygame.display.set_mode(RESOLUTION)

#Player
w, h = 200, 200
player = pygame.Rect((WIDTH//2-w)//2, (HEIGHT-h)//2, w, h)


# Game loop
while True:
    # Event Händler
    for event in pygame.event.get():
        if event. type == pygame. QUIT:
            exit()

    # Render
    fenster.fill("yellow")
    pygame.draw.rect(fenster, (0, 255, 128) ,player)
    pygame.display.flip()

    
    