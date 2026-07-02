from sdl2 import SDL_Event
import sdl2

from manager.manager_meta import ManagerMeta
from reinforcement.reinforcement import Reinforcement
from vector2d import Vector2D


class ReinforcementManager(metaclass=ManagerMeta):
    def __init__(self):
        self.rp=1000
        self.reinforcement_list:list[Reinforcement] = []
        self.reinforcement_index:int = 0
        self.type=False

        self.is_pressing_1:bool = False
        self.is_pressing_2:bool = False
        self.is_pressing_3:bool = False
        self.is_pressing_4:bool = False
        self.is_pressing_mid_mouse:bool = False

        self.target:Vector2D = None

    def register_reinforcement(self,reinforcement:Reinforcement):
        self.reinforcement_list.append(reinforcement)

    def on_update(self,delta:float):
        for reinforcement in self.reinforcement_list:
            reinforcement.on_update(delta)

        if(self.is_pressing_1):
            self.reinforcement_index=0 if self.reinforcement_index==1 else 1
            self.is_pressing_1=False
        if(self.is_pressing_2):
            self.reinforcement_index=0 if self.reinforcement_index==2 else 2
            self.is_pressing_2=False
        if(self.is_pressing_3):
            self.reinforcement_index=0 if self.reinforcement_index==3 else 3
            self.is_pressing_3=False
        if(self.is_pressing_4):
            self.reinforcement_index=0 if self.reinforcement_index==4 else 4
            self.is_pressing_4=False

        if(self.is_pressing_mid_mouse):
            if(1<=self.reinforcement_index<=4):
                self.activate_reinforcement(self.reinforcement_index,self.target)
            self.is_pressing_mid_mouse=False

    def on_input(self,event:SDL_Event):
        match event.type:
            case sdl2.SDL_KEYDOWN:
                match event.key.keysym.sym:
                    case sdl2.SDLK_1:
                        self.is_pressing_1 = True
                    case sdl2.SDLK_2:
                        self.is_pressing_2 = True
                    case sdl2.SDLK_3:
                        self.is_pressing_3 = True
                    case sdl2.SDLK_4:
                        self.is_pressing_4 = True
            case sdl2.SDL_KEYUP:
                match event.key.keysym.sym:
                    case sdl2.SDLK_1:
                        self.is_pressing_1 = False
                    case sdl2.SDLK_2:
                        self.is_pressing_2 = False
                    case sdl2.SDLK_3:
                        self.is_pressing_3 = False
                    case sdl2.SDLK_4:
                        self.is_pressing_4 = False
            case sdl2.SDL_MOUSEBUTTONDOWN:
                match event.button.button:
                    case sdl2.SDL_BUTTON_MIDDLE:
                        self.is_pressing_mid_mouse = True
                        self.target=Vector2D(event.motion.x,event.motion.y)
            case sdl2.SDL_MOUSEBUTTONUP:
                match event.button.button:
                    case sdl2.SDL_BUTTON_MIDDLE:
                        self.is_pressing_mid_mouse = False

    def clear(self):
        self.reinforcement_list:list[Reinforcement] = []

    def set_reinforcement_index(self,index:int):
        self.reinforcement_index=index

    def activate_reinforcement(self,index:int,target:Vector2D):
        if(self.reinforcement_list[index-1].ready and self.rp>=self.reinforcement_list[index-1].cost):
            self.reinforcement_list[index-1].fire(target)
            self.rp-=self.reinforcement_list[index-1].cost

    def add_RP(self, val:float):
        self.rp+=val