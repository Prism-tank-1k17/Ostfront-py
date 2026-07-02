import ctypes

from sdl2 import SDL_QueryTexture

from camera import Camera,GeneralRect
from manager.resources_manager import ResourcesManager
from ui.ui import UI
from gun.gun import Gun
from vector2d import Vector2D


class WeaponState(UI):
    def __init__(self, sync_with:Gun):
        super().__init__()

        self.sync_with = sync_with

        self.background=ResourcesManager().find_texture("ui_background_weapon")
        self.reload_bar=ResourcesManager().find_texture("reload_bar")

        self.weapon_name=sync_with.name

        _w = ctypes.c_int()
        _h = ctypes.c_int()

        SDL_QueryTexture(self.background, None, None, ctypes.byref(_w), ctypes.byref(_h))

        self.w=_w.value
        self.h=_h.value

        SDL_QueryTexture(self.reload_bar, None, None, ctypes.byref(_w), ctypes.byref(_h))

        self.reload_bar_h=_h.value

        self.central_to_weapon_name=Vector2D(x=-(self.w/2.0)+4,y=-(self.h/2.0)-22)
        self.central_to_shell_name=self.central_to_weapon_name+Vector2D(x=0.0,y=18.0)
        self.central_to_mag_statue=Vector2D(x=-(self.w/2.0)+4,y=(self.h/2.0)-4)
        self.central_to_reload_bar=Vector2D(x=-(self.w/2.0),y=(self.h/2.0)-3)

    def on_render(self, camera: Camera):
        avatar=self.sync_with.get_avatar()

        camera.render_UI_central(self.background, self.position)
        camera.render_UI_central(avatar, self.position)

        dst_rect_reload_bar:GeneralRect=GeneralRect(x=self.position.x+self.central_to_reload_bar.x,
                                                    y=self.position.y+self.central_to_reload_bar.y,
                                                    w=self.w*self.sync_with.get_reload_progress(),
                                                    h=self.reload_bar_h)

        camera.src_render_UI(self.reload_bar,None,dst_rect_reload_bar,0,None)

        shell_name=self.sync_with.get_shell_name()
        mag_state=self.sync_with.get_mag_status()

        camera.render_string_UI(self.weapon_name,self.position+self.central_to_weapon_name)
        camera.render_string_UI(shell_name,self.position+self.central_to_shell_name)
        camera.render_string_UI(mag_state,self.position+self.central_to_mag_statue)