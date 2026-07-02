import vector2d
from . import manager_meta

import collision_box
import collide_object

class CollisionManager(metaclass=manager_meta.ManagerMeta):
    def __init__(self):
        self._collision_box_list:list[collision_box.CollisionBox] = []

    def register_collision_box(self, src_object:collide_object.CollideObject)->collision_box.CollisionBox:
        new_collision_box = collision_box.CollisionBox(src_object)
        self._collision_box_list.append(new_collision_box)
        return new_collision_box

    def destroy_collision_box(self, target:collision_box.CollisionBox):
        try:
            self._collision_box_list.remove(target)
            print(f"Log::Collision box removed. {len(self._collision_box_list)} left.")
        except ValueError:
            print("EXCEPTION:: target collision box not found")

    def process_collide(self):
        for collision_box_src in self._collision_box_list:
            # print(collision_box_src)
            if(not collision_box_src._availible or collision_box_src._positive_collision_layer==collision_box.CollisionLayer.CL_None):
                continue
            for collision_box_dst in self._collision_box_list:
                if(collision_box_src._positive_collision_layer!=collision_box_dst._negative_collision_layer or
                        not collision_box_dst._availible or collision_box_src is collision_box_dst):
                    continue
                if(not self.AABB(collision_box_src, collision_box_dst)):
                    # print("________AABB failed.")
                    continue
                if(not self.SAT(collision_box_src, collision_box_dst)):
                    # print("________SAT failed.")
                    continue

                collision_box_src._positive_callback()
                collision_box_dst._negative_callback()
                """TODO::碰撞发生后的逻辑"""
                collision_box_src._src_object().hit_target(collision_box_dst._src_object())

    @staticmethod
    def AABB(collision_box_a:collision_box.CollisionBox, collision_box_b:collision_box.CollisionBox)->bool: # 性能开销较小的包围矩形进行初步筛选
        is_collide_x:bool=(abs(collision_box_a._position.x-collision_box_b._position.x)
                           <= collision_box_a._max_length_of_aabb+collision_box_b._max_length_of_aabb)
        is_collide_y:bool=(abs(collision_box_a._position.y-collision_box_b._position.y)
                           <= collision_box_a._max_length_of_aabb+collision_box_b._max_length_of_aabb)
        return is_collide_x and is_collide_y

    @staticmethod
    def SAT(A:collision_box.CollisionBox, B:collision_box.CollisionBox)->bool:  # 分离轴定理进行碰撞检测
        point_set_a:list[vector2d.Vector2D]=[]
        point_set_b:list[vector2d.Vector2D]=[]
        axis_set:list[vector2d.Vector2D]=[]

        for i in range(4):
            point_set_a.append(A.get_point(i))
            point_set_b.append(B.get_point(i))
        for i in range(2):
            axis_set.append(A.get_normal_axis(i == 0))
            axis_set.append(B.get_normal_axis(i == 0))


        for axis in axis_set:
            min_a=point_set_a[0].dot(axis)
            max_a=min_a
            min_b=point_set_b[0].dot(axis)
            max_b=min_b
            for point in point_set_a:
                length=point.dot(axis)
                if(length<min_a):
                    min_a=length
                elif(length>max_a):
                    max_a=length
            for point in point_set_b:
                length=point.dot(axis)
                if(length<min_b):
                    min_b=length
                elif(length>max_b):
                    max_b=length
            if(max_a<min_b or max_b<min_a):
                return False
        return True