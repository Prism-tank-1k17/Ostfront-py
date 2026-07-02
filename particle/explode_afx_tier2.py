import ctypes
import random

from sdl2 import SDL_QueryTexture

from manager.resources_manager import ResourcesManager
from particle.particle import Particle
from vector2d import Vector2D

class ExplodeAfxTier2(Particle):
    def __init__(self, position:Vector2D):
        super().__init__(position)

        self.animation.add_texture(ResourcesManager().find_atlas("explode_afx_tier2"))

        w = ctypes.c_int()
        h = ctypes.c_int()

        SDL_QueryTexture(self.animation.get_texture(0), None, None, ctypes.byref(w), ctypes.byref(h))

        self.animation.set_interval(0.075)
        self.animation.set_loop(False)
        self.animation.set_center(Vector2D(w.value/2, h.value/2))
        self.animation.set_rotation(random.randint(0,359))
        self.animation.set_on_finish(self._animation_callback)

    def _animation_callback(self):
        self.removable = True