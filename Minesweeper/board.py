from cell import Cell
import random
import pygame

class Board:
    def __init__(self,rows,cols,placed_mines=0):
        self.rows=rows
        self.cols=cols
        self.placed_mines=placed_mines
        self.grid=[]
        self.mine_img=pygame.image.load("./mine.png")
        self.mine_img_scale=pygame.transform.scale(self.mine_img,(40,40))
        self.game_over=False
        self.font = pygame.font.Font(None, 32)
        for row in range(self.rows):
            newRow=[]
            for col in range(self.cols):
                newRow.append(Cell())
            self.grid.append(newRow)
        self.directions=[
            (-1,-1),(-1,0),(-1,1),
            (0,-1),(0,1),
            (1,-1),(1,0),(1,1)
        ]

    def get_neighbors(self,row,col):
        neighbors=[]
        for dr,dc in self.directions:
            new_row=row+dr
            new_col=col+dc
            if(new_row>=0 and new_row<self.rows and new_col>=0 and new_col<self.cols):
                neighbors.append((new_row,new_col))
                

        return neighbors

    def place_mines(self,number_of_mines):
        while self.placed_mines<number_of_mines:
            row=random.randint(0,self.rows-1)
            col=random.randint(0,self.cols-1)
            selected_cell=self.grid[row][col]
            if selected_cell.mine:
                continue
            
            selected_cell.mine=True
            self.placed_mines+=1

    def calculate_counts(self):
        for row in range(self.rows):
            for col in range(self.cols):
                cell=self.grid[row][col]
                if cell.mine:
                    continue
                count=0
                total_neighbors=self.get_neighbors(row,col)
                for nr,nc in total_neighbors:
                        neighbor=self.grid[nr][nc]
                        if neighbor.mine:
                            count+=1
                cell.neighbor_mines=count

    def reveal_cells(self,row,col):
        cell=self.grid[row][col]
        if cell.revealed:
            return
        
        cell.revealed=True
        
        if cell.mine:
            self.game_over=True
            self.reveal_all_mines()
            return
        if cell.neighbor_mines==0:
            neighbors=self.get_neighbors(row,col)
            for nr,nc in neighbors:
                self.reveal_cells(nr,nc)
        if cell.neighbor_mines>0:
            return
        
        print(cell.neighbor_mines)

    def reveal_all_mines(self):
        for row in range(self.rows):
            for col in range(self.cols):
                cell=self.grid[row][col]
                if cell.mine:
                    cell.revealed=True


    def print_board(self):
        for row in self.grid:
            line=""
            for cell in row:
                if cell.mine:
                    line+="* "
                elif not cell.revealed:
                    line+="# "
                else:
                    line+=str(cell.neighbor_mines)+ " "
            print(line)

    def draw(self, screen, cell_size):
        number_colors={
            1:"blue",
            2:"green",
            3:"red",
            4:"purple",
            5:"maroon",
            6:"turquoise",
            7:"black",
            8:"orange"
        }
        for row in range(self.rows):
            for col in range(self.cols):

                x = col * cell_size
                y = row * cell_size

                cell = self.grid[row][col]
                if cell.revealed:
                    color = "white"
                    

                else:
                    color = "gray"

                
                pygame.draw.rect(
                    screen,
                    color,
                    (x, y, cell_size, cell_size)
                )

                
                pygame.draw.rect(
                    screen,
                    "black",
                    (x, y, cell_size, cell_size),
                    1
                )

                if cell.revealed and cell.neighbor_mines>0:
                    count = cell.neighbor_mines
                    color=number_colors[count]
                    text=self.font.render(str(cell.neighbor_mines),True,color)
                    screen.blit(text,(x+12,y+5))

                if cell.revealed and cell.mine:
                    screen.blit(self.mine_img_scale,(x,y))

        #Game Over
        if self.game_over:
            game_over_text=self.font.render("Game Over!!!",True,"blue")
            screen.blit(game_over_text,(80,150))


        


    

