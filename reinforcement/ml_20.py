import random

from manager.projectile_manager import ProjectileManager
from reinforcement.reinforcement import Reinforcement, ArtilleryInfo
from shell.artillery.of_540 import OF540
from vector2d import Vector2D


class ML20(Reinforcement):
    def __init__(self):
        super().__init__()

        self.name = "152mm ML-20榴弹炮支援"

        self.cost = 150

        self.wave_num = 3
        self.artillery_num = 4

        self.reload_timer.set_wait_time(60.0)

    def fire(self, target:Vector2D):
        self.on_going = True
        self.ready = False

        lag:float=2.5
        for i in range(self.wave_num):
            for j in range(self.artillery_num):
                position:Vector2D=Vector2D(-400,random.randint(400,500))
                destination:Vector2D=Vector2D(target.x - 100 + i * 100,target.y - 150 + j * 100)
                offset:Vector2D=Vector2D(random.randint(-20,20),random.randint(-20,20))

                self.info_list.append(ArtilleryInfo(lag,position,destination + offset))

                lag=random.randint(10,50)*0.01

            lag = 4.3
        self.current_index = -1
        self.update_state()

    def spawn_artillery(self):
        ProjectileManager().register_projectile(OF540(self.current_position,self.current_destination))