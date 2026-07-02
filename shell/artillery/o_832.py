import ctypes

import sdl2

from manager.particle_manager import ParticleManager
from manager.resources_manager import ResourcesManager
from particle.explode_afx_tier3 import ExplodeAfxTier3
from particle.tiny_smoke import TinySmoke
from shell.artillery.artillery import Artillery
from vector2d import Vector2D

class O832(Artillery):
    def __init__(self,position:Vector2D,destination:Vector2D):
        super().__init__(position,destination)

        self.name = "O-832 mortar"

        self.texture=ResourcesManager().find_texture("82_mm_mortar")

        _w = ctypes.c_int()
        _h = ctypes.c_int()

        sdl2.SDL_QueryTexture(self.texture, None, None, ctypes.byref(_w), ctypes.byref(_h))

        self.w:int=_w.value
        self.h:int=_h.value

        self.center: Vector2D = Vector2D(self.w/2.0, self.h/2.0)

        self.velocity=470.0
        self.penetration=0.0
        self.explosive_charge=0.414
        self.base_damage=0

        self.smoke.set_wait_time(0.04)

        self.smoke_offset=Vector2D(-self.w, 0)
        self.smoke_offset.clockwise_rotate(-self.angle)

    def on_update(self, delta: float):
        self.smoke.on_update(delta)
        _delta: Vector2D = self.position - self.destination # 距离目标点的差值

        _velocity: Vector2D = (_delta.length()*0.0015+0.4) * self.velocity if(_delta.length()<400) else self.velocity # 模拟抛物线的水平速度分量变化

        __delta: Vector2D = self.direction.get_unitized() * _velocity * delta # 位移

        if __delta.length() >= _delta.length(): # 若位移大于等于到目标点的距离
            self.position = self.destination
            self.on_explode()
            self.removable = True

        self.position += __delta

        # 边界检查
        if not (-1500 <= self.position.x <= 1800 and -100 <= self.position.y <= 1000):
            self.removable = True

        if self.smoke_ready:
            self.spawn_smoke()
            self.smoke_ready = False

    def on_explode(self):
        super().on_explode()
        ParticleManager().register_particle(ExplodeAfxTier3(self.position))

    def spawn_smoke(self) -> None:
        ParticleManager().register_particle(TinySmoke(self.position+self.smoke_offset))
        pass