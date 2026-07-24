import sys
import pygame
def main(): 
    #Initialize Pygame
    pygame.init()
    pygame.mixer.init()

    #Screen Size
    scale = 10
    screen = pygame.display.set_mode((64*scale, 32*scale))
    pygame.display.set_caption("Chip 8")

    #Building The Grid
    rows = 32
    columns = 64
    grid = []
    for _ in range(rows):
        row = []
        for _ in range (columns):
            row.append(0)
        grid.append(row)
    print(len(grid))
    print(len(grid[0]))

    #Main Loop
    running = True
    while running:
        screen.fill((0,0,0))

        #Render
        for row in range(rows):
            for column in range(columns):
                if grid[row][column] == 1:
                    pygame.draw.rect(screen, (255,255,255), ( column*scale, row*scale, scale, scale))
        pygame.display.flip()

        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False


    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()