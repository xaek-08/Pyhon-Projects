from cell import Cell
import random

class Board:
    def __init__(self,rows,cols,placed_mines=0):
        self.rows=rows
        self.cols=cols
        self.placed_mines=placed_mines
        self.grid=[]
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
            print("Game Over")
            return
        if cell.neighbor_mines==0:
            neighbors=self.get_neighbors(row,col)
            for nr,nc in neighbors:
                self.reveal_cells(nr,nc)
        if cell.neighbor_mines>0:
            return
        
        print(cell.neighbor_mines)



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



b=Board(8,8)
b.place_mines(10)
b.calculate_counts()
b.get_neighbors(2,5)
b.reveal_cells(2,5)
b.print_board()
    

