from code.Entity2 import Entity
from code.Const2 import WIN_WIDTH, ENTITY_SPEED

class Background(Entity):
    def __init__(self, name: str, position: tuple):
        super().__init__(name, position)
        self.speed = int(name[-1])

    def move(self):
        self.rect.centerx -= ENTITY_SPEED[self.name]
        if self.rect.right <= 0:
            self.rect.left = WIN_WIDTH
