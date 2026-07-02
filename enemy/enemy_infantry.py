import random
import ctypes

from enemy.enemy import Enemy
from manager.resources_manager import ResourcesManager
from vector2d import Vector2D
from sdl2 import SDL_QueryTexture


class EnemyInfantry(Enemy):
    def __init__(self,position:Vector2D):
        super().__init__()

        self.position = position
        self.name="Infantry"
        self.velocity = -0.2*(random.randint(90,110))

        self.texture=ResourcesManager().find_texture("ger_infantry")
        self.HP_bar_background=ResourcesManager().find_texture("short_hp_bar_background")
        self.HP_bar=ResourcesManager().find_texture("short_hp_bar")

        _w = ctypes.c_int()
        _h = ctypes.c_int()

        SDL_QueryTexture(self.texture, None, None, ctypes.byref(_w), ctypes.byref(_h))

        self.w=_w.value
        self.h=_h.value

        SDL_QueryTexture(self.HP_bar, None, None, ctypes.byref(_w), ctypes.byref(_h))

        self.HP_bar_width=_w.value
        self.HP_bar_height=_h.value
        self.HP_bar_offset=Vector2D(x=-self.h/2.0-5,y=-self.HP_bar_width/2.0)

        self.armor=2.0
        self.max_HP=20.0
        self.current_HP=self.max_HP
        self.percentage_HP=1.0

        self.RP_reward=1.0
        self.damage=0.5

        self.collision_box()._position=self.position
        self.collision_box()._angle=0
        self.collision_box().set_size(Vector2D(x=self.w,y=self.h))
        self.collision_box()._availible=True