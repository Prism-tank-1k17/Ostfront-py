import math

class Vector2D:  															# 二维向量类, 表示二维情形下的向量 ( x , y )
    def __init__(self, x, y):
        self.x = x
        self.y = y

    # 四则运算符重载

    def __add__(self, other: Vector2D):
        return Vector2D(x=self.x + other.x, y=self.y + other.y)

    def __sub__(self, other: Vector2D):
        return Vector2D(x=self.x - other.x, y=self.y - other.y)

    def __mul__(self, val: float):
        return Vector2D(x=self.x * val, y=self.y * val)

    def __truediv__(self, val: float):
        return Vector2D(x=self.x / val, y=self.y / val)

    def dot(self, other: Vector2D):  										# 与另一个二维向量作点乘, 返回点乘积
        return self.x * other.x + self.y * other.y

    def __str__(self):
        return "(" + self.x.__str__() + "," + self.y.__str__() + ")"

    # 常用方法

    def unitize(self):  													# 单位化
        len = self.length()
        if (len != 0):
            self.x /= len
            self.y /= len

    def get_unitized(self):  												# 取单位向量, 返回单位向量
        len = self.length()
        if (len == 0): return Vector2D(x=0, y=0)
        return Vector2D(x=self.x / len, y=self.y / len)

    def length(self):  														# 取模, 返回模长
        return math.sqrt(self.x * self.x + self.y * self.y)

    def get_normalized(self, flip: bool = False):  							# 取法向量. 指定参数时可使获取的法向量方向固定
        if (flip):
            return Vector2D(x=self.y, y=-self.x)
        else:
            return Vector2D(x=-self.y, y=self.x)

    def clockwise_rotate(self, angle: float):  								# 顺时针旋转 angle 度 ( 角度制 )
        rad = angle * 3.1415926 / 180.0
        cosA = math.cos(rad)
        sinA = math.sin(rad)
        newX = self.x * cosA + self.y * sinA
        newY = -self.x * sinA + self.y * cosA
        self.x = newX
        self.y = newY

    def get_clockwise_rotated(self, angle: float):  						# 返回顺时针旋转后的向量
        rad = angle * 3.1415926 / 180.0
        cosA = math.cos(rad)
        sinA = math.sin(rad)
        newX = self.x * cosA + self.y * sinA
        newY = -self.x * sinA + self.y * cosA
        return Vector2D(x=newX, y=newY)

    def to_angle(self):  # 转为角度
        return 180.0 + math.atan2(self.y, self.x) * 180.0 / 3.1415926
