import pygame
import time

from grid_algorithms import (
    DijkstraRunner, AStarRunner,
    BFSRunner, DFSRunner,
    GreedyRunner, BidirectionalRunner
)

# ---------------- SETTINGS ---------------- #

WIDTH = 1200
HEIGHT = 720
RACE_CELL_SIZE = 9

GRID_SIZE = 600
ROWS = 30
GAP = GRID_SIZE // ROWS

WHITE = (255,255,255)
BLACK = (0,0,0)

ORANGE = (255,165,0)
TURQUOISE = (64,224,208)

TOP_OFFSET = 80


# ---------------- NODE ---------------- #

class Node:

    def __init__(self,row,col):

        self.row=row
        self.col=col

        self.x=col*GAP
        self.y=row*GAP + TOP_OFFSET

        self.color=WHITE
        self.neighbors=[]

    def is_wall(self):
        return self.color==BLACK

    def make_start(self):
        self.color=ORANGE

    def make_end(self):
        self.color=TURQUOISE

    def make_wall(self):
        self.color=BLACK

    def update_neighbors(self,grid):

        self.neighbors=[]

        if self.row<ROWS-1 and not grid[self.row+1][self.col].is_wall():
            self.neighbors.append(grid[self.row+1][self.col])

        if self.row>0 and not grid[self.row-1][self.col].is_wall():
            self.neighbors.append(grid[self.row-1][self.col])

        if self.col<ROWS-1 and not grid[self.row][self.col+1].is_wall():
            self.neighbors.append(grid[self.row][self.col+1])

        if self.col>0 and not grid[self.row][self.col-1].is_wall():
            self.neighbors.append(grid[self.row][self.col-1])


# ---------------- GRID ---------------- #

def make_grid():
    return [[Node(i,j) for j in range(ROWS)] for i in range(ROWS)]


def clone_grid(grid, start, end):

    new=[]
    new_start=None
    new_end=None

    for row in grid:

        new_row=[]

        for node in row:

            n=Node(node.row,node.col)

            if node.color==BLACK:
                n.make_wall()

            if node==start:
                n.make_start()
                new_start=n

            if node==end:
                n.make_end()
                new_end=n

            new_row.append(n)

        new.append(new_row)

    return new,new_start,new_end


# ---------------- EDITOR WINDOW ---------------- #

def editor_window():

    win = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Grid Editor")

    fullscreen = False

    font = pygame.font.SysFont("Arial", 20)
    small_font = pygame.font.SysFont("Arial", 16)

    grid = make_grid()

    start = None
    end = None

    running = True

    while running:

        win.fill(WHITE)

 # ---------------- INSTRUCTION PANEL ---------------- #

        panel_x = 680

        title = font.render("GRID EDITOR", True, BLACK)
        win.blit(title, (panel_x, 100))

        instructions = [
            ("1. PLACE SOURCE", "Left-click on an empty cell."),
            ("2. PLACE DESTINATION", "Left-click another empty cell."),
            ("3. DRAW WALLS", "Left-click and drag across cells."),
            ("4. ERASE", "Right-click and drag to erase cells."),
            ("5. START", "Press SPACE to compare all six algorithms.")
        ]

        y = 160

        for heading, description in instructions:

            heading_text = small_font.render(heading, True, BLACK)
            description_text = small_font.render(description, True, BLACK)

            win.blit(heading_text, (panel_x, y))
            win.blit(description_text, (panel_x, y + 25))

            y += 85

        # DRAW GRID
        for row in grid:
            for node in row:

                pygame.draw.rect(
                    win,
                    node.color,
                    (node.x, node.y, GAP, GAP)
                )

                pygame.draw.rect(
                    win,
                    (200,200,200),
                    (node.x, node.y, GAP, GAP),
                    1
                )

        pygame.display.update()

        for event in pygame.event.get():

            if event.type==pygame.QUIT:
                pygame.quit()
                return None,None,None

            # LEFT CLICK
            if pygame.mouse.get_pressed()[0]:

                x,y = pygame.mouse.get_pos()

                row = (y-TOP_OFFSET)//GAP
                col = x//GAP

                if 0<=row<ROWS and 0<=col<ROWS:

                    node = grid[row][col]

                    if not start:

                        start=node
                        start.make_start()

                    elif not end and node!=start:

                        end=node
                        end.make_end()

                    elif node!=start and node!=end:

                        node.make_wall()

            # RIGHT CLICK
            elif pygame.mouse.get_pressed()[2]:

                x,y = pygame.mouse.get_pos()

                row = (y-TOP_OFFSET)//GAP
                col = x//GAP

                if 0<=row<ROWS and 0<=col<ROWS:

                    node = grid[row][col]

                    node.color=WHITE

                    if node==start:
                        start=None

                    if node==end:
                        end=None

            # START
            if event.type==pygame.KEYDOWN:

                if event.key==pygame.K_SPACE and start and end:

                    return grid,start,end


