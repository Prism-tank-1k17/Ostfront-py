import ctypes

from sdl2 import SDL_QueryTexture

from camera import Camera
from manager.reinforcement_manager import ReinforcementManager
from manager.resources_manager import ResourcesManager
from ui.ui import UI
from vector2d import Vector2D


class RPState(UI):
    def __init__(self):
        super().__init__()
        self.background = ResourcesManager().find_texture("ui_mp_background")

        w = ctypes.c_int()
        h = ctypes.c_int()

        SDL_QueryTexture(self.background, None, None, ctypes.byref(w), ctypes.byref(h))

        self.offset = Vector2D(-w.value * 0.5 + 2, -h.value * 0.5 - 3)

    def on_render(self,camera: Camera):
        camera.render_UI_central(self.background, self.position)
        text:str="RP "+ReinforcementManager().rp.__str__()
        camera.render_string_UI(text, self.position+self.offset)
