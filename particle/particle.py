from camera import Camera
from vector2d import Vector2D
from animation import Animation

class Particle:
    def __init__(self,position:Vector2D):
        super().__init__()

        self.animation = Animation()
        self.position = position
        self.removable = False

        self.animation.set_position(position)

    def on_update(self,delta:float):
        self.animation.on_update(delta)

    def on_render(self,camera:Camera):
        self.animation.on_render(camera)