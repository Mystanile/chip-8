# CHIP-8 Emulator

A CHIP-8 interpreter written in Python with pygame. CHIP-8 is a virtual machine from the 1970s — basically a tiny CPU — so emulating it means running its full instruction set. It plays the old games like Pong and Space Invaders.

I built it to actually understand how a CPU works: pulling instructions out of memory, decoding them with bitwise operations, and running them against registers, a stack, and a framebuffer.

![Space Invaders running in the emulator](screenshot.png)

## Running

Needs Python 3 and pygame:

```
pip install pygame
python main.py
```

Pick a game by changing the `load_rom` line in `main.py` — there are a few ROMs in `roms/`.

## Controls

The 16-key CHIP-8 keypad maps to the left side of the keyboard:

```
1 2 3 4        1 2 3 C
Q W E R   ->   4 5 6 D
A S D F        7 8 9 E
Z X C V        A 0 B F
```

Space Invaders: `Q`/`E` to move, `W` to shoot. Pong: `1`/`Q` and `4`/`R` for the paddles.

## How it's put together

`chip8.py` is the CPU — memory, registers, the opcodes, and the fetch/decode/execute loop. `main.py` is the pygame side: the window, drawing the screen, reading the keyboard, and keeping everything at 60 FPS. The CPU doesn't import pygame at all, so it can be run and tested on its own.

Sound isn't hooked up yet — the sound timer counts down, there's just no beep on the end of it. That's the next thing.
