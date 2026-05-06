
init python:
    
    class TexturePack:

        # TexturePack is used to get textures for tilemaps

        def __init__(self, path :str) -> None:
            self.path = path
            self.autos = {}

        def add_autotex(self, name, path) -> None:
            self.autos[name] = path

        def find_auto(self, name :str) -> str:
            if name in self.autos:
                
                return self.autos[name]
            return None

        def get_side(key :str) -> str:

            return self.sides[key]

        def get_buffer(self, key :str, split :int=0) -> str:

            return self.path + "buffer_" + key + str(split) + ".png"

        def get_door(self, key) -> str:

            return self.path + "door_" + key + ".png"
        
        def get_floor(self) -> str:

            return self.path + "floor.png"

        