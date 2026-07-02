import ctypes

from sdl2 import SDL_QueryTexture

from manager.particle_manager import ParticleManager
from particle.explode_afx_tier3 import ExplodeAfxTier3
from shell.he.he import HE
from manager.resources_manager import ResourcesManager
from vector2d import Vector2D
from collision_box import CollisionLayer


class O365K(HE):
    def __init__(self, position, direction):
        super().__init__(position, direction)
        self.name = "O-365K"
        self.texture=ResourcesManager().find_texture("85_mm_shell")

        _w = ctypes.c_int()
        _h = ctypes.c_int()

        SDL_QueryTexture(self.texture, None, None, ctypes.byref(_w), ctypes.byref(_h))

        self.w:int=_w.value
        self.h:int=_h.value

        self.center=Vector2D(x=self.w/2.0,y=self.h/2.0)
        self.position+=(self.direction.get_unitized())*(self.center.x)
        self.angle=180.0+self.direction.to_angle()

        self.velocity=1440.0
        self.penetration=1
        self.explosive_charge=0.741
        self.base_damage=85

        self.collision_box()._position = self.position
        self.collision_box()._angle = self.angle
        self.collision_box().set_size(Vector2D(x=self.w,y=self.h))

    def _on_positive_collide_callback(self):
        print(f"Log::{self.name} collide with object ",end="")

    def _on_negative_collide_callback(self):
        print(f"{self.name}")

    def hit_target(self, target):
        super().hit_target(target)
        offset = self.direction.get_unitized() * (self.w / 2.0)
        ParticleManager().register_particle(ExplodeAfxTier3(self.position+offset))


"""
O365K(Vector2D position, Vector2D direction) {

	name = "O-365K";
	texture = ResourcesManager::instance()->find_texture("85_mm_shell");

	SDL_QueryTexture(texture, nullptr, nullptr, &w, &h);

	center = { w / 2.0f,h / 2.0f };
	this->position = position + (direction.getUnitize()) * (center.x);

	this->direction = direction;
	angle = 180.0f + direction.toAngle();

	velociety = 1440.0;
	penetration = 1;
	explosive_charge = 0.741;
	base_damage = 85;

	removable = 0;

	collision_box = CollisionManager::instance()->registerCollisionBox(this);
	collision_box->setPosition(position);
	collision_box->setSize({ w,h });
	collision_box->setAngle(angle);
	collision_box->setAvailible(1);
	collision_box->setPositiveCallback([&]() {
		std::cout << "Log::" << name << " collide with object ";
		});
	collision_box->setNegativeCallback([&]() {
		std::cout << name << std::endl;
		});
	collision_box->setPositiveCollisionLayer(CollisionBox::CollisionLayer::Enemy);
	collision_box->setNegativeCollisionLayer(CollisionBox::CollisionLayer::Projectile);
}
"""