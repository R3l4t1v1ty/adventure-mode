init python:

    class RoomEvent:

        # This class contains objects for a room
        # It also holds information to which layout of room this can fit onto
        # room layouts are split in numbers of connections on horizontal and on vertical
        # [1,0],[0,1],[1,1],[2,0],[0,2],[2,1],[1,2],[2,2] - there is 8 of them
        # default first door is left and up, other options are made by flipping over 
        # horizotal middle line or vertical middle line. 

        floor_templates = {
            (0,0) : {},
            (1,0) : {},
            (0,1) : {},
            (2,0) : {},
            (1,1) : {},
            (0,2) : {},
            (2,1) : {},
            (1,2) : {},
            (2,2) : {}
        }

        bpath = "images/minimap/btile_"
        
        def __init__(self, tkey :str, key :str, name :str, c :tuple[int,int], tmap :list[list[bool]], omap :list[list[str]]) -> None:
            
            self.tkey = tkey
            self.key = key
            self.c = c
            
            self.name = name
            if self.name == "":
                self.name = self.key

            self.tmap = tmap
            self.objects = []
            for i in range(len(omap)):
                for j in range(len(omap[0])):
                    if omap[i][j] == "":
                        continue
                    self.objects.append([omap[i][j],(i,j)])


        def get_icon(self) -> str:

            return self.bpath + self.tkey + ".png"

        @staticmethod
        def get_floor_template(c :tuple[int,int], key :str):
            
            return RoomEvent.floor_templates[c][key]



    class REventPack:

        # This class contains events for certain ambient
        # They are split into groups per their type

        def __init__(self) -> None:

            self.events = {
            "boss" : BossReventGroup(), # done
            "lewd" : LEWDReventGroup(), # done
            "unq" : UnqReventGroup(), # done
            "trap" : TrapReventGroup(), # done
            "combat" : CombatReventGroup(), # done
            "gath" : GathReventGroup(), # done
            "rep" : RepReventGroup(),
            "no" : NoReventGroup() # done
            }

        def get_all(self) -> List['RoomEvent']:
            arr = []
            for revg in self.events.values():
                for rev in revg.revents.values():
                    arr += rev

            return arr


        def add_revent(self, tkey :str, key :str, name :str, c :tuple[int,int], ftkey :str, omap :list[list[str]]) -> 'RoomEvent':

            # Creates and Adds new RoomEvent into the appropriate list
            # Returns new RoomEvent

            ptr = RoomEvent(tkey,key,name,c,RoomEvent.get_floor_template(c,ftkey),omap)

            self.events[tkey].add_rev(ptr,c)

            return ptr


        def get_r(self, key :str, c :tuple[int,int]) -> RoomEvent:

            # Calls and Returns get_random from key events

            return self.events[key].get_random(c)


        def fill_rest(self, rtypes :dict[tuple[int,int]:list['RPGRoom']]) -> None:

            # Called by ambient to fill non specific rooms with events
            # it does that by randomizing 2 arrays and taking paris

            for c, rooms in rtypes.items():
                
                arr = self.get_all_for_type(c)
                if c not in [(0,1),(1,0)]:
                    arr += self.get_empty_rooms(c,(len(arr)*2)//3)
                random.shuffle(arr)
                random.shuffle(rooms)
                arr += arr

                for x,y in zip(rooms,arr):
                    x.event = y


        def get_all_for_type(self, c :tuple[int,int]) -> list['RoomEvent']:

            # Finds all events with layout c from trap, combat, gath and rep types
            # Then returns them in an array

            arr = []

            arr += self.events["trap"].get_for(c)
            
            arr += self.events["combat"].get_for(c)

            arr += self.events["gath"].get_for(c)

            arr += self.events["rep"].get_for(c)

            return arr

        def get_empty_rooms(self, c :tuple[int,int], n :int) -> list['RoomEvent']:

            arr = []
            
            for _ in range(n):
                arr.append(self.events["no"].get_random(c))

            return arr


    class RoomEventGroup:

        # Base class for specific event groups
        # Contains events and type key

        def __init__(self, tkey :str) -> None:

            self.tkey = tkey

            self.revents = {}


        def add_rev(self, rev, c) -> None:

            # Simple addition of an event to the dict
            if c in self.revents:
                self.revents[c].append(rev)
            else:
                self.revents[c] = [rev]


        def get_for(self, c :tuple[int,int]) -> list['RoomEvent']:

            # Finds all events with the layout c
            # Then returns them in an array

            arr = []
            if c not in self.revents:
                return arr
            arr = [x for x in self.revents[c]]

            return arr


        def get_random(self, c) -> 'RoomEvent':

            # Returns random event with the layout c
            if c not in self.revents:
                return None
            arr = [x for x in self.revents[c]]

            if not len(arr):
                return None

            return random.choice(arr)



    class CombatReventGroup(RoomEventGroup):

        # Specific revent group for combat events

        def __init__(self) -> None:

            super().__init__(tkey="combat")




    class LEWDReventGroup(RoomEventGroup):

        # Specific revent group for lewd events

        def __init__(self) -> None:

            super().__init__(tkey="lewd")


        def fill(self, rtypes :dict[tuple[int,int]:list['RPGRoom']]) -> 'RPGRoom':

            # Fills one of the given RPGRooms with one of the lewd events

            xprod = []

            for evl in self.revents.values():
                for ev in evl:
                    if ev.c not in rtypes:
                        continue
                    for x in rtypes[ev.c]:
                        xprod.append((x,ev,ev.c))

            if not len(xprod):
                return None
            x,ev,c = random.choice(xprod)

            x.event = ev

            rtypes[c].remove(x)

            return x


    class UnqReventGroup(RoomEventGroup):

        # Specific revent group for unique lore events

        def __init__(self) -> None:

            super().__init__(tkey="unq")


        def fill(self, rtypes :dict[tuple[int,int]:list['RPGRoom']]) -> 'RPGRoom':

            # Fills one of the given RPGRooms with one of the unique events

            xprod = []

            for evl in self.revents.values():
                for ev in evl:
                    if ev.c not in rtypes:
                        continue
                    for x in rtypes[ev.c]:
                        xprod.append((x,ev,ev.c))

            if not len(xprod):
                return None

            x,ev,c = random.choice(xprod)

            x.event = ev

            rtypes[c].remove(x)

            return x



    class BossReventGroup(RoomEventGroup):

        # Specific revent group for boss events

        def __init__(self) -> None:

            super().__init__(tkey="boss")



    class GathReventGroup(RoomEventGroup):

        # Specific revent group for gathering events

        def __init__(self) -> None:

            super().__init__(tkey="gath")



    class TrapReventGroup(RoomEventGroup):

        # Specific revent group for trap events

        def __init__(self) -> None:

            super().__init__(tkey="trap")



    class RepReventGroup(RoomEventGroup):

        # Specific revent group for repeatable lore events

        def __init__(self) -> None:

            super().__init__(tkey="rep")



    class NoReventGroup(RoomEventGroup):

        # Specific revent group for repeatable lore events

        def __init__(self) -> None:

            super().__init__(tkey="no")
