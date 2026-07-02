from sdl2 import SDL_Texture

from camera import Camera
from enemy.enemy_apc import EnemyAPC

class EnemyTank(EnemyAPC):
    def __init__(self):
        super().__init__()
        self.turret:SDL_Texture=None

    def on_render(self,camera:Camera):
        camera.render_texture_central(self.texture, self.position)
        camera.render_texture_central(self.turret, self.position)
        if (self.percentage_HP < 1.0):
            self.draw_HP_bar(camera)