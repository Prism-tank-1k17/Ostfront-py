import sdl2
from camera import Camera

class Scene():
    def __init__(self):
        super().__init__()

    def on_enter(self):
        pass

    def on_update(self,delta:float):
        pass

    def on_render(self,camera:Camera):
        pass

    def on_input(self,event:sdl2.SDL_Event):
        pass

    def on_exit(self):
        pass