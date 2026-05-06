init 2 python:

    class MoveAreaObject(PhAABB):

        def __init__(self, path :str, x :int, y :int, a :int, b :int, xoffset :int=0, yoffset :int=0, priority :int=-1, visible :bool=True) -> None:

            super().__init__(x,y,a,b,xoffset,yoffset)
            self.path = path
            self.visible = visible
            self.name = ""
            for ch in path[::-1]:
                if ch == '/':
                    break
                self.name += ch
            self.name = self.name[4:]
            self.name = self.name[::-1]
            self.priority = priority
            if path == "":
                self.disp = Image("images/tmp.png")
            else:
                self.disp = Image(path)


        def render(self,width, height, st, at, r) -> None:

            r.blit(renpy.render(self.disp, width, height, st, at), self.get_intpos())
        
            
    class MoveAreaDoor(MoveAreaObject):
        std_offset = 80
        dpos = {
            "n" : [900,-100],
            "s" : [900,1060],
            "w" : [-100,480],
            "e" : [1900,480]
        }
        entrypos = {
            "n" : [910,960],
            "s" : [910,20],
            "w" : [1800,490],
            "e" : [20,490]
        }
        def __init__(self, path :str, side :str, room :RPGRoom):

            super().__init__(path,self.dpos[side][0],self.dpos[side][1],RPGRoom.length,RPGRoom.length,1)
            
            self.side = side

            self.room = room


        def interract(self, marea :RPGMoveArea) -> None:

            marea.change_room(self.side)

            marea.player.setxy(self.entrypos[self.side][0],self.entrypos[self.side][1])

    class MoveAreaPlayer(MoveAreaObject):
        
        walk_pics = 4
        idle_pics = 2
        change_freq = 5
        change_freq_idle = 1.5
        def __init__(self, path :str, x :int, y :int, a :int, b :int, xoffset :int=0, yoffset :int=0) -> None:
            super().__init__("", x, y, a, b, xoffset, yoffset)

            self.move_start = None
            self.idle_start = None
            self.disp = {
                'idle' : [Image(path+"idle_0.png"), Image(path+"idle_1.png")],
                'walk' : {
                    'n' : [],
                    'w' : [], 
                    's' : [], 
                    'e' : [], 
                    'ne' : [],
                    'nw' : [],
                    'se' : [],
                    'sw' : []
                }
            }
            for key in self.disp['walk']:
                for i in range(self.walk_pics):
                    self.disp['walk'][key].append(Image(path+'walk_'+key+str(i)+".png"))
                

            

        def render(self,width, height, st, at, r) -> None:
            direction = self.moving()
            if not direction:
                self.move_start = None
                if self.idle_start is None:
                    self.idle_start = st
                r.blit(renpy.render(self.disp['idle'][int(((st-self.idle_start)*self.change_freq_idle)%self.idle_pics)], width, height, st, at), self.get_intpos())
                return
            self.idle_start = None
            if self.move_start is None:
                self.move_start = st

            r.blit(renpy.render(self.disp['walk'][direction][int(((st-self.move_start)*self.change_freq)%self.walk_pics)],width,height,st,at),self.get_intpos())
        

    class MoveAreaNPC(MoveAreaObject):
        def __init__(self, path :str, x :int, y :int, a :int, b :int, priority :int, name :str, label) -> None:
            super().__init__(path,x,y,a,b,priority)

            self.name = name
            self.label = label

    class MoveAreaEnemy(MoveAreaObject):
        def __init__(self, path :str, x :int, y :int, a :int, b :int, priority :int, name :str, enemies :list[str]) -> None:
            super().__init__(path,x,y,a,b,priority)

            self.name = name
            self.enemies = enemies

    class MoveAreaSummoner(MoveAreaObject):

        # This is a summoner object, that works while in adventure mode
        # It will periodically spawn certain objects given interval and max existing objects

        def __init__(self, path :str, x :int, y :int, a :int, b :int, priority :int, name :str, spawn :str, interval :int, maxe :int) -> None:
            super().__init__(path,x,y,a,b,priority)

            self.name = name
            self.spawn = spawn
            self.interval = interval
            self.maxe = maxe

    class MoveAreaPickup(MoveAreaObject):
        def __init__(self, path :str, x :int, y :int, a :int, b :int, priority :int, name :str, item_key :str, amount :list[int]) -> None:
            super().__init__(path,x,y,a,b,priority)

            self.name = name
            self.item_key = item_key
            self.amount = amount

    class MoveAreaProjectile(MoveAreaObject):
        def __init__(self, path :str, x :int, y :int, a :int, b :int, priority :int, name :str, dmg :int, effect :list[str]) -> None:
            super().__init__(path,x,y,a,b,priority)
            self.name = name
            self.dmg = dmg
            self.effects = effects

        def on_hit(self, player):
            
            player.apply_damage(self.dmg)
            player.apply_effect(self.effect)
        

    class MoveAreaSpikes(MoveAreaObject):
        def __init__(self, path :str, x :int, y :int, a :int, b :int, priority :int, name :str, dmg :int, interval :list[float], effect :list[str]) -> None:
            super().__init__(path,x,y,a,b,priority)

            self.name = name
            self.dmg = dmg
            self.interval = interval
            self.effect = effect
        
        def on_hit(self, player):

            player.apply_damage(self.dmg)
            player.apply_effect(self.effect)

    class MoveAreaErraticBubble(MoveAreaObject):
        def __init__(self, path :str, x :int, y :int, a :int, b :int, priority :int, name :str, vel :int, effect :list[str]) -> None:
            super().__init__(path,x,y,a,b,priority)

            self.name = name
            self.v = vel
            self.effect = effect

        def on_hit(self, player) -> None:

            player.apply_effect(self.effect)

        def render(self,width, height, st, at, r) -> None:

            self.randomize_speed()

            r.blit(renpy.render(self.disp, width, height, st, at), self.get_intpos())

        def randomize_speed(self) -> None:

            self.vel.v = [random.randint(-self.v,self.v),random.randint(-self.v,self.v)]




        

            


            

