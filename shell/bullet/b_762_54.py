import ctypes

from sdl2 import SDL_QueryTexture

from shell.bullet.bullet import Bullet
from manager.resources_manager import ResourcesManager
from vector2d import Vector2D
from collision_box import CollisionLayer


class B76254(Bullet):
    def __init__(self, position, direction):

        super().__init__(position, direction)
        self.name = "7.62x54mmR"
        self.texture=ResourcesManager().find_texture("b_762_54")

        _w = ctypes.c_int()
        _h = ctypes.c_int()

        SDL_QueryTexture(self.texture, None, None, ctypes.byref(_w), ctypes.byref(_h))

        self.w:int=_w.value
        self.h:int=_h.value

        self.center=Vector2D(x=self.w/2.0,y=self.h/2.0)
        self.position+=self.direction.get_unitized()*self.center.x
        self.angle=180.0+self.direction.to_angle()

        self.velocity=840.0
        self.penetration=5
        self.explosive_charge=0.05
        self.base_damage=7.62

        self.collision_box()._position = self.position
        self.collision_box()._angle = self.angle
        self.collision_box().set_size(Vector2D(x=self.w,y=self.h))

    def _on_positive_collide_callback(self):
        print(f"Log::{self.name} collide with object ",end="")

    def _on_negative_collide_callback(self):
        print(f"{self.name}")