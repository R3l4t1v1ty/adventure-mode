init python:

    class Ambient:

        # Ambient is a "skin" that is put onto a roommap
        # It contains Textures, Levels and Roommap Patterns
        # It can create new Roommap

        base_path = "images/ambients/"
        def __init__(self, key :str, name :str, patternpack :'PatternPack') -> None:
            
            self.key = key
            
            self.name = name
            if not self.name:
                self.name = key
            
            self.path = self.base_path + self.key + "/"

            self.texpack = TexturePack(self.path)
            
            self.reventpack = None #REventPack()

            self.patternpack = patternpack

            self.objectpack = None #ObjectPack()

            self.loottable = None # **TO BE DONE**


        def add_object(self):
            pass


        def add_revent(self, tkey :str, key :str, name :str, c:list[tuple[int,int]]) -> 'RoomEvent':

            return self.reventpack.add_revent(tkey,key,name,c)


        def create_roommap(self) -> 'RPGRoomMap':
            
            # Creates new RPGRoomMap with this ambient

            return RPGRoomMap(self)


        def random_pattern(self) -> 'Pattern':

            # Calls random_pattern function from PatternPack class

            return self.patternpack.random_pattern()


        def fill_events(self, rooms :list['RPGRoom']) -> None:
            
            # Fills rooms with content, calls functions from ReventPack and it's objects

            rep = self.reventpack

            rtypes = {
            (0,0) : [],
            (1,0) : [],
            (0,1) : [],
            (1,1) : [],
            (2,0) : [],
            (0,2) : [],
            (2,1) : [],
            (1,2) : [],
            (2,2) : []
            }

            for room in rooms:
                rtypes[room.c].append(room)

            rep.events["lewd"].fill(rtypes)

            rep.events["unq"].fill(rtypes)

            rep.fill_rest(rtypes)



    class AmbientManager:
        
        # Manages Ambients that are in game
        # Keeps Ambients in the dictionary
        # Has CRUD functions for that dicrionary

        def __init__(self) -> None:
            self.ambient = {}

        def add_ambient(self, key :str, name :str, patternpack : 'PatternPack') -> 'Ambient':
            
            # Creates new Ambient and adds it to the dictionary
            # Then returns that Ambient

            self.ambient[key] = Ambient(key,name,patternpack)

            return self.ambient[key]

        def get(self, key :str) -> 'Ambient': 

            # Returns Ambient for given ambient key

            return self.ambient[key]