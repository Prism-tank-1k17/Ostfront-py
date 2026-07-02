import ctypes

import sdl2

from manager.particle_manager import ParticleManager
from manager.resources_manager import ResourcesManager
from particle.explode_afx_tier5 import ExplodeAfxTier5
from particle.fast_smoke import FastSmoke
from shell.artillery.artillery import Artillery
from vector2d import Vector2D

class M30(Artillery):
    def __init__(self,position:Vector2D,destination:Vector2D):
        super().__init__(position,destination)

        self.name = "300mm M-30 rocket"

        self.texture=ResourcesManager().find_texture("300_mm_rocket")

        _w = ctypes.c_int()
        _h = ctypes.c_int()

        sdl2.SDL_QueryTexture(self.texture, None, None, ctypes.byref(_w), ctypes.byref(_h))

        self.w:int=_w.value
        self.h:int=_h.value

        self.center: Vector2D = Vector2D(self.w/2.0, self.h/2.0)

        self.velocity=870.0
        self.penetration=0.0
        self.explosive_charge=28.93
        self.base_damage=0

        self.smoke.set_wait_time(0.015)

        self.smoke_offset=Vector2D(-self.w*0.5, 0)
        self.smoke_offset.clockwise_rotate(-self.angle)

    def on_explode(self):
        super().on_explode()
        ParticleManager().register_particle(ExplodeAfxTier5(self.position))

    def spawn_smoke(self) -> None:
        ParticleManager().register_particle(FastSmoke(self.position+self.smoke_offset))