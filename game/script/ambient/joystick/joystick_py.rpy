init python:
    class MobileJoystick:

        angle_breakpoints = [-7*math.pi/8,-5*math.pi/8,-3*math.pi/8,-math.pi/8,math.pi/8,3*math.pi/8,5*math.pi/8,7*math.pi/8,math.pi]
        directions = [["left"],["left","down"],["down"],["right","down"],["right"],["right","up"],["up"],["left","up"],["left"]]
        dotangle = [-math.pi,-3/4*math.pi,-math.pi/2,-math.pi/4,0,math.pi/4,math.pi/2,3*math.pi/4,math.pi]
        circle = Image("images/joystick/circle.png")
        dot = Image("images/joystick/dot.png")
        radius_circle = 125
        radius_dot = 15
        dotrad = 90
        def __init__(self, player=None):
            self.showing = False
            self.active = False
            self.pos = [0,0]
            self.disp = None
            self.dispi = None
            self.player = player
            self.dotangle = self.dotangle[::-1]

        def make_disp(self, i):
            self.dispi = i
            if self.active:
                dotx = self.radius_circle + int(math.cos(self.dotangle[self.dispi])*self.dotrad) - self.radius_dot 
                doty = self.radius_circle + int(math.sin(self.dotangle[self.dispi])*self.dotrad) - self.radius_dot
                self.disp = Composite((self.radius_circle*2,self.radius_circle*2),(0,0),self.circle,(dotx,doty),self.dot)
            else:
                self.disp = Composite((self.radius_circle*2,self.radius_circle*2),(0,0),self.circle,(self.radius_circle-self.radius_dot,self.radius_circle-self.radius_dot),self.dot)
            

        def render(self, width, height, st, at, r):
            if self.disp:
                r.blit(renpy.render(self.disp, width, height, st, at), (self.pos[0],self.pos[1]))
                
        def show(self):
            x,y = renpy.get_mouse_pos()
            self.pos[0] = x-self.radius_circle
            self.pos[1] = y-self.radius_circle
            self.showing = True

        def hide(self):
            self.player.vel.update_joystick_speed([])
            self.showing = False
            self.active = False

        def set_speed(self) -> None:
            if self.showing:
                x,y = renpy.get_mouse_pos()
                if math.sqrt((self.pos[1]-y+self.radius_circle)**2+(self.pos[0]-x+self.radius_circle)**2)<10:
                    self.active = False
                    if self.dispi != None:
                        self.make_disp(None)
                else:
                    self.active = True
                if self.active:
                    fi = math.atan2(-y+self.pos[1]+self.radius_circle,x-self.pos[0]-self.radius_circle)

                    for i,x in enumerate(self.angle_breakpoints):
                        if fi <= x:
                            self.player.vel.update_joystick_speed(self.directions[i])
                            if i != self.dispi:
                                self.make_disp(i)
                            break
                else:
                    self.player.vel.update_joystick_speed([])



screen joystick_scr(js):
    modal True
    zorder 20
    add js

label demo_joystick_label:
    $ joystick = MobileJoystick()

    label show_joystick_label:

        show screen joystick_scr(js = joystick)
        pause
        jump show_joystick_label