# ---------------- RACE WINDOW ---------------- #

def race_window(grid, start, end):

    WIDTH = 1400
    HEIGHT = 900

    win = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Algorithm Comparison")

    scroll_y = 0

    algorithms = [

        ("Dijkstra", DijkstraRunner),
        ("A*", AStarRunner),
        ("BFS", BFSRunner),

        ("DFS", DFSRunner),
        ("Greedy", GreedyRunner),
        ("Bidirectional", BidirectionalRunner)
    ]

    positions = [

        (30, 50),
        (430, 50),
        (830, 50),

        (30, 410),
        (430, 410),
        (830, 410)
    ]

    
    runners = []

    for name, Runner in algorithms:

        g, s, e = clone_grid(grid, start, end)

        for row in g:
            for node in row:
                node.update_neighbors(g)

        runners.append((name, Runner(g, s, e), g))

    font = pygame.font.SysFont("Arial", 22)

    start_times = {}
    end_times = {}

    running = True

    while running:

        win.fill(WHITE)

        for idx, (name, runner, g) in enumerate(runners):

            offset_x, offset_y = positions[idx]

            offset_y -= scroll_y

            title = font.render(name, True, BLACK)

            win.blit(title, (offset_x, offset_y - 40))

            if name not in start_times:
                start_times[name] = time.time()

            if not runner.finished:

                runner.step()

            elif name not in end_times:

                end_times[name] = time.time()

            current = time.time()

            elapsed = (

                end_times[name] - start_times[name]

                if name in end_times

                else current - start_times[name]
            )

            timer = font.render(f"{elapsed:.4f} seconds", True, BLACK)

            win.blit(timer, (offset_x + 180, offset_y - 40))


            if runner.unreachable:

                message = font.render(
                    "Destination is unreachable",
                    True,
                    (200, 0, 0)
                )

                win.blit(message, (offset_x, offset_y + 280))

            # DRAW GRID
            for row in g:
                for node in row:

                    rect = (

                        node.col * RACE_CELL_SIZE + offset_x,
                        node.row * RACE_CELL_SIZE + offset_y,

                        RACE_CELL_SIZE,
                        RACE_CELL_SIZE
                    )

                    pygame.draw.rect(win, node.color, rect)

                    pygame.draw.rect(
                        win,
                        (200,200,200),
                        rect,
                        1
                    )

        pygame.display.update()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:

                running = False

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_F11:

                    fullscreen = not fullscreen

                    if fullscreen:
                        win = pygame.display.set_mode(
                            (0, 0),
                            pygame.FULLSCREEN
                        )

                    else:
                        win = pygame.display.set_mode(
                            (WIDTH, HEIGHT)
                        )

            if event.type == pygame.MOUSEWHEEL:

                scroll_y -= event.y * 40

                if scroll_y < 0:
                    scroll_y = 0

    pygame.quit()

    input("\nPress Enter to return to the main menu...")


# ---------------- MAIN ---------------- #

def main():

    pygame.init()

    grid,start,end = editor_window()

    if grid:

        race_window(grid,start,end)


if __name__ == "__main__":
    main()
