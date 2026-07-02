from enemy.enemy import Enemy
from shell.shell import Shell
from shell.explode import Explode
from vector2d import Vector2D
from manager.projectile_manager import ProjectileManager

class HE(Shell):
    def __init__(self,position,direction):
        super().__init__(position,direction)

    def hit_target(self, target: Enemy) -> None:
        self.removable = True  # 销毁射弹
        self.on_explode()  # 生成爆破

    def on_explode(self) -> None:
        offset: Vector2D = self.direction.get_unitized() * (self.w / 2.0) # 设置偏移量, 将爆破生成于弹头处而非弹体中心
        ProjectileManager().register_projectile(Explode(self.position + offset, self.explosive_charge,self.name))