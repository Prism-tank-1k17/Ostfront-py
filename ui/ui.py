from vector2d import Vector2D
from camera import Camera
import sdl2

class UI:
    def __init__(self):
        self.position: Vector2D = None

    def on_render(self, camera: Camera) -> None:
        pass

    def on_input(self, event: sdl2.SDL_Event) -> None:
        pass

    def set_position(self, position: Vector2D) -> None:
        self.position = position