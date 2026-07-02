import sdl2
from sdl2 import SDL_Texture, SDL_DestroyTexture

from camera import Camera
from manager.resources_manager import ResourcesManager
from manager.sundry_manager import SundryManager
from ui.ui import UI
from vector2d import Vector2D


class KeyTips(UI):
    def __init__(self):
        super().__init__()

        self.background=ResourcesManager().find_texture("ui_background_key_tips")

        self.hidden:bool=False
        self.hidden_background=ResourcesManager().find_texture("ui_background_hidden_key_tips")

        camera = SundryManager().read("camera")

        self.hidden_text_tip: SDL_Texture = camera.string_to_texture("按[Tab]展开操作提示")

        init_list_key:list[str]=["W / S",
                                 "A / D",
                                 "Space",
                                 "鼠标左键",
                                 "鼠标右键",
                                 "左Shift",
                                 "1 ~ 4",
                                 "鼠标中键",
                                 "R",
                                 "Tab",
                                 "Esc"]
        init_list_operation: list[str]=["前进 / 后退",
                                        "车体左转 / 右转",
                                        "切换弹种",
                                        "主炮开火",
                                        "同轴机枪开火",
                                        "航向机枪开火",
                                        "选择炮火支援",
                                        "引导炮火支援",
                                        "换弹",
                                        "关闭 / 显示操作提示",
                                        "退出"]

        self.tex_list_key:list[SDL_Texture]=[]
        self.tex_list_operation:list[SDL_Texture]=[]

        for string in init_list_key:
            self.tex_list_key.append(camera.string_to_texture(string))

        for string in init_list_operation:
            self.tex_list_operation.append(camera.string_to_texture(string))

    def __del__(self):
        SDL_DestroyTexture(self.hidden_text_tip)
        for tex in self.tex_list_key:
            SDL_DestroyTexture(tex)
        for tex in self.tex_list_operation:
            SDL_DestroyTexture(tex)

    def filp_hidden(self):
        self.hidden = not self.hidden

    def on_render(self, camera: Camera) -> None:
        offset=Vector2D(6,2)

        if(self.hidden):
            camera.render_UI(self.hidden_background, self.position)
            camera.render_UI(self.hidden_text_tip, self.position + offset)
            return

        camera.render_UI(self.background, self.position)

        for i in range(len(self.tex_list_key)):
            camera.render_UI(self.tex_list_key[i], self.position + offset)
            camera.render_UI(self.tex_list_operation[i], self.position + offset+Vector2D(85,0))

            offset.y+=18

    def on_input(self, event: sdl2.SDL_Event) -> None:
        match event.type:
            case sdl2.SDL_KEYUP:
                match event.key.keysym.sym:
                    case sdl2.SDLK_TAB:
                        self.filp_hidden()