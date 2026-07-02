import ctypes

from sdl2 import SDL_QueryTexture

from camera import Camera, GeneralRect
from manager.reinforcement_manager import ReinforcementManager
from manager.resources_manager import ResourcesManager
from reinforcement.reinforcement import Reinforcement
from ui.ui import UI
from vector2d import Vector2D


class ReinforcementState(UI):
    def __init__(self,sync_with:Reinforcement,code = 0):
        super().__init__()

        self.sync_with = sync_with
        self.name=sync_with.name
        self.cost=sync_with.cost.__str__()+" RP"
        self.code=code.__str__()

        self.num_code=code

        self.background=ResourcesManager().find_texture("ui_reinforcement_background")
        self.unavaible_cover=ResourcesManager().find_texture("ui_reinforcement_unavaible_cover")
        self.selected_cover=ResourcesManager().find_texture("ui_reinforcement_selected_cover")
        self.ongoing_cover=ResourcesManager().find_texture("ui_reinforcement_ongoing_cover")
        self.reload_bar=ResourcesManager().find_texture("reload_bar")

        _w = ctypes.c_int()
        _h = ctypes.c_int()

        SDL_QueryTexture(self.background, None, None, ctypes.byref(_w), ctypes.byref(_h))

        self.w=_w.value
        self.h=_h.value

        SDL_QueryTexture(self.reload_bar,None,None,ctypes.byref(_w), ctypes.byref(_h))

        self.reload_bar_w=_w.value
        self.reload_bar_h=_h.value

        self.name_offset=Vector2D( -(self.w / 2.0) + 4,-(self.h / 2.0) - 4 )
        self.cost_offset=Vector2D( -(self.w / 2.0) + 4,(self.h / 2.0) - 22 )
        self.code_offset=Vector2D( (self.w / 2.0) - 10,(self.h / 2.0) - 22 )
        self.reload_bar_offset=Vector2D( -(self.w / 2.0),(self.h / 2.0) - 3 )

    def on_render(self, camera:Camera):
        camera.render_UI_central(self.background, self.position)
        camera.render_string_UI(self.name,self.position+self.name_offset)
        camera.render_string_UI(self.cost,self.position+self.cost_offset)
        camera.render_string_UI(self.code,self.position+self.code_offset)

        if(self.sync_with.on_going):
            camera.render_UI_central(self.ongoing_cover,self.position)
        elif(not self.sync_with.ready):
            camera.render_UI_central(self.unavaible_cover,self.position)

            dst_rect_reload_bar: GeneralRect = GeneralRect(x=self.position.x + self.reload_bar_offset.x,
                                                           y=self.position.y + self.reload_bar_offset.y,
                                                           w=self.w * self.sync_with.get_reload_progress(),
                                                           h=self.reload_bar_h)

            camera.src_render_UI(self.reload_bar, None, dst_rect_reload_bar, 0, None)

        if(self.num_code==ReinforcementManager().reinforcement_index):
            camera.render_UI_central(self.selected_cover,self.position)