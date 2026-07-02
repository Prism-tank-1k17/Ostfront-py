from enemy.enemy import Enemy
from shell.shell import Shell

class AP(Shell):
    def __init__(self,position,direction):
        super().__init__(position,direction)

    def hit_target(self,enemy:Enemy):
        if enemy.unique_id in self.over_penetrate_set:
            return

        armor=enemy.armor
        damage=0.0

        if armor <= self.penetration <= armor * 3:  # 若击穿
            damage = (
                    self.base_damage * (1 + (self.penetration - armor) * 0.01)
                    + (1000 * (self.explosive_charge ** 0.5))
            )  # 基础毁伤 + 剩余动能毁伤 + 战斗部装药毁伤
            self.removable = True  # 销毁射弹
            print(f"Log::Collide accomplished, {self.name} PENETRATE {enemy.name}, damage = {damage}")

        elif self.penetration < armor:  # 若未击穿
            damage = self.base_damage * 0.1 * (1 + self.penetration * 0.01)  # 极大地减小基础毁伤, 更改剩余动能毁伤, 禁用战斗部装药毁伤
            self.removable = True  # 销毁射弹
            print(f"Log::Collide accomplished, {self.name} HIT {enemy.name}, damage = {damage}")

        else:  # 若过穿
            self.over_penetrate_set.add(enemy.unique_id)

            damage = self.base_damage * 0.75 * (
                        2 + (self.penetration - 2 * armor) * 0.01)  # 减少基础毁伤, 提高剩余动能毁伤, 禁用战斗部装药毁伤
            self.penetration -= 2 * armor  # 减小弹头动能
            print(f"Log::Collide accomplished, {self.name} OVERPENETRATE {enemy.name}, damage = {damage}")

        enemy.deal_damage(damage)