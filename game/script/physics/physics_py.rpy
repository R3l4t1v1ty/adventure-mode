
init python:

    class PhVelocity:

        # This contains velocity of any movable objects.
        # It can calculate change in position given time passed
        # It normalizes diagonal speed so its always approximately the same

        basev = 10
        diagv = 7
        vmap = {
        "up" : [0,-1],
        "down" : [0,1],
        "left" : [-1,0],
        "right" : [1,0]
        }

        dir_key = {
            (0,0) : [],
            (0,-1) : ['up'],
            (0,1) : ['down'],
            (-1,0) : ['left'],
            (1,0) : ['right'],
            (1,-1) : ['up','right'],
            (-1,-1) : ['up','left'],
            (1,1) : ['down','right'],
            (-1,1) : ['down','left'] 
        }

        directions = {
            (0,0) : None,
            (0,-1) : 'n',
            (0,1) : 's',
            (-1,0) : 'w',
            (1,0) : 'e',
            (1,-1) : 'ne',
            (-1,-1) : 'nw',
            (1,1) : 'se',
            (-1,1) : 'sw' 
        }

        def __init__(self, vx :float=0, vy :float=0) -> None:

            self.v = [vx,vy]

            self.keys = {
            "up" : False,
            "down" : False,
            "left" : False,
            "right" : False
            }

        def clear_speed(self):

            self.keys = {
            "up" : False,
            "down" : False,
            "left" : False,
            "right" : False
            }
            self.v=[0,0]


        def direction(self):

            vx = int(self.vx())
            vy = int(self.vy())

            if vx > 0:
                vx = 1
            elif vx < 0:
                vx = -1
            if vy > 0:
                vy = 1
            elif vy < 0:
                vy = -1
            
            key = (vx,vy)

            return self.directions[key]

        def vx(self) -> float:

        # Returns x component of velocity vector

            return self.v[0]


        def vy(self) -> float:

            # Returns y component of velocity vector

            return self.v[1]


        def deltax(self, t :float) -> float:

            # Returns movement over x axis in given time

            return self.v[0] * t


        def deltay(self, t:float) -> float:

            # Returns movement over y axis in given time

            return self.v[1] * t


        def normalize(self) -> bool:

            # This method normalizes resulting speed to 10
            # if the object is moving diagonaly
            # by setting both speeds to 7

            if not self.v[0] or not self.v[1]:
                return False

            self.v[0] = int(math.copysign(self.diagv,self.v[0]))
            self.v[1] = int(math.copysign(self.diagv,self.v[1]))

            return True


        def update_speed(self, key :str, signal :bool) -> None:

            # This method updates speed of the object when button that interacts 
            # with speed is pressed.
            # It normalizes speed vector in the end.

            self.keys[key] = signal
            self.v = [0,0]

            for k,s in self.keys.items():
                if s:
                    self.v[0] += self.vmap[k][0]*self.basev
                    self.v[1] += self.vmap[k][1]*self.basev

            self.normalize()

        def update_joystick_speed(self, keys) -> None:
            for key in self.keys:
                self.keys[key] = False
            for key in keys:
                self.keys[key] = True

            self.v[1] = 0
            self.v[0] = 0
            
            if self.keys['down'] == True:
                self.v[1] = 10
            elif self.keys['up'] == True:
                self.v[1] = -10
            if self.keys['left'] == True:
                self.v[0] = -10
            elif self.keys['right'] == True:
                self.v[0] = 10

            self.normalize()

            

            


    class PhAABB:

        # This is Axis Aligned Bounding Box
        # It servers as a collision detector for images
        # Since most objects in this game will be AABB
        # With the exception being cards in hand

        def __init__(self, x:float, y:float, a:float, b:float, xoffset:float, yoffset:float) -> None:
            self.x = x
            self.y = y
            self.yoffset = yoffset
            self.xoffset = xoffset
            self.a = a
            self.b = b

            self.vel = PhVelocity()
        
        def xy(self):
            return (self.x,self.y)

        def moving(self) -> str:

            return self.vel.direction()

        def x2(self):

            return self.x+self.a

        def y2(self):

            return self.y+self.b

        def xyab(self) -> str:

            return str(int(self.x)) + ", " +str(int(self.y)) + ", "+str(int(self.a)) + ", "+str(int(self.b)) + ", "

        def get_strpos(self) -> str:

            return "x: " + str(int(self.x)) + ", y: " + str(int(self.y))


        def get_intpos(self):

            # Returns position tuple converted to int

            return (int(self.x-self.xoffset),int(self.y-self.yoffset))


        def move(self, mul :float) -> None:

            # Calls move on x axis and move on y axis methods
            # This may be never used!

            self.movex(mul)
            self.movey(mul)


        def movex(self, mul :float) -> None:

            # Moves object on x axis in time mul
            # Also makes sure object can't leave the screen

            self.x += self.vel.deltax(mul)

            self.x = max(self.x,0)
            self.x = min(self.x,1920-self.a)


        def movey(self, mul :float) -> None:

            # Moves object on y axis in time mul
            # Also makes sure object can't leave the screen

            self.y += self.vel.deltay(mul)

            self.y = max(self.y,0)
            self.y = min(self.y,1080-self.b)

        def setxy(self, x :float, y :float) -> None:

            self.x = x
            self.y = y


        def setx(self, x :float) -> None:

            # Sets horizontal position to x

            self.x = x


        def sety(self, y :float) -> None:

            # Sets vertical position to y

            self.y = y


        def yis_inside(self, y :float) -> bool:

            # Checks if y is inside y interval of this object
            return (self.y < y < self.y2())


        def xis_inside(self, x :float) -> bool:

            # Checks if x is inside x interval of this object

            return (self.x < x < self.x2())


        def collides(self, obj :'PhAABB') -> bool:

            # Simple collision check of obj and self

            return ((obj.yis_inside(self.y) or obj.yis_inside(self.y2()) or self.yis_inside(obj.y) or self.yis_inside(obj.y2())) and 
                    (obj.xis_inside(self.x) or obj.xis_inside(self.x2()) or self.xis_inside(obj.x) or self.xis_inside(obj.x2())))

        #         x    y    a    b
        # self: 1700, 580, 120, 120
        # obj:  1740, 600, 180, 480

        # obj.yis_inside(self.y) -> obj.y < self.y < obj.y2 -> 600 < 580 < 1080 -> False
        # obj.yis_inside(self.y2)-> obj.y < self.y2< obj.y2 -> 600 < 700 < 1080 -> True
        # self.

        def xcollides(self, obj :'PhAABB', vmul :float) -> float|bool:

            # Collision check on x axis
            # If there is no collision it will return False
            # If there is collision, it returns x position of collision

            if not obj.yis_inside(self.y) and not obj.yis_inside(self.y2()) and not self.yis_inside(obj.y) and not self.yis_inside(obj.y2()):
            #if not self.ycollision(obj):
                return False

            nx = self.x + self.vel.vx()*vmul

            if self.vel.vx() > 0:
                np = nx + self.a

                if not obj.xis_inside(np):
                    return False

                return obj.x-self.a
                
            np = nx

            if not obj.xis_inside(np):
                return False

            return obj.x+obj.a

        def ycollides(self, obj :'PhAABB', vmul :float) -> float|bool:

            # Collision check on y axis
            # If there is no collision it will return False
            # If there is collision, it returns y position of collision

            if not obj.xis_inside(self.x) and not obj.xis_inside(self.x2()) and not self.xis_inside(obj.x) and not self.xis_inside(obj.x2()):
                return False

            ny = self.y + self.vel.vy()*vmul

            if self.vel.vy() > 0:
                np = ny + self.b

                if not obj.yis_inside(np):
                    return False

                return obj.y - self.b

            np = ny

            if not obj.yis_inside(np):
                return False

            return obj.y+obj.b


        def fliphorizontal(self, dy :float=0) -> None:

            # Returns symmetrical position of self over horizontal axis 
            # Axis is middle of the screen, 540 on y axis
            # Result is moved towards center by dy 

            ny = 1080-self.y-self.b
            ny += (dy if ny < 540 else -dy)

            self.y = ny

        def flipvertical(self, dx :float=0) -> None:

            # Returns symmetrical position of self over vertical axis 
            # Axis is middle of the screen, 960 on x axis
            # Result is moved towards center by dy 

            nx = 1920-self.x-self.a
            nx += (dx if nx < 960 else -dx)

            self.x = nx