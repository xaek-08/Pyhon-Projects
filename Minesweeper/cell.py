class Cell:
    def __init__(self):
        self.is_flagged=False
        self.mine=False
        self.count=0
        self.neighbor_mines=0
        self.revealed=False
