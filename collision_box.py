import enum
import math
import weakref

import vector2d
from collide_object import CollideObject
from vector2d import Vector2D


class CollisionLayer(enum.Enum):
    CL_None = 1
    CL_Projectile = 2
    CL_Enemy = 3

class CollisionBox:

    def __init__(self,src_object:CollideObject):
        self._position = vector2d.Vector2D(x=0, y=0)
        self._size = vector2d.Vector2D(x=0, y=0)
        self._max_length_of_aabb = 0.0
        self._angle = 0.0    # 注意::此处的角度是以GUI为准的. 对于逻辑旋转角度, 需要求相反数

        self._positive_collision_layer:CollisionLayer = CollisionLayer.CL_None
        self._negative_collision_layer = CollisionLayer.CL_None

        self._availible = True
        self._positive_callback = None
        self._negative_callback = None

        self._src_object:weakref.ref[CollideObject] = weakref.ref(src_object)   #弱引用,打破碰撞箱于源对象之间的循环引用

    def __str__(self):
        return f"position: {self._position}, size: {self._size}, angle: {self._angle}, availible: {self._availible}"

    def set_position(self,position:vector2d.Vector2D):
        self._position = position

    def set_size(self,size:vector2d.Vector2D):
        self._size = size
        self._max_length_of_aabb = math.sqrt(size.x * size.x + size.y * size.y) / 2.0

    def set_angle(self,angle:float):
        self._angle = angle

    def set_availible(self,flag:bool):
        self._availible = flag

    def set_positive_collision_layer(self,layer:CollisionLayer):
        self._positive_collision_layer = layer

    def set_negative_collision_layer(self,layer:CollisionLayer):
        self._negative_collision_layer = layer

    def set_positive_callback(self,callback):
        self._positive_callback = callback

    def set_negative_callback(self,callback):
        self._negative_callback = callback

    def get_max_length_of_aabb(self):
        return self._max_length_of_aabb

    def get_size(self)->vector2d.Vector2D:
        return self._size

    def get_point(self,index:int)->vector2d.Vector2D:   # 获取矩形碰撞箱的四个顶点, 用于SAT
        x_flip=(index%2==0)
        y_flip=((index/2)%2==0)
        return Vector2D(x=self._position.x+(self._size.x/2)*(-1 if(x_flip) else 1),y=self._position.y+(self._size.y/2)*(-1 if(y_flip) else 1))

    def get_normal_axis(self,flag:bool)->vector2d.Vector2D: #获取矩形碰撞箱的两个投影轴, 用于SAT
        return (self.get_point(0)-self.get_point(1)) if(flag) else (self.get_point(0)-self.get_point(2))