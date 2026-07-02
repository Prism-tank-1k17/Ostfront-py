import math

import sdl2

import vehicle.hull
import vehicle.turret
from camera import Camera
from vector2d import Vector2D


class Tank(vehicle.hull.Hull,vehicle.turret.Turret):
    def __init__(self):
        super().__init__()
        # 移动相关
        self.is_pressing_W:bool = False
        self.is_pressing_A: bool = False
        self.is_pressing_S: bool = False
        self.is_pressing_D: bool = False

        # 武器相关
        self.is_pressing_R: bool = False
        self.is_pressing_SPACE: bool = False
        self.is_pressing_left_mouse: bool = False
        self.is_pressing_right_mouse: bool = False
        self.is_pressing_left_shift: bool = False

    def on_update(self, delta:float):
        temp=Vector2D(x=1,y=0)

        # 处理移动请求
        if(self.is_pressing_A):
            self.hull_rotate_angle-=self.hull_rotate_speed*delta
        if(self.is_pressing_D):
            self.hull_rotate_angle+=self.hull_rotate_speed*delta
        if(self.is_pressing_W):
            self.position+=temp.get_clockwise_rotated(-self.hull_rotate_angle)*30.0*delta
        if(self.is_pressing_S):
            self.position -= temp.get_clockwise_rotated(-self.hull_rotate_angle) * 10.0 * delta

        # 限位
        self.position.x = 400 if(self.position.x > 400) else self.position.x
        self.position.x = 50 if (self.position.x < 50) else self.position.x
        self.position.y = 800 if (self.position.y > 800) else self.position.y
        self.position.y = 100 if (self.position.y < 100) else self.position.y

        # 处理炮塔旋转
        gun_pointing:Vector2D = ((self.position+self.hull_center_to_rotate_center+
                                 self.hull_rotate_center_to_turret_rotate_center.get_clockwise_rotated(-self.hull_rotate_angle))-
                                 self.mouse_position) # 计算当前鼠标位置与车辆炮塔旋转中心的夹角
        self.expecting_pointing_angle=math.atan2(gun_pointing.y,gun_pointing.x)*180.0/3.1415926
        self.expecting_pointing_angle+=180.0 # 计算玩家期望的炮口指向

        # 判断顺时针与逆时针旋转
        self.turret_rotate_angle+=360.0 if(self.turret_rotate_angle<0.0) else 0.0
        self.turret_rotate_angle -= 360.0 if (self.turret_rotate_angle >= 360.0) else 0.0

        angle_delta=self.expecting_pointing_angle-self.turret_rotate_angle
        reverse:bool=abs(angle_delta) > 180.0
        if(self.turret_rotate_speed *delta >=abs(angle_delta)):
            self.turret_rotate_angle=self.expecting_pointing_angle
        else:
            self.turret_rotate_angle+=self.turret_rotate_speed*delta if(reverse != (angle_delta > 0)) else -self.turret_rotate_speed*delta

        # 调用武器的更新逻辑
        self.main_gun.on_update(delta)
        self.coaxial_mg.on_update(delta)
        self.hull_mg.on_update(delta)

        # 处理换弹请求
        if ((self.is_pressing_R and not self.main_gun.full()) or self.main_gun.empty()) and not self.main_gun.get_reloading():
            # 调试信息
            print(f"Log::main gun {self.main_gun.get_name()} reload.")
            self.main_gun.reload()

        if ((self.is_pressing_R and not self.coaxial_mg.full()) or self.coaxial_mg.empty()) and not self.coaxial_mg.get_reloading():
            # 调试信息
            print(f"Log::coaxial MG {self.coaxial_mg.get_name()} reload.")
            self.coaxial_mg.reload()

        if ((self.is_pressing_R and not self.hull_mg.full()) or self.hull_mg.empty()) and not self.hull_mg.get_reloading():
            # 调试信息
            print(f"Log::hull MG {self.hull_mg.get_name()} reload.")
            self.hull_mg.reload()

        # 处理切换弹种请求
        if(self.is_pressing_SPACE):
            print(f"Log::{self.main_gun.name} switch shell.")
            self.main_gun.switch_shell()
            self.is_pressing_SPACE=False

        # 处理开火请求
        if self.is_pressing_left_mouse and self.main_gun.get_available():
            # 位置计算过程: 车体几何中心->车体旋转中心->炮塔旋转中心->炮管顶端
            # 射弹生成时会偏移一段距离, 以保证不会遮盖炮管. 该部分逻辑在Shell派生类的构造函数中实现, 此处无需考虑
            self.main_gun.fire(
                self.position + self.hull_center_to_rotate_center + self.hull_rotate_center_to_turret_rotate_center.get_clockwise_rotated(-self.hull_rotate_angle) +
                self.turret_rotate_center_to_turret_main_gun.get_clockwise_rotated(-self.turret_rotate_angle),
                Vector2D(x=1.0, y=0.0).get_clockwise_rotated(-self.turret_rotate_angle)
            )

        if self.is_pressing_right_mouse and self.coaxial_mg.get_available():
            # 位置计算过程: 车体几何中心->车体旋转中心->炮塔旋转中心->同轴机枪口
            self.coaxial_mg.fire(
                self.position + self.hull_center_to_rotate_center + self.hull_rotate_center_to_turret_rotate_center.get_clockwise_rotated(-self.hull_rotate_angle) +
                self.turret_rotate_center_to_coaxial_mg.get_clockwise_rotated(-self.turret_rotate_angle),
                Vector2D(x=1.0, y=0.0).get_clockwise_rotated(-self.turret_rotate_angle)
            )

        if self.is_pressing_left_shift and self.hull_mg.get_available():
            # 位置计算过程: 车体几何中心->车体机枪口
            self.hull_mg.fire(
                self.position + self.hull_center_to_rotate_center + self.hull_rotate_center_to_hull_mg.get_clockwise_rotated(-self.hull_rotate_angle),
                Vector2D(x=1.0, y=0.0).get_clockwise_rotated(-self.hull_rotate_angle)
            )

    def on_render(self, camera:Camera):
        camera.render_texture_central(self.hull_texture,self.position,self.hull_rotate_angle,self.hull_rotate_center)

        turret_position:Vector2D=(self.position+self.hull_center_to_rotate_center+
                                  self.hull_rotate_center_to_turret_rotate_center.get_clockwise_rotated(-self.hull_rotate_angle)+
                                  self.turret_rotate_center_to_center)

        camera.render_texture_central(self.turret_texture,turret_position,self.turret_rotate_angle,self.turret_rotate_center)

    def on_input(self,event:sdl2.SDL_Event):
        match event.type:
            case sdl2.SDL_KEYDOWN:
                match event.key.keysym.sym:
                    case sdl2.SDLK_a:
                        self.is_pressing_A = True
                    case sdl2.SDLK_d:
                        self.is_pressing_D = True
                    case sdl2.SDLK_w:
                        self.is_pressing_W = True
                    case sdl2.SDLK_s:
                        self.is_pressing_S = True
                    case sdl2.SDLK_r:
                        self.is_pressing_R = True
                    case sdl2.SDLK_SPACE:
                        self.is_pressing_SPACE = True
                    case sdl2.SDLK_LSHIFT:
                        self.is_pressing_left_shift = True
            case sdl2.SDL_KEYUP:
                match event.key.keysym.sym:
                    case sdl2.SDLK_a:
                        self.is_pressing_A = False
                    case sdl2.SDLK_d:
                        self.is_pressing_D = False
                    case sdl2.SDLK_w:
                        self.is_pressing_W = False
                    case sdl2.SDLK_s:
                        self.is_pressing_S = False
                    case sdl2.SDLK_r:
                        self.is_pressing_R = False
                    case sdl2.SDLK_SPACE:
                        self.is_pressing_SPACE = False
                    case sdl2.SDLK_LSHIFT:
                        self.is_pressing_left_shift = False
            case sdl2.SDL_MOUSEMOTION:
                self.mouse_position=Vector2D(x=event.motion.x,y=event.motion.y)
            case sdl2.SDL_MOUSEBUTTONDOWN:
                match event.button.button:
                    case sdl2.SDL_BUTTON_LEFT:
                        self.is_pressing_left_mouse = True
                    case sdl2.SDL_BUTTON_RIGHT:
                        self.is_pressing_right_mouse = True
            case sdl2.SDL_MOUSEBUTTONUP:
                match event.button.button:
                    case sdl2.SDL_BUTTON_LEFT:
                        self.is_pressing_left_mouse = False
                    case sdl2.SDL_BUTTON_RIGHT:
                        self.is_pressing_right_mouse = False