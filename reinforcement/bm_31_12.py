import random

from manager.projectile_manager import ProjectileManager
from reinforcement.reinforcement import Reinforcement, ArtilleryInfo
from shell.artillery.m_30 import M30
from vector2d import Vector2D


class BM3112(Reinforcement):
    def __init__(self):
        super().__init__()

        self.name = 'BM-31-12 火箭炮支援'

        self.cost = 650

        self.wave_num = 2
        self.artillery_num = 6

        self.reload_timer.set_wait_time(90.0)

    def fire(self, target: Vector2D):
        self.on_going = True
        self.ready = False

        lag: float = 1.0
        for i in range(self.wave_num):
            for j in range(self.artillery_num):
                position: Vector2D = Vector2D(-200, random.randint(350, 550))
                destination: Vector2D = Vector2D(target.x + 65 - i * 130, target.y - 300 + j * 110)
                offset: Vector2D = Vector2D(random.randint(-40, 40), random.randint(-40, 40))

                self.info_list.append(ArtilleryInfo(lag, position, destination + offset))

                lag = 0.5

            lag = 0.5
        self.current_index = -1
        self.update_state()

    def spawn_artillery(self):
        ProjectileManager().register_projectile(M30(self.current_position, self.current_destination))
