init python:
    import heapq

    class PriorityQueue:
        def __init__(self):
            self.elements: list[tuple[int, T]] = []
        
        def empty(self) -> bool:
            return not self.elements
        
        def put(self, item: T, priority: int):
            heapq.heappush(self.elements, (priority, item))
        
        def get(self) -> T:
            return heapq.heappop(self.elements)[1]

    class AStar:
        def __init__(self,player,cmap,loc):
            self.p = player
            self.cmap = cmap
            self.grid = cmap.tiles
            self.loc = loc
            self.end = cmap.get_tile(loc)
            self.beg = cmap.get_tile(self.p.xy())

            self.final_path = None
        
        def search(self):
            def heuristics(p1,p2):
                return abs(p1[0]-p2[0])+abs(p1[1]-p2[1])
                
            frontier = PriorityQueue()
            frontier.put(self.beg,0)
            came_from = {}
            cost_so_far = {}
            came_from[self.beg] = None
            cost_so_far[self.beg] = 0

            while not frontier.empty():
                current = frontier.get()

                if current == self.end:
                    break
                
                for next_ in self.cmap.neighbours(current):
                    new_cost = cost_so_far[current] + 1
                    if next_ not in cost_so_far or new_cost < cost_so_far[next_]:
                        cost_so_far[next_] = new_cost
                        priority = new_cost + heuristics(self.end,next_)
                        frontier.put(next_, priority)
                        came_from[next_] = current
            
            current = self.end
            path = []
            while current != self.beg:
                path.append(current)
                if current not in came_from:
                    return []
                current = came_from[current]

            if len(path) <= 1:
                return []
            fp = [self.loc,path[1]]
            lastd = [0,0]
            for i in range(2,len(path)):
                if path[i][0] - fp[-1][0] == lastd[0] and path[i][1] - fp[-1][1] == lastd[1]:
                    fp[-1] = path[i]
                else:
                    lastd = [path[i][0] - fp[-1][0],path[i][1] - fp[-1][1]]
                    fp.append(path[i])

            return fp
