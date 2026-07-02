import sdl2

from camera import Camera
from vector2d import Vector2D


class Hull:
    def __init__(self):
        super().__init__()

        self.hull_texture:sdl2.SDL_Texture = None    #车体贴图

        self.position:Vector2D = Vector2D(x=0,y=0)
        self.hull_center_to_rotate_center:Vector2D = Vector2D(x=0,y=0) # 几何中心到旋转中心的偏移量

        self.hull_rotate_angle:float = 0 # 车体旋转角
        self.hull_rotate_speed:float = 0 # 车体转速,单位 ( 度 / 秒 )
        self.hull_rotate_center:Vector2D = Vector2D(x=0,y=0) # 车体旋转中心

        self.main_gun=None # 主炮
        self.hull_mg=None # 车体机枪

        self.expecting_pointing_angle:float = 0 # 期望的炮口指向. 对于坦克, 大致为期望的炮塔指向; 对于固定战斗室车辆, 大致为期望的车体指向
        self.mouse_position:Vector2D = Vector2D(x=0,y=0) # 暂存鼠标位置, 用于数值计算

        self.hull_rotate_center_to_hull_main_gun:Vector2D = Vector2D(x=0,y=0) # 车体旋转中心到车体主炮口 ( 若是固定战斗室 ) 的偏移量
        self.hull_rotate_center_to_hull_mg:Vector2D = Vector2D(x=0,y=0) # 车体旋转中心到车体机枪口 ( 若存在车体机枪 ) 的偏移量

    def on_update(self,delta:float):
        pass

    def on_input(self,event:sdl2.SDL_Event):
        pass

    def on_render(self,camera:Camera):
        pass

    def set_position(self,position:Vector2D):
        self.position = position