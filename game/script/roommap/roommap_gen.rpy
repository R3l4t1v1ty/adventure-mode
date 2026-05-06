
init -1 python:
    
    class RoomMapGenerator:

        # This generates roommap
        # It need pattern and optionally length
        # It returns matrix where:
        # 's' is start
        # 'p' is path
        # 'd' is end
        # 'e' is empty
        # 'f' is forbidden

        def __init__(self, pattern :Pattern, length:int=15) -> None:
            
            self.pattern = pattern
            
            self.n = math.ceil(length * self.pattern.len_mod)


        def generate_roommap(self) -> list[list[str]]:

            # Function that generates matrix
            # The rules for generation are:
            # 1) x coordinate of main path never decreases
            # 2) there musnt be a cluster of 4 or more mutualy adjecent tiles
            # 3) pattern comes with predefined fobidden spots
            # 4) after main path is done, other rooms are sequentialy added to valid spots
            # after adding 2 additional rows to the matrix 

            adj_mov = [(1,0),(0,1),(-1,0)]
            adjt = [(1,0),(0,1),(-1,0),(0,-1)]
            allowed = {"s","p","d"}

            tiles = []
            states = []

            def copy_mat(mat :list[list[str]]) -> list[list[str]]:

                # Creates a deep copy of matrix of strings (characters)

                cpy = [[mat[i][j] for j in range(len(mat[0]))] for i in range(len(mat))]

                return cpy

            def add_state() -> None:

                # Adds current tileset to the states array

                arr = copy_mat(tileset)

                states.append(arr)

            def get_opts() -> list[tuple[int,int]]:

                # Finds what are options for main path to go
                # If there are no options, it will be handled outside this helper function

                opts = []
                for x in adj_mov:
                    a = x[0]+i
                    b = x[1]+j
                    if 0 <= a < len(tileset) and 0 <= b < len(tileset[0]) and tileset[a][b] == 'e':
                        opts.append((a,b))
                return opts

            def adj_count(pt :tuple[int,int]) -> int:

                # Finds a score for a tile that depicts how many adjecent tiles are filled
                # With imposing restriction of start and end being autofails

                cnt = 0
                bl = 0
                
                for x in adjt:
                    a = x[0] + pt[0]
                    b = x[1] + pt[1]
                    if 0 <= a < len(tileset) and 0 <= b < len(tileset[0]):
                        if tileset[a][b] == 'p':
                            cnt += 1
                            bl = 1
                        elif tileset[a][b] == 's' or tileset[a][b] == 'd':
                            cnt += 1

                return cnt*bl

            tileset = self.pattern.generate_copy()

            i = self.pattern.start[0]
            j = self.pattern.start[1]

            tiles.append((i,j))

            while len(tiles) < self.n-1:
                options = get_opts()

                if len(options)==0:
                    states.pop()
                    tl = tiles.pop()
                    i = tiles[-1][0]
                    j = tiles[-1][1]
                    tileset = copy_mat(states[-1])
                    tileset[tl[0]][tl[1]] = "f"
                    continue

                r = random.randint(0,len(options)-1)

                for k,x in enumerate(options):
                    if k == r:
                        i = x[0]
                        j = x[1]
                        tileset[i][j] = "p"
                        tiles.append((i,j))
                        continue
                    tileset[x[0]][x[1]] = "f"


                add_state()

                if j == len(tileset[0])-1:
                    break

            tileset[i][j] = 'd'

            for x in tileset:
                for i in range(len(x)):
                    if x[i] == 'f':
                        x[i] = 'e'

            tileset.insert(0,["e","e","e","e","e","e","e","e"])
            tileset.insert(len(tileset),["e","e","e","e","e","e","e","e"])

            count = len(tiles)


            while count != self.n:
                arr = []

                for ii in range(len(tileset)):
                    for jj in range(len(tileset[ii])):
                        if tileset[ii][jj] == 'e':
                            cnt = adj_count((ii,jj))
                            if cnt == 1:
                                arr.append((ii,jj))
                if len(arr) == 0:
                    break

                sp = random.choice(arr)

                tileset[sp[0]][sp[1]] = 'p'

                count += 1

            return tileset
