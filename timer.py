class Timer:  # 计时器类, 当时间到达预定值时, 触发一个回调函数

    def __init__(self):
        self.pass_time: float = 0  # 已等待时间
        self.wait_time: float = 0  # 预定等待时间
        self.paused: bool = False  # 是否暂停
        self.shotted: bool = False  # 是否已被触发
        self.one_shot: bool = False  # 是否单次触发
        self.callback = None  # 计时器触发后的回调函数

    def restart(self):  # 重置触发状态与已等待时间
        self.pass_time = 0
        self.shotted = False

    def set_wait_time(self, val: float):  # 设置等待时间
        self.wait_time = val

    def set_one_shot(self, flag: bool):  # 设置是否单次触发
        self.one_shot = flag

    def set_callback(self, func):  # 设置计时结束后的触发事件
        self.callback = func

    def pause(self):  # 暂停已等待时间累加
        self.paused = True

    def resume(self):  # 启用已等待时间累加
        self.paused = False

    def on_update(self, delta: float):  # 将已过时间累加至已等待时间
        if (self.paused):
            return

        self.pass_time += delta
        if (self.pass_time >= self.wait_time):
            if ((not self.one_shot or (self.one_shot and not self.shotted))
                    and (self.callback is not None)):  # 若[ ( 事件不是单次触发 ) 或 ( 事件是单次触发但还没被触发 ) ] 且 ( 有非空的触发事件 )
                self.callback()  # 那么触发事件

            self.shotted = True
            self.pass_time -= self.wait_time

    def get_wait_time(self):
        return self.wait_time


    def get_pass_time(self):
        return self.pass_time