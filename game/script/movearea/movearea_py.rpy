
init python:

    class RPGAutomover:
        def __init__(self, player):
            self.path = None
            self.tset = None
            self.player = player

            self.alt2 = None
        def path_text(self):
            s = ""
            for a,b in self.path:
                s += f"({a},{b})"
            return s

        def set_map(self, tset):
            self.tset = tset
            self.path = []

        def add_new_path(self, path):
            self.path = []
            if len(path) < 1:
                return
            self.path.append([path[0][0]-self.player.a//2,path[0][1]-self.player.b//2])
            self.path.append([path[0][0]-self.player.a//2,0])
            for i in range(1,len(path)):
                self.path.append(self.tset.exact_pos(path[i]))
                self.path[-1] = [self.path[-1][0]-self.player.a//2,self.path[-1][1]-self.player.b//2]
            self.path[1][1] = self.path[2][1]
            self.alt2 = [self.path[2][0],path[0][1]-self.player.b//2]
            self.path.append([self.path[-1][0],self.player.y])
            self.player.vel.clear_speed()
            p = self.player.xy()
            p2 = self.path[-1]
            dx = p[0]-p2[0]
            dy = p[1]-p2[1]
            if dx != 0:
                dx = -1 if dx>0 else 1
            if dy != 0:
                dy = -1 if dy>0 else 1
            d = (dx,dy)
            dd = self.player.vel.dir_key[d]
            for d in dd:
                self.player.vel.update_speed(d,True)


        def next_dir(self):
            self.player.vel.clear_speed()
            p = self.path.pop()
            if len(self.path) == 0:
                return
            p2 = self.path[-1]
            dx = p[0]-p2[0]
            dy = p[1]-p2[1]
            if dx != 0:
                dx = -1 if dx>0 else 1
            if dy != 0:
                dy = -1 if dy>0 else 1
            d = (dx,dy)
            dd = self.player.vel.dir_key[d]
            for d in dd:
                self.player.vel.update_speed(d,True)

            

    class RPGMoveArea(renpy.Displayable):
        mul = 60
        dark = Image("images/dark.png")
        def __init__(self, rpgrm :'RPGRoomMap') -> None:
            super().__init__()

            
            self.player = MoveAreaPlayer("images/player/ayumu/ayumu_",900,400,50,50,28,150)

            self.joystick = MobileJoystick(self.player)

            self.cmap = rpgrm

            self.oldst = None

            self.xobstacles = []
            self.yobstacles = []
            self.objects = []
            self.collisions = []

            self.collision_history = []

            self.automover = RPGAutomover(self.player)

            #self.set_map()
            self.init_area()

        def automove(self,loc):
            ast = AStar(self.player,self.cmap.current,loc)
            self.automover.add_new_path(ast.search())

        def change_room(self, side:str) -> None:
            
            self.cmap.move(side)
            self.init_area()

        def init_area(self) -> None:
            
            croom = self.cmap.current
            self.automover.set_map(self.cmap.current)

            self.xobstacles = []
            self.yobstacles = []
            self.objects = []
            self.collisions = []

            for buffer in croom.buffers:
                self.add_obs(buffer)
            
            for door in croom.doors:
                self.objects.append(door)

            for tileline in croom.tiles:
                for tile in tileline:
                    if not tile:
                        continue
                    if tile.priority == -1:
                        self.add_obs(tile)
                    else:
                        self.objects.append(tile)
            

        def add_obs(self, obs):

            i = 0

            while i < len(self.xobstacles) and obs.x > self.xobstacles[i].x:
                i+=1

            self.xobstacles.insert(i,obs)

            i = 0

            while i < len(self.yobstacles) and obs.y > self.yobstacles[i].y:
                i+=1

            self.yobstacles.insert(i,obs)
                
            

        def resolve_obstacle_collision(self, vmul :float, am) -> None:
            lim = None
            if len(am.path):
                lim = am.path[-1]

            ox = self.player.x

            obstacles = []

            obstacles = []
            if self.player.vel.vx() < 0:
                obstacles = self.xobstacles[::-1]
                mov = -5000
            elif self.player.vel.vx() > 0:
                obstacles = self.xobstacles
                mov = 5000

            flg = False
            flag = False
            
            for obs in obstacles:
                col = self.player.xcollides(obs, vmul) 
                #self.collision_history.append(str(pom))
                if col is not False:
                    flag = True
                    if self.player.vel.vx() < 0:
                        mov = max(mov,col)
                    else:
                        mov = min(mov,col)
                elif flag:
                    break
            
            if not flag:
                self.player.movex(vmul)
            else:
                self.player.setx(mov)

            oy = self.player.y
            obstacles = []
            if self.player.vel.vy() < 0:
                obstacles = self.yobstacles[::-1]
                mov = -5000
            elif self.player.vel.vy() > 0:
                obstacles = self.yobstacles
                mov = 5000
            flg = flag
            flag = False
            for obs in obstacles:
                col = self.player.ycollides(obs, vmul)
                if col is not False:
                    #self.collision_history.append(obs.xyab())
                    flag = True
                    if self.player.vel.vy() < 0:
                        mov = max(mov,col)
                    else:
                        mov = min(mov,col)
                elif flag:
                    break

            if not flag:
                self.player.movey(vmul)
            else:
                self.player.sety(mov)
        
            if lim is not None and (self.player.x <= lim[0] < ox or self.player.x >= lim[0] > ox):
                self.player.setx(lim[0])
                am.next_dir()
            if lim is not None and (self.player.y <= lim[1] < oy or self.player.y >= lim[1] > oy):
                self.player.sety(lim[1])
                am.next_dir()
            if lim is not None and (lim[0] == ox and lim[1] == oy):
                am.next_dir()
            if lim is not None and (self.player.x == ox and self.player.y == oy) and (flag or flg):
                am.next_dir()



        def object_collisions(self) -> None:
            
            def sortkey(e):
                return e.priority
            
            self.collisions = []

            for obj in self.objects:
                if self.player.collides(obj):
                    self.collisions.append(obj)

            self.collisions.sort(key=sortkey,reverse=True)

        def resolve_collisions(self) -> None:

            for col in self.collisions:
                col.interract(self)

        def render(self, width, height, st, at):

            r = renpy.Render(width, height)

            if self.oldst is None:
                self.oldst = st

            dtime = st - self.oldst
    
            if dtime > 1/60:
                self.oldst = st
                #if renpy.variant("mobile"):
                self.joystick.set_speed()
                self.resolve_obstacle_collision(dtime*self.mul,self.automover)

                self.object_collisions()
                self.resolve_collisions()

            if self.cmap.current.floor:
                r.blit(renpy.render(self.cmap.current.floor, width, height, st, at),(-60,0))

            for obst in self.xobstacles:
                
                if obst.visible:
                    obst.render(width, height, st, at, r)

            for obj in self.objects:
                if obj.visible:
                    obj.render(width, height, st, at, r)

            self.player.render(width, height, st, at, r)

            self.cmap.render(width, height, st, at, r)

            for i,ch in enumerate(self.collision_history[:-10:-1]):
                r.blit(renpy.render(Text(ch), width, height, st, at),(1700,10+100*i))

            self.render_dark(width, height, st, at, r)

            r.blit(renpy.render(Text(self.player.get_strpos()), width, height, st, at),(10,10))
            r.blit(renpy.render(Text("Vx: " + str(self.player.vel.vx())+"\nVy: "+str(self.player.vel.vy())), width, height, st, at),(10,60))
            r.blit(renpy.render(Text("Joystick: " + str(self.joystick.showing)+","+str(self.joystick.active)), width, height, st, at),(10,150))
            r.blit(renpy.render(Text("Automover: " + self.automover.path_text()), width, height, st, at),(10,220))

            if self.joystick.showing:
                self.joystick.render(width, height, st, at, r)

            renpy.redraw(self, 0)

            return r
        
        def render_dark(self,width, height, st, at, r):
            a = 0
            if self.player.x < 180:
                a = 1-self.player.x/180
            elif self.player.x > 1640:
                a = (self.player.x-1640)/180.
            elif self.player.y < 120:
                a = 1-self.player.y/120
            elif self.player.y > 860:
                a = (self.player.y-860)/100.
            if a:
                r.blit(renpy.render(Transform(self.dark,alpha=a), width, height, st, at),(0,0))

        def event(self,ev,x,y,st):
            import pygame

            if ev.type == pygame.KEYDOWN:
                k = None
                if ev.key == pygame.K_UP or ev.key == pygame.K_w:
                    k = "up"
                    self.automove_path = None
                elif ev.key == pygame.K_DOWN or ev.key == pygame.K_s:
                    k = "down"
                    self.automove_path = None
                elif ev.key == pygame.K_LEFT or ev.key == pygame.K_a:
                    k = "left"
                    self.automove_path = None
                elif ev.key == pygame.K_RIGHT or ev.key == pygame.K_d:
                    k = "right"
                    self.automove_path = None
                if k:
                    self.player.vel.update_speed(k,True)

                if ev.key == pygame.K_TAB:
                    self.cmap.bounded ^= True

            elif ev.type == pygame.KEYUP:
                k = None
                if ev.key == pygame.K_UP or ev.key == pygame.K_w:
                    k = "up"
                elif ev.key == pygame.K_DOWN or ev.key == pygame.K_s:
                    k = "down"
                elif ev.key == pygame.K_LEFT or ev.key == pygame.K_a:
                    k = "left"
                elif ev.key == pygame.K_RIGHT or ev.key == pygame.K_d:
                    k = "right"
                if k:
                    self.player.vel.update_speed(k,False)
            elif ev.type == pygame.MOUSEBUTTONDOWN:
                mx,my = renpy.get_mouse_pos()
                self.automove((mx,my))

            if renpy.variant("mobile"):
                if ev.type == pygame.MOUSEBUTTONDOWN:
                    
                    self.joystick.show()
                elif ev.type == pygame.MOUSEBUTTONUP:
                    
                    self.joystick.hide()



            

            


