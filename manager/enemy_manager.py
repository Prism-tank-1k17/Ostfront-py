import random

from enemy.enemy_infantry import EnemyInfantry
from enemy.panzer_iv_f2 import PanzerIVF2
from enemy.panzer_vi_e import PanzerVIE
from enemy.sdkfz_251 import Sdkfz251
from manager.manager_meta import ManagerMeta
from enemy.enemy import Enemy
from timer import Timer
from camera import Camera
from vector2d import Vector2D


class EnemyManager(metaclass=ManagerMeta):
    def __init__(self):
        self.enemy_list:list[Enemy]=[]
        self.wave_ready:bool=True

        self.spawn_timer: Timer = Timer()
        self.spawn_timer.set_one_shot(False)
        self.spawn_timer.set_wait_time(15.0)
        self.spawn_timer.set_callback(self._spawn_timer_callback)

    def _spawn_timer_callback(self):
        self.wave_ready=True

    def register_enemy(self,ememy:Enemy):
        self.enemy_list.append(ememy)

    def on_update(self,delta:float):
        self.spawn_timer.on_update(delta)

        if(self.wave_ready):
            self.spawn()
            self.wave_ready = False

        for enemy in self.enemy_list:
            enemy.on_update(delta)

        dead = [enemy for enemy in self.enemy_list if not enemy.alive()]
        self.enemy_list[:] = (p for p in self.enemy_list if p.alive())

        for enemy in dead:
            enemy.on_disable()
            print(f"Log::Enemy {enemy.name} deleted. {len(self.enemy_list)} left.")

    def on_render(self,camera:Camera):
        for enemy in self.enemy_list:
            enemy.on_render(camera)

    def clear(self):
        self.enemy_list.clear()

    def spawn(self):
        type_val: int = random.randint(0, 99)

        if type_val < 35:  # 35%概率生成3个步兵班
            y: int = random.randint(0, 599)
            for i in range(3):
                self.spawn_infantry_group_random(Vector2D(x=1800, y=150 + y))
                y += 200
                y %= 600
        elif type_val < 65:  # 30%概率生成两辆轻型装甲和两个步兵班
            y: int = random.randint(0, 599)
            for i in range(2):
                self.spawn_mechanized_infantry(Vector2D(x=1800, y=150 + y))
                y += 200
                y %= 600
        elif type_val < 90:  # 25%概率生成一辆中型坦克和两个步兵班
            y: int = random.randint(0, 599)
            self.spawn_medium_tank(Vector2D(x=1800, y=150 + y))
            for i in range(2):
                y += 200
                y %= 600
                self.spawn_infantry_group_random(Vector2D(x=1800, y=150 + y))
        else:  # 10%概率生成一辆重型坦克
            y: int = random.randint(0, 599)
            self.spawn_heavy_tank(Vector2D(x=1800, y=150 + y))

    def spawn_infantry_group_random(self,position:Vector2D):
        num: int = 9 + random.randint(0, 2)  # 班组人数9~12
        for i in range(num):
            enemy: Enemy = EnemyInfantry(position +
                                         Vector2D(x=36 - random.randint(0, 71), y=36 - random.randint(0, 71)))
            self.register_enemy(enemy)

    def spawn_infantry_group(self,position:Vector2D,num:int):
        for i in range(num):
            enemy: Enemy = EnemyInfantry(position +
                                         Vector2D(x=36 - random.randint(0, 71), y=36 - random.randint(0, 71)))
            self.register_enemy(enemy)

    def spawn_mechanized_infantry(self,position:Vector2D):
        enemy: Enemy = Sdkfz251(position)
        self.register_enemy(enemy)
        self.spawn_infantry_group(position, 10)

    def spawn_medium_tank(self,position:Vector2D):
        enemy: Enemy = PanzerIVF2(position)
        enemy.set_position(position)
        self.register_enemy(enemy)

    def spawn_heavy_tank(self,position:Vector2D):
        enemy: Enemy = PanzerVIE(position)
        enemy.set_position(position)
        self.register_enemy(enemy)

"""
void EnemyManager::spawn(float delta) {													//生成敌军
	int type = rand() % 100;

	if (type < 33) {															//35%概率生成3个步兵班
		int y = rand() % 600;
		for (int i = 0; i < 3; i++) {
			spawnInfantryGroup({ 1800,150 + y });
			y += 200;
			y %= 600;
		}
	}
	else if (type < 65) {														//30%概率生成两辆轻型装甲和两个步兵班
		int y = rand() % 600;
		for (int i = 0; i < 2; i++) {
			spawnMechanizedInfantry({ 1800,150 + y });
			y += 200;
			y %= 600;
		}
	}
	else if (type < 90) {														//25%概率生成一辆中型坦克和两个步兵班
		int y = rand() % 600;
		spawnMediunTank({ 1800,150 + y });
		for (int i = 0; i < 2; i++) {
			y += 200;
			y %= 600;
			spawnInfantryGroup({ 1800,150 + y });
		}
	}
	else {																		//10%概率生成一辆重型坦克
		int y = rand() % 600;
		spawnHeavyTank({ 1800,150 + y });
	}
}

void EnemyManager::spawnInfantryGroup(const Vector2D& position) {						//在指定坐标生成一个步兵班
	int num = 9 + rand() % 3;													//班组人数9~12;
	for (int i = 0; i < num; i++) {
		EnemyTroop* enemy = new EnemyInfantry();
		enemy->setPosition(position + Vector2D(36 - rand() % 72, 36 - rand() % 72));
		registerEnemy(enemy);
	}
}
void EnemyManager::spawnInfantryGroup(const Vector2D& position, int num) {				//在指定坐标生成一群指定人数的步兵
	for (int i = 0; i < num; i++) {
		EnemyTroop* enemy = new EnemyInfantry();
		enemy->setPosition(position + Vector2D(36 - rand() % 72, 36 - rand() % 72));
		registerEnemy(enemy);
	}
}

void EnemyManager::spawnMechanizedInfantry(const Vector2D& position) {					//在指定位置生成一个机械化步兵班
	EnemyTroop* enemy = new Sdkfz251();
	enemy->setPosition(position);
	registerEnemy(enemy);
	spawnInfantryGroup(position, 10);
}

void EnemyManager::spawnMediunTank(const Vector2D& position) {
	EnemyTroop* enemy = new PanzerIVF2();
	enemy->setPosition(position);
	registerEnemy(enemy);
}

void EnemyManager::spawnHeavyTank(const Vector2D& position) {
	EnemyTroop* enemy = new PanzerVIE();
	enemy->setPosition(position);
	registerEnemy(enemy);
}

EnemyManager::EnemyManager() {

	wave_ready = 1;

	spawn_timer.set_callback([&]() {
		wave_ready = 1;
		});
	spawn_timer.set_one_shot(0);
	spawn_timer.set_wait_time(15.0f);
}

EnemyManager::~EnemyManager() {
	clear();
}
"""