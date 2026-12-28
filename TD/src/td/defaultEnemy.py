class Enemy:
    def __init__(self, HP, hitbox,speed,damage,dead):
        self.HP = HP
        self.hitbox = hitbox
        self.speed = speed
        self.damage = damage
        self.dead = False

    def move(self):
        pass

    def draw(self):
        pass

