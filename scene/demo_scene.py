import sdl2

from camera import Camera
from manager.collision_manager import CollisionManager
from manager.enemy_manager import EnemyManager
from manager.particle_manager import ParticleManager
from manager.reinforcement_manager import ReinforcementManager
from scene.scene import Scene
from manager.resources_manager import ResourcesManager
from manager.projectile_manager import ProjectileManager
from ui.key_tips import KeyTips
from ui.reinforcement_state import ReinforcementState
from ui.rp_state import RPState
from vector2d import Vector2D
from reinforcement.bm_37 import BM37
from reinforcement.ml_20 import ML20
from reinforcement.b_4 import B4
from reinforcement.bm_31_12 import BM3112
from vehicle.tank.t_34_85_1944 import T3485
from ui.weapon_state import WeaponState

from sdl2 import SDL_Texture


class DemoScene(Scene):
    def __init__(self):
        super().__init__()

        self.vehicle = None

        self.background:SDL_Texture=None
        self.defence_line:SDL_Texture=None

        self.main_gun_ui:WeaponState=None
        self.hull_mg_ui:WeaponState=None
        self.coaxial_mg_ui:WeaponState=None

        self.reinforcement:list[ReinforcementState]=[]

        self.rp_statue:RPState=None

        self.key_tips=None

    def on_enter(self):
        self.vehicle = T3485()
        self.vehicle.set_position(Vector2D(x=150,y=450))

        ReinforcementManager().register_reinforcement(BM37())
        ReinforcementManager().register_reinforcement(ML20())
        ReinforcementManager().register_reinforcement(B4())
        ReinforcementManager().register_reinforcement(BM3112())

        for i in range(4):
            self.reinforcement.append(ReinforcementState(ReinforcementManager().reinforcement_list[i],i+1))
            self.reinforcement[i].position=Vector2D(x=120,y=700+55*i)

        self.rp_statue=RPState()

        self.rp_statue.position=Vector2D(x=70,y=660)

        self.main_gun_ui=WeaponState(self.vehicle.main_gun)
        self.hull_mg_ui=WeaponState(self.vehicle.hull_mg)
        self.coaxial_mg_ui=WeaponState(self.vehicle.coaxial_mg)

        self.main_gun_ui.position=Vector2D(550, 830)
        self.hull_mg_ui.position=Vector2D(800, 830)
        self.coaxial_mg_ui.position=Vector2D(1050, 830)

        self.background=ResourcesManager().find_texture("ground")
        self.defence_line=ResourcesManager().find_texture("defence_line")

        self.key_tips=KeyTips()
        self.key_tips.position=Vector2D(x=20,y=20)

        print("DemoScene construction accomplished.")

    def on_update(self,delta:float):
        self.vehicle.on_update(delta)

        EnemyManager().on_update(delta)
        ProjectileManager().on_update(delta)
        ReinforcementManager().on_update(delta)
        CollisionManager().process_collide()
        ParticleManager().on_update(delta)

    def on_render(self,camera:Camera):
        camera.render_texture(self.background,Vector2D(x=0,y=0))
        camera.render_texture_central(self.defence_line,Vector2D(x=425,y=450))

        self.vehicle.on_render(camera)

        ProjectileManager().on_render(camera)
        EnemyManager().on_render(camera)
        ParticleManager().on_render(camera)


        self.main_gun_ui.on_render(camera)
        self.hull_mg_ui.on_render(camera)
        self.coaxial_mg_ui.on_render(camera)

        self.rp_statue.on_render(camera)

        for i in range(4):
            self.reinforcement[i].on_render(camera)

        self.key_tips.on_render(camera)

    def on_input(self,event:sdl2.SDL_Event):
        self.vehicle.on_input(event)
        self.key_tips.on_input(event)
        ReinforcementManager().on_input(event)

    def on_exit(self):
        ProjectileManager().clear()