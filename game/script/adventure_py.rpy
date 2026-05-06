init python:

    class RPGDB:

        # This contains managers for Patterns and Ambients
        # It can create adventure 

        def __init__(self) -> None:

            self.pattern_mngr = None # RPGPatternManager()
            self.ambient_mngr = None # RPGAmbientManager()

            
        def add_ambient(self, key :str, name :str, pattkeys :list[str]) -> 'Ambient':

            # Calls AmbientManager's add_ambient with patternpack created from pattkeys
            # Returns created Ambient

            pattpck = self.pattern_mngr.make_pack(patterns)

            return self.ambient_mngr.add_ambient(key, name, pattpck)


        def create_adventure(self, amb_key :str) -> 'RPGAdventure':

            # Creates Roommap and Movearea for RPGAdventure
            # Creates adventure
            # Returns that adventure

            ambient = self.ambient_mngr.get(amb_key)
            rpgtm = ambient.create_roommap()
            rpgma = RPGMoveArea(rpgtm)

            return RPGAdventure(ambient, rpgtm, rpgma)

        def create_demo_adventure(self, amb_key) -> 'RPGDemoAdventure':

            return RPGDemoAdventure(self.ambient_mngr.get(amb_key))
 
    
    class RPGAdventure:

        # This is the core class for adventure game mode
        # It contains 
        # Ambient -> skin
        # RoomMap -> map
        # MoveArea -> renpy.Displayable for movement and interraction

        def __init__(self, ambient :'Ambient', rpgrm :'RPGRoomMap', rpgma :'RPGMoveArea') -> None:

            self.ambient = ambient

            self.rpgrm = rpgrm 

            self.rpgma = RPGMoveArea(self.rpgrm) 

            #self.char = character

            self.end_label = "adventure_" + ambient.key + "_end_label"
            

    class RPGDemoAdventure:

        def __init__(self, ambient :'Ambient'):
            self.ambient = ambient

            self.maps = []

            revs = self.ambient.reventpack.get_all()

            for rev in revs:
                nroom = RPGRoom((0,0))
                nroom.event = rev
                nroom.fill(self.ambient)
                self.maps.append(RPGRoomMap(self.ambient,nroom))
                self.maps[-1].current = self.maps[-1].start

            self.rpgma = None

        def set_rpgma(self, m):
            if not m:
                self.rpgma = None
                return
            self.rpgma = RPGMoveArea(m)
                
