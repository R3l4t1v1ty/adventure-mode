
init python:

    class AutotileTexture:

        # This class takes care of autotile logic
        # It has tex which is path to the desired 
        # autotile texture

        def __init__(self, tex :str, dim :int) -> None:

            self.tex = tex
            self.dim = dim
            self.dim2 = dim//2

            self.c1 = Crop((0,0,self.dim,self.dim),self.tex)
            self.c2 = Crop((self.dim,0,self.dim,self.dim),self.tex)
            self.c3 = Crop((0,self.dim,2*self.dim,2*self.dim),self.tex)

            up_left = {
            (0,0):Crop((dim,2*dim,self.dim2,self.dim2),self.tex),
            (1,0):Crop((dim,dim,self.dim2,self.dim2),self.tex),
            (0,1):Crop((0,2*dim,self.dim2,self.dim2),self.tex),
            (1,1):Crop((0,dim,self.dim2,self.dim2),self.tex),
            (-1,-1):Crop((dim,0,self.dim2,self.dim2),self.tex)
            }
            up_right = {
            (0,0):Crop((self.dim2,2*dim,self.dim2,self.dim2),self.tex),
            (1,0):Crop((self.dim2,dim,self.dim2,self.dim2),self.tex),
            (0,1):Crop((3*self.dim2,2*dim,self.dim2,self.dim2),self.tex),
            (1,1):Crop((3*self.dim2,dim,self.dim2,self.dim2),self.tex),
            (-1,-1):Crop((3*self.dim2,0,self.dim2,self.dim2),self.tex)
            }
            down_left = {
            (0,0):Crop((dim,3*self.dim2,self.dim2,self.dim2),self.tex),
            (1,0):Crop((dim,5*self.dim2,self.dim2,self.dim2),self.tex),
            (0,1):Crop((0,3*self.dim2,self.dim2,self.dim2),self.tex),
            (1,1):Crop((0,5*self.dim2,self.dim2,self.dim2),self.tex),
            (-1,-1):Crop((dim,self.dim2,self.dim2,self.dim2),self.tex)
            }
            down_right = {
            (0,0):Crop((self.dim2,3*self.dim2,self.dim2,self.dim2),self.tex),
            (1,0):Crop((self.dim2,5*self.dim2,self.dim2,self.dim2),self.tex),
            (0,1):Crop((3*self.dim2,3*self.dim2,self.dim2,self.dim2),self.tex),
            (1,1):Crop((3*self.dim2,5*self.dim2,self.dim2,self.dim2),self.tex),
            (-1,-1):Crop((3*self.dim2,self.dim2,self.dim2,self.dim2),self.tex)
            }

            self.tmap = {
            "red" : up_left,
            "green" : up_right,
            "yellow" : down_left,
            "blue" : down_right
            }

            return

        def __init__old__(self,tex):
            self.c1 = Crop((0,0,self.dim,self.dim),self.tex)
            c2 = Crop((self.dim,0,self.dim,self.dim),self.tex)
            c3 = Crop((0,self.dim,2*self.dim,2*self.dim),self.tex)


            up_left = {
            (0,0):Crop((self.dim,2*self.dim,self.dim2,self.dim2),self.tex),
            (1,0):Crop((self.dim,self.dim,self.dim2,self.dim2),self.tex),
            (0,1):Crop((0,2*self.dim,self.dim2,self.dim2),self.tex),
            (1,1):Crop((0,self.dim,self.dim2,self.dim2),self.tex),
            (-1,-1):Crop((self.dim,0,self.dim2,self.dim2),self.tex)
            }

            up_right = {
            (0,0):Crop((self.dim2,2*self.dim,self.dim2,self.dim2),self.tex),
            (1,0):Crop((self.dim2,self.dim,self.dim2,self.dim2),self.tex),
            (0,1):Crop((3*self.dim2,2*self.dim,self.dim2,self.dim2),self.tex),
            (1,1):Crop((3*self.dim2,self.dim,self.dim2,self.dim2),self.tex),
            (-1,-1):Crop((3*self.dim2,0,self.dim2,self.dim2),self.tex)
            }

            down_left = {
            (0,0):Crop((self.dim,3*self.dim2,self.dim2,self.dim2),self.tex),
            (1,0):Crop((self.dim,5*self.dim2,self.dim2,self.dim2),self.tex),
            (0,1):Crop((0,3*self.dim2,self.dim2,self.dim2),self.tex),
            (1,1):Crop((0,5*self.dim2,self.dim2,self.dim2),self.tex),
            (-1,-1):Crop((self.dim,self.dim2,self.dim2,self.dim2),self.tex)
            }

            down_right = {
            (0,0):Crop((self.dim2,3*self.dim2,self.dim2,self.dim2),self.tex),
            (1,0):Crop((self.dim2,5*self.dim2,self.dim2,self.dim2),self.tex),
            (0,1):Crop((3*self.dim2,3*self.dim2,self.dim2,self.dim2),self.tex),
            (1,1):Crop((3*self.dim2,5*self.dim2,self.dim2,self.dim2),self.tex),
            (-1,-1):Crop((3*self.dim2,self.dim2,self.dim2,self.dim2),self.tex)
            }

            self.tmap = {
            "red" : up_left,
            "green" : up_right,
            "yellow" : down_left,
            "blue" : down_right
            }


        def create_image(self, adj :list[bool]) -> renpy.Displayable:

            # Creates an image for a tile depending on it's adjecent tiles.
            # adj is list of adjecent tiles and lastly the current tile.

            if not adj[4]:
                return self.c1
            red = self.get("red",adj[0],adj[1],adj[3]) #[adj[0],adj[1],adj[3]]
            green = self.get("green",adj[2],adj[1],adj[5]) #[adj[2],adj[1],adj[4]]
            yellow = self.get("yellow",adj[6],adj[7],adj[3]) #[adj[5],adj[6],adj[3]]
            blue = self.get("blue",adj[8],adj[7],adj[5]) #[adj[7],adj[6],adj[4]]

            return Composite((self.dim,self.dim),
                            (0,0),red,
                            (self.dim2,0),green,
                            (0,self.dim2),yellow,
                            (self.dim2,self.dim2),blue)


        def get(self, key :str, d :bool, h :bool, v :bool) -> renpy.Displayable:

            if not h and not v:
                return self.tmap[key][(1,1)]
            if not h:
                return self.tmap[key][(1,0)]
            if not v:
                return self.tmap[key][(0,1)]
            if not d:
                return self.tmap[key][(-1,-1)]

            return self.tmap[key][(0,0)]



    class AutotileMap:

        # This class creates image for template map tmap
        # Using autotile texture tex
        # self.image saves newely made texture image 
        # template map is bool matrix, with True 
        # being secondary texture for autotiling
        # default map size for this game is 17x9

        opts = [True,False]
       
        def __init__(self, tex :str, tmap :list[list[bool]], dim :int=120, xdim :int=17,ydim :int=9) -> None:
            
            self.texture = AutotileTexture(tex,dim)
            self.tmap = tmap 

            self.xdim=xdim
            self.ydim=ydim

            texmap = []
            def get_adj(i,j):
                adj = []
                x = [-1,0,1]
                y = [-1,0,1]
                for py in y:
                    for px in x:
                        adj.append(self.tmap[i+py][j+px] if 0 <= j+px < self.xdim and 0 <= i+py < self.ydim else True)
                return adj

            for i in range(self.ydim):
                for j in range(self.xdim):
                    texmap += [(j*dim,i*dim),self.texture.create_image(get_adj(i,j))]

            self.image = Composite((dim*self.xdim,dim*self.ydim),*texmap)
            self.dims = (dim*self.xdim,dim*self.ydim)

    """ class CompositeAutotileMap:

        def __init__(self, tex_paths :list[str], tmap :list[list[str]], dim :int=self.dim, xdim :int=17, ydim :int=9) -> None:
            
            self.textures = [AutotileTexture(tpath,dim) for tpath in tex_paths]

            self.tmap = tmap

            self.xdim = xdim
            self.ydim = ydim

            texmap = []
            def get_adj(i,j):
                pass

            for i in range(self.ydim):
                for j in range(self.xdim):
                    texmap += [(j*dim,i*dim),self.textures[0].create_image(get_adj(i,j))]
            
            self.image = Composite((dim*self.xdim,dim*self.ydim),*texmap) """
