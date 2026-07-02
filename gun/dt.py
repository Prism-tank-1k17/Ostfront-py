from gun.gun import Gun
from manager.projectile_manager import ProjectileManager
from shell.bullet.b_762_54 import B76254
from shell.shell_type import ShellType
from vector2d import Vector2D
from manager.resources_manager import ResourcesManager

from sdl2 import SDL_Texture

class DT(Gun):
    def __init__(self):
        super().__init__()

        self.name: str = "DT"

        self.shell_capacity: int = 63
        self.current_shell_num: int = self.shell_capacity

        self.shell_list: list[ShellType] = [ShellType.B76254]
        self.shell_name_list: list[str] = ["7.62x54mmR"]
        self.shell_avatar_list: list[SDL_Texture] = [None]
        self.shell_list_index: int = 0
        self.shell_list_capacity: int = len(self.shell_list)

        self.accuracy: float = 2.0

        self.reload_timer.set_wait_time(5.0)  # 装填时间5秒
        self.shoot_timer.set_wait_time(0.1)  # 理论射速 600 发 / 分钟

        self.avatar = ResourcesManager().find_texture("dt_avatar")

    def fire(self, position: Vector2D, direction: Vector2D) -> None:
        """
        关于fire函数, 每个派生类都应该根据弹种列表实现自己的逻辑
        一旦调用就会生成一次射弹, 故条件判断应在上层调用时完成
        """


        shell = B76254(position, direction)
        ProjectileManager().register_projectile(shell)

        self.available = False
        self.current_shell_num -= 1
        self.shoot_timer.restart()

        print(f"Log::{self.name} fired, shell: {shell.name}")# 调试信息

    def get_avatar(self) -> SDL_Texture:
        """
        获取用于渲染 UI 的图标贴图. 对于轻武器, 返回武器本身的贴图;
        对于重武器, 返回当前弹种的贴图
        """
        return self.avatar