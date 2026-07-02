import uuid
import weakref

from sdl2 import SDL_Texture

from camera import Camera, GeneralRect
from collide_object import CollideObject
from collision_box import CollisionBox, CollisionLayer
from manager.collision_manager import CollisionManager
from manager.reinforcement_manager import ReinforcementManager
from vector2d import Vector2D

class Enemy(CollideObject):
    def __init__(self):
        super().__init__()

        self.object_type="Enemy"

        self.name:str=None
        self.position:Vector2D=None
        self.velocity:float=0.0 # 应为负数

        self.texture:SDL_Texture=None
        self.HP_bar_background:SDL_Texture=None
        self.HP_bar:SDL_Texture=None

        self.w:int=0
        self.h:int=0

        self.HP_bar_width:int=0
        self.HP_bar_height:int=0
        self.HP_bar_offset:Vector2D=None

        self.armor:float=0.0
        self.max_HP:float=0.0
        self.current_HP:float=0.0
        self.percentage_HP:float=1.0

        self.RP_reward:float=0.0
        self.damage:float=0.0

        self.collision_box: weakref.ref[CollisionBox] = weakref.ref(CollisionManager().register_collision_box(self))
        # weakref.finalize(self, CollisionManager().destroy_collision_box, self.collision_box())

        self.collision_box().set_availible(True)
        self.collision_box().set_positive_collision_layer(CollisionLayer.CL_None)
        self.collision_box().set_negative_collision_layer(CollisionLayer.CL_Enemy)
        self.collision_box().set_positive_callback(self._on_positive_collide_callback)
        self.collision_box().set_negative_callback(self._on_negative_collide_callback)

        self.unique_id:uuid.UUID=uuid.uuid4() # 用于唯一标识敌军, 防止已过穿的射弹对同一目标造成多次伤害

    def _on_positive_collide_callback(self):
        print(f"Log::{self.name} collide with object ", end="")

    def _on_negative_collide_callback(self):
        print(f"{self.name}")

    def on_disable(self):
        print(f"Log::Destructor of {self.name} called.")
        CollisionManager().destroy_collision_box(self.collision_box())
        ReinforcementManager().add_RP(self.RP_reward*2.0)

    def on_update(self, delta:float):
        self.position.x+=self.velocity*delta
        self.collision_box()._position=self.position

        if(self.position.x-self.w*0.4 < 425):
            self.deal_damage(self.max_HP+1)
            """TODO::对防线造成伤害"""

    def on_render(self,camera:Camera):
        camera.render_texture_central(self.texture, self.position)
        if(self.percentage_HP < 1.0):
            self.draw_HP_bar(camera)

    def draw_HP_bar(self,camera:Camera):

        dst_rect_reload_bar:GeneralRect=GeneralRect()

        dst_rect_reload_bar.x = (self.position + self.HP_bar_offset).x
        dst_rect_reload_bar.y = (self.position + self.HP_bar_offset).y
        dst_rect_reload_bar.w = self.HP_bar_width * self.percentage_HP
        dst_rect_reload_bar.h = self.HP_bar_height

        camera.render_texture(self.HP_bar_background, self.position+self.HP_bar_offset)
        camera.src_render_texture(self.HP_bar,None,dst_rect_reload_bar,0,None)

    def deal_damage(self,damage:float):
        self.current_HP -= damage
        self.percentage_HP =self.current_HP/self.max_HP
        pass

    def alive(self):
        return self.current_HP > 0

    def set_position(self,position:Vector2D):
        self.position = position