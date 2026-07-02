from manager.manager_meta import ManagerMeta


class SundryManager(metaclass=ManagerMeta):
    def __init__(self):
        self.reflction:dict={}

    def register(self,name:str,content):
        self.reflction[name]=content

    def deregister(self,name:str):
        self.reflction.pop(name)

    def read(self,name:str):
        return self.reflction[name]