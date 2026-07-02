import math

from collision_box import CollisionBox
from enemy.enemy import Enemy
from shell.shell import Shell
from timer import Timer
from vector2d import Vector2D


class Explode(Shell):
    def __init__(self, position:Vector2D,explode_charge:float,name:str):
        super().__init__(position,Vector2D(x=0,y=0))

        self.name= name

        self.explosive_charge = explode_charge
        self.penetration=104*pow(explode_charge, 0.33)

        self.r=96*pow(explode_charge, 0.33)

        self.collision_box()._position=position
        self.collision_box().set_size(Vector2D(x=self.r,y=self.r))
        self.collision_box()._angle=0

        self.unavailable_timer=Timer()
        self.unavailable_timer.set_one_shot(True)
        self.unavailable_timer.set_wait_time(0.05)
        self.unavailable_timer.set_callback(self._unavailable_timer_callback)

    def _unavailable_timer_callback(self):
        self.removable=True

    def on_update(self, delta):
        self.unavailable_timer.on_update(delta)

    def on_render(self, delta):
        return

    def hit_target(self,enemy:Enemy):
        if enemy.unique_id in self.over_penetrate_set:
            return

        self.over_penetrate_set.add(enemy.unique_id)

        distance:float=(math.sqrt(pow(self.position.x-enemy.position.x,2)+pow(self.position.y-enemy.position.y,2))-
                        enemy.collision_box()._max_length_of_aabb)

        if(distance>=self.r):
            return
        distance=0 if distance<0 else distance

        if(distance<(self.r*0.15)):
            distance_decay:float=(self.r*0.2-distance)/(self.r*0.3)
            if(self.penetration>=enemy.armor):
                damage:float=1000*math.sqrt(self.explosive_charge)*(self.penetration-enemy.armor)/(self.penetration)*distance_decay
                enemy.deal_damage(damage)
                print(f"Log::Collide accomplished, {self.name} OVERPRESSURE {enemy.name}, damage = {damage}")

        distance_decay:float=(self.r-distance)/self.r
        distance_decay*=distance_decay

        damage:float=500 * math.sqrt(self.explosive_charge) * ((20-enemy.armor)*0.01) * distance_decay
        damage=0 if damage<0 else damage
        enemy.deal_damage(damage)

        print(f"Log::Collide accomplished, {self.name} HIT {enemy.name}, damage = {damage}")