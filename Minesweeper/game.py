import pygame
from board import Board


pygame.init()
CELL_SIZE=40
board=Board(8,8)
board.place_mines(10)
board.calculate_counts()
WIDTH = board.cols * CELL_SIZE
HEIGHT = board.rows * CELL_SIZE
clock = pygame.time.Clock()
running = True
screen=pygame.display.set_mode((WIDTH,HEIGHT))


while running:
    
    
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
        if event.type==pygame.MOUSEBUTTONDOWN and not board.game_over:
            mouse_x,mouse_y=pygame.mouse.get_pos()
            print(mouse_x,mouse_y)
            col=mouse_x//CELL_SIZE
            row=mouse_y//CELL_SIZE
            
            board.reveal_cells(row,col)
        
    
    screen.fill("gray")
    board.draw(screen,CELL_SIZE)
    pygame.display.flip()
            

    clock.tick(60)

pygame.quit()