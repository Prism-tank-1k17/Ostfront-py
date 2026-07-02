import sdl2

import vector2d

class Turret:
    def __init__(self):
        super().__init__()

        self.turret_texture:sdl2.SDL_Texture = None # 炮塔贴图

        self.turret_rotate_angle:float = 0.0 # 炮塔旋转角
        self.turret_rotate_speed:float = 0.0 # 炮塔转速
        self.turret_rotate_center:vector2d.Vector2D = vector2d.Vector2D(x=0,y=0) # 炮塔旋转中心

        self.coaxial_mg=None # 同轴机枪
        # 尽管逻辑上来讲主炮应该绑定在炮塔上, 但不是所有车辆都有炮塔(如固定战斗室), 故此处将主炮绑定在了车体上, 因为所有车辆至少都有个车体

        self.turret_rotate_center_to_center:vector2d.Vector2D = vector2d.Vector2D(x=0,y=0) # 炮塔旋转中心到炮塔几何中心的偏移量
        self.hull_rotate_center_to_turret_rotate_center: vector2d.Vector2D = vector2d.Vector2D(x=0, y=0) # 车体旋转中心到炮塔旋转中心的偏移量

        self.turret_rotate_center_to_turret_main_gun: vector2d.Vector2D = vector2d.Vector2D(x=0, y=0) # 炮塔旋转中心到炮塔主炮口 ( 若是有炮塔车辆 ) 的偏移量
        self.turret_rotate_center_to_coaxial_mg: vector2d.Vector2D = vector2d.Vector2D(x=0, y=0) # 炮塔旋转中心到同轴机枪口 ( 若有同轴机枪 ) 的偏移量

