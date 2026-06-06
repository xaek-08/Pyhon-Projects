Direction_ref={
     "RIGHT":(1,0),
     "LEFT":(-1,0),
     "UP":(0,-1),
     "DOWN":(0,1)
}

class Snake:
    def __init__(self):
        self.body=[(5,5),(4,5),(3,5)]
        self.direction=Direction_ref["RIGHT"]
        self.grow=False

    def move(self):
        x,y=self.body[0]
        dx,dy=self.direction
        new_x,new_y=x+dx,y+dy
        new_head=(new_x,new_y)
        self.body.insert(0,new_head)
        if not self.grow:
            self.body.pop()
        else:
            self.grow=False

    def change_direction(self,new_direction):
        if (self.direction == Direction_ref["RIGHT"] and new_direction == Direction_ref["LEFT"]
        or self.direction == Direction_ref["LEFT"] and new_direction == Direction_ref["RIGHT"]
        or self.direction == Direction_ref["UP"] and new_direction == Direction_ref["DOWN"]
        or self.direction == Direction_ref["DOWN"] and new_direction == Direction_ref["UP"]):
            return
        else:
            self.direction=new_direction

    def is_self_collision(self):
        head=self.body[0]
        return head in self.body[1:]
    
    def grow_snake(self):
        self.grow=True
           