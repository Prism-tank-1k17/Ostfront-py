from sdl2 import SDL_Event

from camera import Camera
from manager.manager_meta import ManagerMeta
from scene.scene import Scene

class SceneManager(metaclass=ManagerMeta):
    def __init__(self):
        self.current_scene:Scene = None

    def set_current_scene(self, scene: Scene):
        if(self.current_scene is not None):
            self.current_scene.on_exit()
        self.current_scene = scene
        self.current_scene.on_enter()

    def on_update(self, delta: float):
        if(self.current_scene is not None):
            self.current_scene.on_update(delta)

    def on_render(self, camera: Camera):
        if(self.current_scene is not None):
            self.current_scene.on_render(camera)

    def on_input(self, event: SDL_Event):
        if(self.current_scene is not None):
            self.current_scene.on_input(event)

    def get_current_scene(self):
        return self.current_scene