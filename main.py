import sys
import os

def get_base_path():
    """获取程序基目录"""
    if getattr(sys, 'frozen', False):
        # release
        return os.path.dirname(sys.executable)
    else:
        # debug
        return os.path.dirname(os.path.abspath(__file__))

dll_path = get_base_path()
os.environ["PYSDL2_DLL_PATH"] = dll_path

import sdl2

from sdl2.sdlimage import *
from sdl2.sdlmixer import *
from sdl2.sdlttf import *

from time import *
from sdl2 import *

from camera import Camera
from manager.resources_manager import ResourcesManager
from manager.sundry_manager import SundryManager

from manager.scene_manager import SceneManager
from scene.demo_scene import DemoScene

# 初始化 SDL
SDL_Init(SDL_INIT_EVERYTHING)
IMG_Init(IMG_INIT_JPG | IMG_INIT_PNG)
Mix_Init(MIX_INIT_MP3)
TTF_Init()

Mix_OpenAudio(44100, MIX_DEFAULT_FORMAT, 2, 2048)

# 创建窗口
window: SDL_Window = SDL_CreateWindow("Ostfront".encode("utf-8"),
                                      SDL_WINDOWPOS_CENTERED, SDL_WINDOWPOS_CENTERED,
                                      1600, 900, SDL_WINDOW_SHOWN
                                      )
# 创建SDL渲染器
renderer: SDL_Renderer = SDL_CreateRenderer(window, -1, SDL_RENDERER_ACCELERATED)
SDL_RenderSetLogicalSize(renderer, 1600, 900)

event: SDL_Event = SDL_Event()
running: bool = True

frame_duration: float = 1 / 144  # 单个帧持续时间, 单位::s
last_frame: float = time()  # 上一帧的时刻

ResourcesManager().load(renderer)

font = TTF_OpenFont("resources/SourceHanSansCN-Regular.otf".encode("utf-8"), 16)

main_camera = Camera(renderer, font)
SundryManager().register("camera",main_camera)

"""调试区"""

SceneManager().set_current_scene(DemoScene())

"""主循环"""

while (running):
    while (SDL_PollEvent(event)):
        match event.type:
            case sdl2.SDL_QUIT:
                running = False
            case sdl2.SDL_KEYUP:
                match event.key.keysym.sym:
                    case sdl2.SDLK_ESCAPE:
                        running = False
        SceneManager().on_input(event)

    frame_start: float = time()  # 当前帧开始时的时刻
    delta: float = frame_start - last_frame  # 距上一帧结束的时间

    SceneManager().on_update(delta)

    SDL_RenderClear(renderer)

    SceneManager().on_render(main_camera)

    SDL_RenderPresent(renderer)

    last_frame = frame_start  # 更新帧结束时刻
    sleep_time = frame_duration - (time() - frame_start)
    if sleep_time > 0:
        sleep(sleep_time)

# 清理资源
SDL_DestroyWindow(window)
SDL_Quit()

"""pyinstaller -F -w main.py"""