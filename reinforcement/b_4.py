import random

from manager.projectile_manager import ProjectileManager
from reinforcement.reinforcement import Reinforcement, ArtilleryInfo
from shell.artillery.f_625 import F625
from vector2d import Vector2D


class B4(Reinforcement):
    def __init__(self):
        super().__init__()

        self.name = "203mm B-4榴弹炮支援"

        self.cost = 400

        self.wave_num = 3
        self.artillery_num = 3

        self.reload_timer.set_wait_time(75.0)

    def fire(self, target:Vector2D):
        self.on_going = True
        self.ready = False

        lag:float=2.5
        for i in range(self.wave_num):
            for j in range(self.artillery_num):
                position:Vector2D=Vector2D(-400,random.randint(400,500))
                destination:Vector2D=Vector2D(target.x - 125 + i * 125,target.y - 200 + j * 150)
                offset:Vector2D=Vector2D(random.randint(-25,25),random.randint(-25,25))

                self.info_list.append(ArtilleryInfo(lag,position,destination + offset))

                lag=random.randint(10,50)*0.01

            lag = 7.3
        self.current_index = -1
        self.update_state()

    def spawn_artillery(self):
        ProjectileManager().register_projectile(F625(self.current_position,self.current_destination))