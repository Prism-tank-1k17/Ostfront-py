from manager import resources_manager
from vector2d import Vector2D
from vehicle.tank.tank import Tank
from gun import dt,zis_53

class T3485(Tank):
    def __init__(self):
        super().__init__()

        self.hull_texture = resources_manager.ResourcesManager().find_texture("t_34_85_hull")
        self.turret_texture = resources_manager.ResourcesManager().find_texture("t_34_85_turret")

        self.position = Vector2D(x=0, y=0)

        self.hull_rotate_angle = 0.0
        self.hull_rotate_center = Vector2D(x=98, y=50)
        self.turret_rotate_angle = 0.0
        self.turret_rotate_center = Vector2D(x=50, y=35)

        self.hull_rotate_speed = 12
        self.turret_rotate_speed = 17

        self.hull_center_to_rotate_center = Vector2D(x=self.hull_rotate_center.x, y=self.hull_rotate_center.y) - Vector2D(x=100, y=50)
        self.hull_rotate_center_to_turret_rotate_center = Vector2D(x=17, y=0)
        self.turret_rotate_center_to_center = Vector2D(x=50, y=0)

        self.main_gun = zis_53.Zis53()
        self.hull_mg = dt.DT()
        self.coaxial_mg = dt.DT()

        self.expecting_pointing_angle = 0.0
        self.mouse_position = Vector2D(x=0.0, y=0.0)

        self.hull_rotate_center_to_hull_main_gun = Vector2D(x=0.0, y=0.0)
        self.hull_rotate_center_to_hull_mg = Vector2D(x=85.0, y=19.0)

        self.turret_rotate_center_to_turret_main_gun = Vector2D(x=150.0, y=0.0)
        self.turret_rotate_center_to_coaxial_mg = Vector2D(x=47.0, y=12.0)