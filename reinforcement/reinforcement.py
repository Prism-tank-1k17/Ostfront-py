from sdl2 import SDL_Texture

from vector2d import Vector2D
from timer import Timer

class ArtilleryInfo:
    def __init__(self, lag:float, position:Vector2D, destination:Vector2D):
        self.lag = lag
        self.position = position
        self.destination = destination

class Reinforcement:
    def __init__(self):
        super().__init__()

        self.name:str=None

        self.cost:float=0

        self.on_going:bool=False
        self.ready:bool=True

        self.wave_num:int=0
        self.artillery_num:int=0

        self.current_index:int=0

        self.current_position:Vector2D=None
        self.current_destination:Vector2D=None

        self.reload_timer:Timer=Timer()
        self.internal_timer:Timer=Timer()

        self.reload_timer.set_one_shot(False)
        self.reload_timer.set_callback(self._reload_callback)
        self.internal_timer.set_one_shot(False)
        self.internal_timer.set_callback(self._internal_callback)

        self.info_list:list[ArtilleryInfo]=[]

        self.avatar:SDL_Texture=None

    def _reload_callback(self):
        self.ready = True

    def _internal_callback(self):
        self.spawn_artillery()
        self.update_state()

    def on_update(self, delta:float):
        if(self.ready):
            return

        if(not self.on_going):
            self.reload_timer.on_update(delta)
            return

        self.internal_timer.on_update(delta)

    def spawn_artillery(self):
        print(f"ERROR::Unexpected call of function spawn_artillery() in {self.name}, derived class did not override the function.")

    def fire(self, target:Vector2D):
        print(f"ERROR::Unexpected call of function fire() in {self.name}, derived class did not override the function.")

    def update_state(self):
        self.current_index+=1
        if(self.current_index==self.wave_num*self.artillery_num):
            self.on_going=False
            self.reset()
            return

        self.internal_timer.set_wait_time(self.info_list[self.current_index].lag)
        self.internal_timer.restart()
        self.current_position=self.info_list[self.current_index].position
        self.current_destination=self.info_list[self.current_index].destination

    def reset(self):
        self.current_index=0
        self.info_list.clear()

    def get_reload_progress(self):
        return self.reload_timer.get_pass_time() / self.reload_timer.get_wait_time()