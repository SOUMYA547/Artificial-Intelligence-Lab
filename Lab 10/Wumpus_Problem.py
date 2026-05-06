import random

class WumpusWorld:
    def __init__(self, size=4):
        self.size = size
        self.grid = [[[] for _ in range(size)] for _ in range(size)]
        self.agent_pos = (0, 0)
        self.gold_collected = False
        self.game_over = False
        self.init_world()

    def init_world(self):
        self.place_item("W")
        self.place_item("G")
        for _ in range(3):
            self.place_item("P")
        self.add_percepts()

    def place_item(self, item):
        while True:
            x = random.randint(0, self.size - 1)
            y = random.randint(0, self.size - 1)
            if (x, y) != (0, 0) and item not in self.grid[x][y]:
                self.grid[x][y].append(item)
                break

    def add_percepts(self):
        for i in range(self.size):
            for j in range(self.size):
                if "W" in self.grid[i][j]:
                    for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
                        nx, ny = i + dx, j + dy
                        if 0 <= nx < self.size and 0 <= ny < self.size:
                            self.grid[nx][ny].append("S")
                if "P" in self.grid[i][j]:
                    for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
                        nx, ny = i + dx, j + dy
                        if 0 <= nx < self.size and 0 <= ny < self.size:
                            self.grid[nx][ny].append("B")

    def get_percepts(self):
        x, y = self.agent_pos
        return self.grid[x][y]

    def move_agent(self, direction):
        x, y = self.agent_pos
        if direction == "UP":
            x -= 1
        elif direction == "DOWN":
            x += 1
        elif direction == "LEFT":
            y -= 1
        elif direction == "RIGHT":
            y += 1

        if 0 <= x < self.size and 0 <= y < self.size:
            self.agent_pos = (x, y)
            self.check_status()
        else:
            print("Bump into wall")

    def check_status(self):
        x, y = self.agent_pos
        cell = self.grid[x][y]

        if "W" in cell:
            print("Eaten by Wumpus")
            self.game_over = True
        elif "P" in cell:
            print("Fell into Pit")
            self.game_over = True
        elif "G" in cell:
            print("Gold Found")
            self.gold_collected = True
            self.game_over = True

    def play(self):
        while not self.game_over:
            print("Agent at:", self.agent_pos)
            print("Percepts:", self.get_percepts())
            move = input("Move (UP/DOWN/LEFT/RIGHT): ").strip().upper()
            self.move_agent(move)

if __name__ == "__main__":
    game = WumpusWorld()
    game.play()