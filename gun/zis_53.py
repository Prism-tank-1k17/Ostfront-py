from gun.gun import Gun
from manager.projectile_manager import ProjectileManager
from shell.shell_type import ShellType
from vector2d import Vector2D
from manager.resources_manager import ResourcesManager
from shell.ap.br_365_a import BR365A
from shell.ap.br_365_p import BR365P
from shell.he.o_365_k import O365K

from sdl2 import SDL_Texture


class Zis53(Gun):
    def __init__(self):
        super().__init__()

        self.name: str = "85mm Zis-53 L/51.5"

        self.shell_capacity: int = 1
        self.current_shell_num: int = self.shell_capacity

        self.shell_list: list[ShellType] = [ShellType.BR365A, ShellType.BR365P, ShellType.O365K]
        self.shell_avatar_list: list[SDL_Texture] = [ResourcesManager().find_texture("br_365_a_avatar"),
                                                     ResourcesManager().find_texture("br_365_p_avatar"),
                                                     ResourcesManager().find_texture("o_365_k_avatar")]
        self.shell_name_list: list[str] = ["BR-365A[风帽穿甲榴弹]", "BR-365P[硬芯穿甲弹]", "O-365K[高爆弹]"]

        self.shell_list_index: int = 0
        self.shell_list_capacity: int = len(self.shell_list)

        self.accuracy: float = 1.0

        self.reload_timer.set_wait_time(9.6)
        self.shoot_timer.set_wait_time(9.6)

        self.avatar = None

    def fire(self, position: Vector2D, direction: Vector2D) -> None:
        shell = None
        match self.shell_list[self.shell_list_index]:
            case ShellType.BR365A:
                shell = BR365A(position, direction)
                pass
            case ShellType.BR365P:
                shell = BR365P(position, direction)
                pass
            case ShellType.O365K:
                shell = O365K(position, direction)
                pass
            case _:
                print(f"Warrning::Unexpected ShellType for gun {self.name}.")
                shell = BR365A(position, direction)

        ProjectileManager().register_projectile(shell)

        self.available = False
        self.current_shell_num -= 1

        # 调试信息
        print(f"Log::{self.name} fired, shell: {shell.name}")

    def get_avatar(self) -> SDL_Texture:
        return self.shell_avatar_list[self.shell_list_index]
