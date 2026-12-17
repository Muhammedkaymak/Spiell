import pygame

pygame.init()
# Fenster
RESOLUTION = (1024, 768)
fenster = pygame.display.set_mode(RESOLUTION)

#Player
player = pygame.Rect(0, 0, 100, 100)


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

    
    