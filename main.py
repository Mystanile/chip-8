import sys
import pygame
def main(): 
    from chip8 import Chip8
    chip8 = Chip8()
    chip8.load_rom("roms/Space Invaders [David Winter].ch8")
    #Initialize Pygame
    pygame.init()
    pygame.mixer.init()

    #Screen Size
    scale = 10
    screen = pygame.display.set_mode((64*scale, 32*scale))
    pygame.display.set_caption("Chip 8")

    #Keystrokes
    keymap = {
    pygame.K_1: 0x1, pygame.K_2: 0x2, pygame.K_3: 0x3, pygame.K_4: 0xC,
    pygame.K_q: 0x4, pygame.K_w: 0x5, pygame.K_e: 0x6, pygame.K_r: 0xD,
    pygame.K_a: 0x7, pygame.K_s: 0x8, pygame.K_d: 0x9, pygame.K_f: 0xE,
    pygame.K_z: 0xA, pygame.K_x: 0x0, pygame.K_c: 0xB, pygame.K_v: 0xF,
    }

    #Clock
    clock = pygame.time.Clock()
    #Main Loop
    running = True
    while running:
        screen.fill((0,0,0))

        for _ in range(10):
            chip8.cycle()
        chip8.timers()
        #Render
        for row in range(len(chip8.display)):
            for column in range(len(chip8.display[0])):
                if chip8.display[row][column] == 1:
                    pygame.draw.rect(screen, (255,255,255), ( column*scale, row*scale, scale, scale))
        pygame.display.flip()

        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key in keymap:
                    chip8.keys[keymap[event.key]] = True
            if event.type == pygame.KEYUP:
                if event.key in keymap:
                    chip8.keys[keymap[event.key]] = False    
        clock.tick(60)


    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()