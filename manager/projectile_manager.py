from camera import Camera
from manager.manager_meta import ManagerMeta
from shell.shell import Shell

class ProjectileManager(metaclass=ManagerMeta):
	def __init__(self):
		self.projectile_list:list[Shell] = []

	def register_projectile(self, projectile:Shell):
		self.projectile_list.append(projectile)

	def on_render(self, camera:Camera):
		for projectile in self.projectile_list:
			projectile.on_render(camera)

	def on_update(self, delta: float) -> None:
		for proj in self.projectile_list:
			proj.on_update(delta)

		dead = [proj for proj in self.projectile_list if proj.removable]
		self.projectile_list[:] = (p for p in self.projectile_list if not p.removable)

		for proj in dead:
			proj.on_disable()
			print(f"Log::Projectile {proj.name} deleted. {len(self.projectile_list)} left.")

	def clear(self):
		self.projectile_list:list[Shell] = []