import random

from manager.projectile_manager import ProjectileManager
from reinforcement.reinforcement import Reinforcement, ArtilleryInfo
from shell.artillery.o_832 import O832
from vector2d import Vector2D


class BM37(Reinforcement):
    def __init__(self):
        super().__init__()

        self.name = "82mm BM-37迫击炮支援"

        self.cost = 50

        self.wave_num = 3
        self.artillery_num = 6

        self.reload_timer.set_wait_time(30.0)

    def fire(self, target: Vector2D):
        self.on_going = True
        self.ready = False

        lag: float = 1.5
        for i in range(self.wave_num):
            for j in range(self.artillery_num):
                position: Vector2D = Vector2D(-200, 350 + random.randint(0, 200))
                destination: Vector2D = Vector2D(target.x - 50 + i * 50, target.y - 125 + j * 50)
                offset: Vector2D = Vector2D(random.randint(-10, 10), random.randint(-10, 10))

                self.info_list.append(ArtilleryInfo(lag, position, destination + offset))

                lag = random.randint(10, 50) * 0.01

            for j in range((self.artillery_num - 1) // 2):
                index1: int = i * self.artillery_num + random.randint(0, self.artillery_num - 1)
                index2: int = i * self.artillery_num + random.randint(0, self.artillery_num - 1)
                if (index1 != index2):
                    self.info_list[index1].position, self.info_list[index2].position = (
                        self.info_list[index2].position, self.info_list[index1].position)
                    self.info_list[index1].destination, self.info_list[index2].destination = (
                        self.info_list[index2].destination, self.info_list[index1].destination)

            lag = 1.5
        self.current_index = -1
        self.update_state()

    def spawn_artillery(self):
        ProjectileManager().register_projectile(O832(self.current_position, self.current_destination))