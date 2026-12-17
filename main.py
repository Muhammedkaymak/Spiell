import pygame

pygame.init()
# Fenster
RESOLUTION = (1024, 768)
fenster = pygame.display.set_mode(RESOLUTION)



# Game loop
while True:
    # Event Händler
    for event in pygame.event.get():
        if event. type == pygame. QUIT:
            exit()

    # Render



    fenster.fill("yellow")
    pygame.display.flip()

    
    