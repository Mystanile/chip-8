import random
rows = 32
columns = 64

#Chip8 class
class Chip8:
    def __init__(self):
        self.memory = bytearray(4096)
        self.font = [0xF0,0x90,0x90,0x90,0xF0,   # 0
0x20,0x60,0x20,0x20,0x70,   # 1
0xF0,0x10,0xF0,0x80,0xF0,   # 2
0xF0,0x10,0xF0,0x10,0xF0,   # 3
0x90,0x90,0xF0,0x10,0x10,   # 4
0xF0,0x80,0xF0,0x10,0xF0,   # 5
0xF0,0x80,0xF0,0x90,0xF0,   # 6
0xF0,0x10,0x20,0x40,0x40,   # 7
0xF0,0x90,0xF0,0x90,0xF0,   # 8
0xF0,0x90,0xF0,0x10,0xF0,   # 9
0xF0,0x90,0xF0,0x90,0x90,   # A
0xE0,0x90,0xE0,0x90,0xE0,   # B
0xF0,0x80,0x80,0x80,0xF0,   # C
0xE0,0x90,0x90,0x90,0xE0,   # D
0xF0,0x80,0xF0,0x80,0xF0,   # E
0xF0,0x80,0xF0,0x80,0x80,   # F
]
        for i in range(len(self.font)):
            self.memory[0x50 + i] = self.font[i]
        self.v = bytearray(16)
        self.i = 0
        self.pc = 0x200 #program counter
        self.stack = []
        self.delay_timer = 0
        self.sound_timer = 0
        self.display = []
        for _ in range(rows):
            row = []
            for _ in range (columns):
                row.append(0)
            self.display.append(row)
        self.keys =  [False] * 16


    #Loading the rom from files
    def load_rom(self,path):
        with open(path, "rb") as f:
            rom = f.read()
        for i in range(len(rom)):
            self.memory[0x200 + i] = rom[i]
    #Timers
    def timers(self):
        if self.delay_timer > 0: 
            self.delay_timer -= 1
        if self.sound_timer > 0:
            self.sound_timer -= 1
    # Fetch Decode Execute cycle
    def cycle(self):
        #Fetch
        opcode = (self.memory[self.pc] << 8) | self.memory[self.pc + 1]
        self.pc += 2
        #Decode and Execute
        x = (opcode & 0x0F00) >> 8
        y = (opcode & 0x00F0) >> 4
        n = opcode & 0x000F
        nn = opcode & 0x00FF
        nnn = opcode & 0x0FFF
        first_nibble = (opcode & 0xF000) >> 12
        if first_nibble == 0x0:
            if opcode == 0x00E0:
                for row in range(rows):
                    for column in range(columns):
                        self.display[row][column] = 0
                         #00E0 clear screen
            elif opcode == 0x00EE:
                if self.stack:
                    self.pc = self.stack.pop()
        elif first_nibble == 0x1:
            # 1NNN jump
            self.pc = nnn
        elif first_nibble == 0x2:
            #call subroutine. set pc to nnn
            self.stack.append(self.pc)
            self.pc = opcode & 0x0FFF
        elif first_nibble == 0x3:
            #3XNN
            if self.v[(opcode & 0x0F00) >> 8] == (opcode & 0x00FF):
                self.pc += 2
        elif first_nibble == 0x4:
            if self.v[(opcode & 0x0F00) >> 8] != (opcode & 0x00FF):
                self.pc += 2
        elif first_nibble == 0x5:
            if self.v[(opcode & 0x0F00) >> 8] == self.v[(opcode & 0x00F0) >> 4]:
                self.pc += 2
        elif first_nibble == 0x6:
            #6xnn set vx
            x = (opcode & 0x0F00) >> 8
            nn = opcode & 0x00FF
            self.v[x] = nn
        elif first_nibble == 0x7:
            #7xnn add to vx
            x = (opcode & 0x0F00) >> 8
            nn = opcode & 0x00FF
            self.v[x] = (self.v[x] + nn) % 256
        elif first_nibble == 0x8:
            x = (opcode & 0x0F00) >> 8
            y = (opcode & 0x00F0) >> 4
            n = opcode & 0x000F
            if n == 0x0:                                    # 8XY0: VX = VY
                self.v[x] = self.v[y]
            elif n == 0x1:                                  # 8XY1: VX = VX OR VY
                self.v[x] = self.v[x] | self.v[y]
            elif n == 0x2:                                  # 8XY2: VX = VX AND VY
                self.v[x] = self.v[x] & self.v[y]
            elif n == 0x3:                                  # 8XY3: VX = VX XOR VY
                self.v[x] = self.v[x] ^ self.v[y]
            elif n == 0x4:                                  # 8XY4: VX += VY, VF = carry
                total = self.v[x] + self.v[y]
                self.v[x] = total & 0xFF
                self.v[0xF] = 1 if total > 255 else 0
            elif n == 0x5:                                  # 8XY5: VX -= VY, VF = 1 if no borrow
                no_borrow = 1 if self.v[x] >= self.v[y] else 0
                self.v[x] = (self.v[x] - self.v[y]) & 0xFF
                self.v[0xF] = no_borrow
            elif n == 0x6:                                  # 8XY6: VX >>= 1, VF = bit shifted out
                shifted_out = self.v[x] & 1
                self.v[x] = self.v[x] >> 1
                self.v[0xF] = shifted_out
            elif n == 0x7:                                  # 8XY7: VX = VY - VX, VF = 1 if no borrow
                no_borrow = 1 if self.v[y] >= self.v[x] else 0
                self.v[x] = (self.v[y] - self.v[x]) & 0xFF
                self.v[0xF] = no_borrow
            elif n == 0xE:                                  # 8XYE: VX <<= 1, VF = bit shifted out
                shifted_out = (self.v[x] & 0x80) >> 7
                self.v[x] = (self.v[x] << 1) & 0xFF
                self.v[0xF] = shifted_out
        elif first_nibble == 0x9:
            if self.v[(opcode & 0x0F00) >> 8] != self.v[(opcode & 0x00F0) >> 4]:
                self.pc += 2
        elif first_nibble == 0xA:
            self.i = opcode & 0x0FFF
        elif first_nibble == 0xB:
            self.pc = nnn + self.v[0]
        elif first_nibble == 0xC:
            self.v[x] = random.randint(0,255) & nn
        elif first_nibble == 0xD:
            #dxyn draw
            start_column = self.v[(opcode & 0x0F00) >> 8]
            start_row = self.v[(opcode & 0x00F0) >> 4]
            n = opcode & 0x000F
            self.v[0xF] = 0
            #draw loop
            for r in range(n):
                sprite_byte = self.memory[self.i + r]
                for c in range(8):
                    if sprite_byte & (0x80 >> c):
                        target_column = start_column + c
                        target_row = start_row + r
                        if target_column >= 64:
                            continue
                        if target_row >= 32:
                            continue
                        if self.display[target_row][target_column] == 1:
                            self.v[0xF] = 1
                        self.display[target_row][target_column] = self.display[target_row][target_column] ^ 1
        elif first_nibble == 0xE:
            if nn == 0x9E:
                if self.keys[self.v[x]]:
                    self.pc += 2
            elif nn == 0xA1:
                if not self.keys[self.v[x]]:
                    self.pc += 2
        elif first_nibble == 0xF:
            if nn == 0x07:
                self.v[x] = self.delay_timer
            elif nn == 0x15:
                self.delay_timer = self.v[x]
            elif nn == 0x18:
                self.sound_timer = self.v[x]
            elif nn == 0x1E:
                self.i += self.v[x]
            elif nn == 0x33:
                self.memory[self.i] = self.v[x] // 100
                self.memory[self.i + 1] = (self.v[x] // 10) % 10
                self.memory[self.i + 2] = self.v[x] % 10
            elif nn == 0x55:
                for z in range(x+1):
                    self.memory[self.i + z] = self.v[z]
            elif nn == 0x65:
                for z in range(x+1):
                    self.v[z] = self.memory[self.i + z]
            elif nn == 0x29:
                self.i = 0x50 + self.v[x] * 5
            elif nn == 0x0A:
                found = False
                for key in range(16):
                    if self.keys[key]:
                        found = True
                        self.v[x] = key
                if not found:
                    self.pc -= 2
                

        else:
            print(f"unknown opcode {opcode:04x}")
