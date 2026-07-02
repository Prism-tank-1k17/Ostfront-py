import ctypes

import sdl2

from manager.particle_manager import ParticleManager
from particle.explode_afx_tier4 import ExplodeAfxTier4
from shell.artillery.artillery import Artillery
from vector2d import Vector2D
from manager.resources_manager import ResourcesManager

class OF540(Artillery):
    def __init__(self, position: Vector2D, destination: Vector2D):
        super().__init__(position, destination)

        self.name = "152mm OF-540"

        self.texture = ResourcesManager().find_texture("152_mm_shell")

        _w = ctypes.c_int()
        _h = ctypes.c_int()

        sdl2.SDL_QueryTexture(self.texture, None, None, ctypes.byref(_w), ctypes.byref(_h))

        self.w: int = _w.value
        self.h: int = _h.value

        self.center: Vector2D = Vector2D(self.w / 2.0, self.h / 2.0)

        self.velocity = 1470.0
        self.penetration = 0.0
        self.explosive_charge = 6.25
        self.base_damage = 0

        self.smoke.set_wait_time(0.02)

        self.smoke_offset = Vector2D(-self.w*0.75, 0)
        self.smoke_offset.clockwise_rotate(-self.angle)

    def on_explode(self):
        super().on_explode()
        ParticleManager().register_particle(ExplodeAfxTier4(self.position))