from camera import Camera
from manager.manager_meta import ManagerMeta
from particle.particle import Particle


class ParticleManager(metaclass=ManagerMeta):
    def __init__(self):
        self.particle_list:list[Particle] = []

    def register_particle(self, particle:Particle):
        self.particle_list.append(particle)

    def on_update(self, delta:float):
        for particle in self.particle_list:
            particle.on_update(delta)

        self.particle_list[:] = (particle for particle in self.particle_list if not particle.removable)


    def on_render(self, camera:Camera):
        for particle in self.particle_list:
            particle.on_render(camera)

    def clear(self):
        self.particle_list:list[Particle] = []

