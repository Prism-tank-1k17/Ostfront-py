import random
import ctypes

from enemy.enemy_tank import EnemyTank
from manager.resources_manager import ResourcesManager
from vector2d import Vector2D
from sdl2 import SDL_QueryTexture

class PanzerIVF2(EnemyTank):
    def __init__(self,position:Vector2D):
        super().__init__()
        self.position = position
        self.name="Pz.Kpfw.IV Ausf.F2"
        self.velocity = -0.25*(random.randint(90,110))

        self.texture=ResourcesManager().find_texture("panzer_iv_f2_hull")
        self.turret=ResourcesManager().find_texture("panzer_iv_f2_turret")
        self.HP_bar_background=ResourcesManager().find_texture("medium_hp_bar_background")
        self.HP_bar=ResourcesManager().find_texture("medium_hp_bar")

        _w = ctypes.c_int()
        _h = ctypes.c_int()

        SDL_QueryTexture(self.texture, None, None, ctypes.byref(_w), ctypes.byref(_h))

        self.w=_w.value
        self.h=_h.value

        SDL_QueryTexture(self.HP_bar, None, None, ctypes.byref(_w), ctypes.byref(_h))

        self.HP_bar_width=_w.value
        self.HP_bar_height=_h.value
        self.HP_bar_offset=Vector2D(x=-self.h/2.0-20,y=-self.HP_bar_width/2.0)

        self.armor=80.0
        self.max_HP=760.0
        self.current_HP=self.max_HP
        self.percentage_HP=1.0

        self.RP_reward=40.0
        self.damage=35.0

        self.collision_box()._position = self.position
        self.collision_box()._angle = 0
        self.collision_box().set_size(Vector2D(x=self.w,y=self.h))