from snake import Snake
import random

class Game:
    def __init__(self):
        self.width=20
        self.height=20
        self.snake=Snake()
        self.food=self.generate_food()
        self.score=0
        self.game_over=False
    
    def generate_food(self):
        while True:
            x=random.randint(0,self.width-1)
            y=random.randint(0,self.height-1)
            position=(x,y)
            if position not in self.snake.body:
                return position
        

    def update(self):
        self.snake.move()
        if self.check_food_collision():
            self.score+=1
            self.snake.grow_snake()
            self.food=self.generate_food()
        if self.check_wall_collision():
            self.game_over=True
        if self.snake.is_self_collision():
            self.game_over=True

    def check_food_collision(self):
        snake_head=self.snake.body[0]
        food_pos=self.food
        return snake_head==food_pos 
    

    def check_wall_collision(self):
        pass

    def check_self_collision(self):
        pass