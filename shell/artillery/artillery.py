from collision_box import CollisionLayer
from manager.particle_manager import ParticleManager
from manager.projectile_manager import ProjectileManager
from particle.smoke import Smoke
from shell.explode import Explode
from shell.shell import Shell
from vector2d import Vector2D
from timer import Timer
from enemy.enemy import Enemy


class Artillery(Shell):
    def __init__(self,position:Vector2D,destination:Vector2D):
        _direction: Vector2D = (destination - position).get_unitized()

        super().__init__(position,_direction)

        self.destination: Vector2D = destination  # 目标点
        self.smoke: Timer = Timer()  # 发烟效果计时器
        self.smoke_ready: bool = False  # 发烟标记
        self.smoke_offset: Vector2D = None  # 发烟位置偏移

        self.smoke.set_one_shot(False)
        self.smoke.set_callback(self._smoke_callback)

        self.collision_box().set_availible(False) # 禁用碰撞箱检测
        self.collision_box().set_positive_collision_layer(CollisionLayer.CL_None)
        self.collision_box().set_negative_collision_layer(CollisionLayer.CL_None)

    def _smoke_callback(self):
        self.smoke_ready = True

    def on_update(self, delta: float):
        self.smoke.on_update(delta)
        _delta: Vector2D = self.position - self.destination # 距离目标点的差值
        __delta: Vector2D = self.direction.get_unitized() * self.velocity * delta # 位移

        if __delta.length() >= _delta.length(): # 若位移大于等于到目标点的距离
            self.position = self.destination
            self.on_explode()
            self.removable = True

        self.position += __delta

        # 边界检查
        if not (-1500 <= self.position.x <= 1800 and -100 <= self.position.y <= 1000):
            self.removable = True

        if self.smoke_ready:
            self.spawn_smoke()
            self.smoke_ready = False

    def hit_target(self, enemy: Enemy) -> None:
        print(f"ERROR::Unexpected call of function hit_target() of {self.name}, the artillery should not collide with other object.")

    def on_explode(self): # 生成冲击波, 派生类的同名方法中应根据装药大小生成爆破特效, 然后显式地调用该方法
        ProjectileManager().register_projectile(Explode(self.position,self.explosive_charge,self.name))

    def spawn_smoke(self) -> None:
        ParticleManager().register_particle(Smoke(self.position + self.smoke_offset))