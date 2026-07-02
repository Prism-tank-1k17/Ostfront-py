from sdl2 import SDL_Texture

from timer import Timer
from vector2d import Vector2D


class Gun:
    def __init__(self):
        super().__init__()

        self.name: str = None

        self.shell_capacity = 0  # 最大弹容
        self.current_shell_num = 0  # 当前弹头数量

        self.shell_list = []  # 所有可用弹头的列表
        self.shell_avatar_list = []  # 弹头贴图列表. 对于轻武器, 此数组空置; 对于坦克炮, 数组记录与 shell_list 相对的弹种的图标
        self.shell_name_list = []  # 弹头名称列表
        self.shell_list_index = 0  # 弹头列表索引
        self.shell_list_capacity = 0  # 弹头列表大小

        self.accuracy = 0.0  # 精度, 单位为度, 开火时使弹道随机在 (方向 +- accuracy) 范围内变化
        # 未实现

        self.available = True  # 当前是否可击发
        self.reloading = False  # 当前是否正在重新装填

        self.reload_timer = Timer()  # 重装填计时器. 倒计时结束时触发重装填完成的回调逻辑
        self.shoot_timer = Timer()  # 机炮 / 机枪的射击间隔计时器, 倒计时结束时完成射击间隔冷却完成的回调逻辑

        self.shoot_timer.set_callback(lambda: self._on_shoot_cooldown_complete())
        self.reload_timer.set_callback(lambda: self._on_reload_complete())

        self.shoot_timer.set_one_shot(True)
        self.reload_timer.set_one_shot(True)

        self.avatar = None  # 武器图标. 对于轻武器, 绑定武器本身的图标; 对于坦克炮, 绑定 nullptr

    def fire(self, position: Vector2D, direction: Vector2D):
        """
        关于fire函数, 每个派生类都应该根据弹种列表实现自己的逻辑
        一旦调用就会生成一次射弹, 故条件判断应在上层调用时完成
        """
        print("Error::Unexpected call at Gun::fire(), function has not been overrided by derived class.")  # 调试信息

    def reload(self):
        """
        关于 reload 函数, 由它启动重新装填计时器
        一旦调用就会执行一次重新装填的过程, 故条件判断应在上层调用时完成
        """
        self.available = 0
        self.reloading = 1
        self.current_shell_num = 0  # 清空弹仓
        self.reload_timer.restart()

    def on_update(self, delta):
        """逻辑处理, 负责推进两个计时器"""
        if self.reloading:
            # print(f"on reloading({self.get_reload_progress()}...)")
            self.reload_timer.on_update(delta)
        if not self.reloading and not self.available:
            self.shoot_timer.on_update(delta)

    def switch_shell(self):
        """切换弹种时强制换弹, 因频繁地切换弹种会导致 on_update 中的 reload() 函数在一轮过后无法被调用"""
        self.shell_list_index += 1
        self.shell_list_index %= self.shell_list_capacity
        self.reload()

    def get_avatar(self) -> SDL_Texture:
        """
        获取用于渲染 UI 的图标贴图. 对于轻武器, 返回武器本身的贴图;
        对于重武器, 返回当前弹种的贴图
        """
        print("Error::Unexpected call at Gun::get_avatar(), function has not been overrided by derived class.")  # 调试信息
        return None

    def get_name(self):
        """获取武器名称"""
        return self.name

    def get_shell_name(self):
        """获取当前弹种名称"""
        return self.shell_name_list[self.shell_list_index]

    def get_mag_status(self):
        """获取弹仓状态字符串"""
        return f"{self.current_shell_num} / {self.shell_capacity}"

    def empty(self):
        """检查弹仓是否为空"""
        return self.current_shell_num == 0

    def full(self):
        """检查弹仓是否已满"""
        return self.current_shell_num == self.shell_capacity

    def get_available(self):
        """获取当前是否可击发"""
        return self.available

    def get_reloading(self):
        """获取当前是否正在重新装填"""
        return self.reloading

    def get_reload_progress(self) -> float:
        """获取装填进度, 返回一个 0 ~ 1 之间的小数"""
        if self.reloading:
            return self.reload_timer.get_pass_time() / self.reload_timer.get_wait_time()
        return 0.0

    def _on_reload_complete(self) -> None:
        """装填完成回调"""

        print(f"Log::{self.name} reload accomplished.")# 调试信息
        self.current_shell_num = self.shell_capacity
        self.reloading = False
        self.available = True

    def _on_shoot_cooldown_complete(self) -> None:
        """射击冷却完成回调"""

        print(f"Log::{self.name} cold down accomplished.")# 调试信息
        if self.current_shell_num > 0:
            self.available = True

# 对于一门标准的坦克炮的实现,参照85mm Zis-53
# 对于一杆标准的轻武器的实现,参照DT车载机枪