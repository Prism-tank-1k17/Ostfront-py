from timer import Timer
from vector2d import Vector2D
from camera import Camera
import sdl2

class Animation:
    def __init__(self):
        self._position:Vector2D = Vector2D(x=0,y=0)
        self._angle:float = 0.0
        self._timer:Timer=Timer()
        self._center:Vector2D = Vector2D(x=0,y=0)
        self._loop:bool = False
        self._idx_frame:int = 0
        self._texture_list:list[sdl2.SDL_Texture]=[]
        self._on_finish=None

        self._timer.set_one_shot(False)

        self._timer.set_callback(self._callback)

    def _callback(self):
        self._idx_frame += 1
        if (self._idx_frame >= len(self._texture_list)):
            if (self._loop):
                self._idx_frame = 0
            else:
                self._idx_frame = len(self._texture_list) - 1
            if (not self._loop and self._on_finish is not None):
                self._on_finish()

    def reset(self):
        self._timer.restart()
        self._idx_frame = 0

    def set_position(self, pos:Vector2D):
        self._position = pos

    def set_angle(self, angle:float):
        self._angle = angle

    def set_center(self, center:Vector2D):
        self._center = center

    def set_loop(self, loop:bool):
        self._loop = loop

    def set_interval(self, interval:float):
        self._timer.set_wait_time(interval)

    def set_on_finish(self, callback):
        self._on_finish = callback

    def set_rotation(self, angle:float):
        self._angle = angle

    def add_texture(self, texture_list:list[sdl2.SDL_Texture]):
        for texture in texture_list:
            self._texture_list.append(texture)

    def get_texture(self, index:int):
        return self._texture_list[index]

    def on_update(self, delta:float):
        self._timer.on_update(delta)

    def on_render(self,camera:Camera):
        camera.render_texture_central(self._texture_list[self._idx_frame], self._position, self._angle, self._center)
