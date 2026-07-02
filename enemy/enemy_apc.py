from enemy.enemy import Enemy

class EnemyAPC(Enemy):
    def __init__(self):
        super().__init__()

    def on_update(self, delta:float):
        self.position.x += self.velocity * delta * self.percentage_HP
        self.collision_box()._position=self.position

        if (self.position.x - self.w * 0.4 < 425):
            self.deal_damage(self.max_HP + 1)
            """TODO::对防线造成伤害"""