
init python:

    class RPGRoom:

        # This represents one room in adventure
        # It has connections to other rooms and more useful flags and numbers about itself
        # It contains tilemap for itself

        blank = "images/minimap/btile_empty.png"
        xdim = 13
        ydim = 7
        length = 120
        xbuffer = 180
        ybuffer = 120

        bufferinfo = { # no door, door left/up part, door right/down part - (x,y,a,b)
            "n" : [(0,0,1920,120),(0,0,900,120),(1020,0,900,120)],
            "s" : [(0,960,1920,120),(0,960,900,120),(1020,960,900,120)],
            "w" : [(0,0,180,1080),(0,0,180,480),(0,600,180,480)],
            "e" : [(1740,0,180,1080),(1740,0,180,480),(1740,600,180,480)]
        }

        def __init__(self, pos :tuple, n :'RPGRoom'=None, e :'RPGRoom'=None, w :'RPGRoom'=None, s :'RPGRoom'=None, key :str="", depth :int=0) -> None:
            
            self.connection = {
            "n" : n,
            "e" : e,
            "s" : s,
            "w" : w
            }
            self.key = key
            self.event = None
            self.pos = pos
            self.revealed = False
            self.visited = False
            self.adj = 0
            self.depth = depth
            self.c = ((e is not None) + (w is not None), (n is not None) + (s is not None))

            self.tiles = [[None for _ in range(self.xdim)] for _ in range(self.ydim)]

            self.doors = []
            self.buffers = []

            self.floor = None

        def occupied(self,pos):
            cx,cy = pos
            return self.tiles[cy][cx] is not None

        def neighbours(self,pos):
            px,py = pos
            neighs = []
            if px > 0:
                np = (px-1,py)
                if not self.occupied(np):
                    neighs.append(np)
            if py > 0:
                np = (px,py-1)
                if not self.occupied(np):
                    neighs.append(np)
            if px < self.xdim-1:
                np = (px+1,py)
                if not self.occupied(np):
                    neighs.append(np)
            if py < self.ydim-1:
                np = (px,py+1)
                if not self.occupied(np):
                    neighs.append(np)
            return neighs

        def exact_pos(self,pos):
            return (pos[0]*self.length+self.xbuffer+self.length//2,pos[1]*self.length+self.ybuffer+self.length//2)

        def get_tile(self,pos):
            cx,cy=pos
            cx -= self.xbuffer
            cy -= self.ybuffer
            cx //= self.length
            cy //= self.length
            return (int(cx),int(cy))

        def count_cons(self) -> None:

            self.c = ((self.connection['e'] is not None) + (self.connection['w'] is not None), (self.connection['n'] is not None) + (self.connection['s'] is not None))


        def get_img(self, active :bool) -> Composite:
            return Composite(
                (100,100),
                (0,0), self.get_icon(),
                (0,0), self.get_frame(active))


        def get_icon(self) -> str:

            # Returns a path of icon that this room's event has

            if self.event:
                return self.event.get_icon()

            return self.blank


        def get_frame(self, active :bool) -> str:

            # Returns a frame depending on activity (if the room is currently visited or not)

            return "images/minimap/btile_frame_" + ("active.png" if active else "passive.png")

        def do_flips(self, obj :'MoveAreaObject') -> None:

            fliph = (self.connection['n'] is not None)^(self.c[1] > 0)
            flipv = (self.connection['w'] is not None)^(self.c[0] > 0)

            if fliph:
                obj.fliphorizontal()

            if flipv:
                obj.flipvertical()

        def flip_tmap(self, tmap :list[list[bool]]) -> list[list[bool]]:

            ntmap = copy.deepcopy(tmap)

            fliph = (self.connection['n'] is not None)^(self.c[1] > 0)
            flipv = (self.connection['w'] is not None)^(self.c[0] > 0)

            if fliph:
                for i in range(len(ntmap)//2):
                    ntmap[i], ntmap[-i-1] = ntmap[-i-1], ntmap[i]

            if flipv:
                for i in range(len(ntmap)):
                    for j in range(len(ntmap[0])//2):
                        ntmap[i][j], ntmap[i][-1-j] = ntmap[i][-j-1], ntmap[i][j]
            

            ntmap.insert(0,copy.deepcopy(ntmap[0]))
            ntmap.insert(len(ntmap),copy.deepcopy(ntmap[-1]))
            for row in ntmap:
                row.insert(0,row[0])
                row.insert(0,row[0])
                row.insert(len(row),row[-1])
                row.insert(len(row),row[-1])
                
                
            return ntmap

        def pr(self):
            ln = ""
            for i in range(len(self.tiles)):
                for j in range(len(self.tiles[i])):
                    if self.tiles[i][j] == None:
                        ln += " "
                    else:
                        ln += "x"   
                print(ln)
                ln = ""

        def fill(self, ambient) -> None:

            for key in self.connection:
                k = 1 if self.connection[key] else 0
                self.buffers.append(MoveAreaObject(
                    ambient.texpack.get_buffer(key, k),
                    self.bufferinfo[key][k][0],
                    self.bufferinfo[key][k][1],
                    self.bufferinfo[key][k][2],
                    self.bufferinfo[key][k][3]
                ))

                if self.connection[key]:

                    self.doors.append(MoveAreaDoor(
                        ambient.texpack.get_door(key),
                        key,
                        self
                    ))

                    self.buffers.append(MoveAreaObject(
                        ambient.texpack.get_buffer(key, 2),
                        self.bufferinfo[key][2][0],
                        self.bufferinfo[key][2][1],
                        self.bufferinfo[key][2][2],
                        self.bufferinfo[key][2][3]
                    ))

            def explore():
                q = [(i,j)]
                target = self.tiles[i][j]
                while len(q):
                    newq = []
                    for ii,jj in q:
                        pass
                    q = newq

            self.pms = []
            if self.event:
                for obj,pos in self.event.objects:
                    nobs = ambient.objectpack.get_copy(obj)
                    nobs.setxy(pos[1]*self.length+self.xbuffer,pos[0]*self.length+self.ybuffer)
                    self.do_flips(nobs)

                    self.tiles[pos[0]][pos[1]] = nobs

                fmap = [[True]*len(self.tiles[0]) for _ in range(len(self.tiles))]
                if False:
                    for i in range(len(self.tiles)):
                        for j in range(len(self.tiles[i])):
                            if fmap[i][j] and self.tiles[i][j] is not None:

                                tex = ambient.texpack.find_auto(self.tiles[i][j].name)
                                if tex is None:
                                    continue

                                q = [(i,j)]
                                island = []
                                mini = i
                                minj = j
                                maxi = i
                                maxj = j
                                while len(q):
                                    newq = []
                                    for ii,jj in q:
                                        island.append((ii,jj))
                                        fmap[ii][jj] = False
                                        self.tiles[i][j].visible = False
                                        mini = min(mini,ii)
                                        maxi = max(maxi,ii)
                                        minj = min(minj,jj)
                                        maxj = max(maxj,jj)
                                        if ii-1>=0 and fmap[ii-1][jj] and self.tiles[ii-1][jj] is not None and self.tiles[ii-1][jj].name == self.tiles[i][j].name:
                                            newq.append((ii-1,jj))
                                        if ii+1<len(self.tiles) and fmap[ii+1][jj] and self.tiles[ii+1][jj] is not None and self.tiles[ii+1][jj].name == self.tiles[i][j].name:
                                            newq.append((ii+1,jj))
                                        if jj-1>=0 and fmap[ii][jj-1] and self.tiles[ii][jj-1] is not None and self.tiles[ii][jj-1].name == self.tiles[i][j].name:
                                            newq.append((ii,jj-1))
                                        if jj+1<len(self.tiles[0]) and fmap[ii][jj+1] and self.tiles[ii][jj+1] is not None and self.tiles[ii][jj+1].name == self.tiles[i][j].name:
                                            newq.append((ii,jj+1))
                                    q = newq
                                tmap = [[False]*(maxj-minj+1) for _ in range(maxi-mini+1)]
                                for ii,jj in island:
                                    tmap[ii-mini][jj-minj] = True
                                pm = AutotileMap(tex,tmap,self.length,len(tmap[0]),len(tmap))
                                print(pm.dims)
                                self.pms.append((self.length*(minj+1),self.length*(mini+1)))
                                print(self.pms[-1])
                                self.pms.append(pm.image)
                
                am = AutotileMap(ambient.texpack.get_floor(),self.flip_tmap(self.event.tmap))
                if len(self.pms):
                    print(self.pms)
                    self.floor = Composite(am.dims,(0,0),am.image,*(self.pms))
                self.floor = am.image



    class RPGRoomMap:

        # This is whole map of an adventure
        # It contains an ambient and rooms in which the adventure is taking place
        # It has mehtods for moving from room to room
        # It has a method for parsing RoomMapGenerator's matrix into RPGRoom tree

        adj = [[(1,0),'s'],[(0,1),'e'],[(-1,0),'n'],[(0,-1),'w']]
        allowed = {"s","p","d"}
        dir_pairs = {"n":"s","s":"n","w":"e","e":"w"}
        dir_align = {"s":(0.5,0.95),"e":(0.95,0.5),"n":(0.5,0.05),"w":(0.05,0.5)}
        map_mask = Image("images/minimap/map_mask.png")
        map_frame = Image("images/minimap/map_frame.png")
        map_bg = Image("images/minimap/map_bg.png")

        def __init__(self, ambient :'Ambient', demo :'RPGRoom'=None) -> None:
            
            self.ambient = ambient

            if demo:
                self.start = demo
            else: 
                self.start = self.parse(RoomMapGenerator(ambient.random_pattern()).generate_roommap())

            self.rooms = self.get_all()
            self.revealed = set()
            self.current = None

            self.boss = None
            self.bossroom = None

            self.bounded = True

            if not demo:
                self.initialize()


        def initialize(self) -> None:
            
            for room in self.rooms:
                room.count_cons()
            # Initializes states for all rooms
            self.randomize_rooms()
            self.current = self.start
            for x in self.start.connection.values():
                if x:
                    x.revealed = True
                    self.revealed.add(x)
            self.start.revealed = True
            self.revealed.add(self.start)
            self.start.visited = True


        def move(self, direction :str) -> None:

            # This method is for moving from room to room
            # It changes current room to the room adjecent to it in the given direction
            # It reveals adjecent rooms of newly visited room

            self.current = self.current.connection[direction]

            for x in self.current.connection.values():
                if x:
                    x.revealed = True
                    self.revealed.add(x)

            self.current.visited = True


        def randomize_rooms(self) -> int:
            
            # This method fills out the rooms
            # It calls Ambients fill_events method on viable rooms

            arr = []

            for x in self.rooms:
                if x.key == "d":
                    x.event = self.ambient.reventpack.get_r("boss",x.c)
                    self.boss = x.event
                    self.bossroom = x
                elif x.key == 'p':
                    arr.append(x)
                elif x.key == 's':
                    x.event = self.ambient.reventpack.get_r("no",x.c)

            self.ambient.fill_events(arr)

            for room in self.rooms:
                room.fill(self.ambient)
            

        def get_all(self) -> list['RPGRoom']:

            # Returns all rooms in this map
            # *TODO* Should be done during parsing but i am lazy 

            q = [self.start]
            arr = []

            while len(q):
                newq = []
                for x in q:
                    arr.append(x)
                    c = 0
                    for t in x.connection.values():
                        if t:
                            c += 1
                            if t not in arr:
                                newq.append(t)
                    x.adj = c
                q = newq

            return arr

        def render(self,width, height, st, at, r):

            disp,pos = self.create_disp()

            tf = Transform(disp,zoom=0.5)

            r.blit(renpy.render(tf, width, height, st, at), pos)

        def create_disp(self):

            imax = 0
            imin = 0
            jmin = 0
            jmax = 0
            arr = []
            for r in self.revealed:
                imax = max(imax,r.pos[0])
                imin = min(imin,r.pos[0])
                jmin = min(jmin,r.pos[1])
                jmax = max(jmax,r.pos[1])
            for r in self.revealed:
                arr.append(((r.pos[1]-jmin)*100,(r.pos[0]-imin)*100))
                arr.append(Transform(r.get_img(r is self.current),alpha=1.0 if r.visited else 0.2))
            
            i = imax-imin
            j = jmax-jmin
            disp = Composite((j*100,i*100),*arr)
            pos = (1920-j*50-70,20)
            if self.bounded:
                ci = self.current.pos[0]-imin
                cj = self.current.pos[1]-jmin
                disp = Crop((0,0,600,360),Composite((600,360),(0,0),self.map_bg,(250-cj*100,130-ci*100),disp,(0,0),self.map_frame))
                pos = (1600,20)
            return disp, pos

        def parse(self, tileset:list[list[str]]) -> 'RPGRoom':

            # Parses generated matrix into rpgroom connection tree
            # Returns first room

            def adjt(pt :tuple) -> list[tuple[int,int],str]:

                # Returns all valid adjecent tiles paired with keyword for direction

                ad = []

                for x,k in self.adj:
                    a = x[0] + pt[0]
                    b = x[1] + pt[1]
                    if 0 <= a < len(tileset) and 0 <= b < len(tileset[0]) and tileset[a][b] in self.allowed:
                        ad.append([(a,b),k])

                return ad

            st = None

            for i in range(len(tileset)):
                for j in range(len(tileset[0])):
                    if tileset[i][j] == "s":
                        st = (i,j)
                        tileset[i][j] = 'e'
                        break
                if st:
                    break

            adjecent = adjt(st)
            st = RPGRoom(pos=st,key="s",depth=0)

            for x,k in adjecent:
                st.connection[k] = x

            q = [st]
            depth = 0

            while len(q):
                newq = []
                depth += 1
                for x in q:
                    for key,value in x.connection.items():
                        if isinstance(value,tuple):
                            pom = RPGRoom(pos=value,key=tileset[value[0]][value[1]],depth=depth)
                            tileset[value[0]][value[1]] = 'e'
                            k = self.dir_pairs[key]
                            pom.connection[k] = x
                            x.connection[key] = pom

                            adjecent = adjt(value)
                            for xx,kk in adjecent:
                                pom.connection[kk] = xx
                            newq.append(pom)
                q = newq

            return st
