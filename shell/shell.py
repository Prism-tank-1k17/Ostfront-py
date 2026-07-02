import collide_object
from camera import Camera
from collision_box import CollisionBox, CollisionLayer
from enemy.enemy import Enemy
from manager.collision_manager import CollisionManager
from vector2d import Vector2D
from manager import collision_manager
import sdl2
import time
from uuid import UUID
import weakref

class Shell(collide_object.CollideObject):
    def __init__(self,position:Vector2D,direction:Vector2D):
        super().__init__()

        self.name:str = None
        self.position:Vector2D = position
        self.w=0
        self.h=0

        self.direction:Vector2D = direction
        self.angle:float = 180.0 + direction.to_angle()

        self.center:Vector2D = None
        self.velocity:float = 0
        self.penetration:float = 0
        self.explosive_charge:float = 0
        self.base_damage:float = 0

        self.texture:sdl2.SDL_Texture = None

        self.removable:bool = False
        self.over_penetrate_set:set[UUID]=set()

        self.collision_box:weakref.ref[CollisionBox] = weakref.ref(collision_manager.CollisionManager().register_collision_box(self))

        self.collision_box().set_availible(True)
        self.collision_box().set_positive_collision_layer(CollisionLayer.CL_Enemy)
        self.collision_box().set_negative_collision_layer(CollisionLayer.CL_Projectile)
        self.collision_box().set_positive_callback(self._on_positive_collide_callback)
        self.collision_box().set_negative_callback(self._on_negative_collide_callback)

    def on_disable(self):
        CollisionManager().destroy_collision_box(self.collision_box())

    def _on_positive_collide_callback(self):
        print(f"Log::{self.name} collide with object ", end="")

    def _on_negative_collide_callback(self):
        print(f"{self.name}")

    def on_update(self, delta:float):
        self.position += self.direction.get_unitized()*delta*self.velocity
        if(not(-100 <= self.position.x <= 1800 and -100 <= self.position.y <= 1000)): # 边界检查
            self.removable = True

        self.collision_box()._position=self.position  # 同步碰撞箱位置

    def on_render(self, camera:Camera):
        camera.render_texture_central(self.texture,self.position,self.angle,self.center)


    def hit_target(self,enemy:Enemy):
        print("ERROR::Unexpected call of function hit_target, the virtual function didn't overrided by derived class.")