import sys, pygame

pygame.init()

screen = pygame.display.set_mode((1280,720))

#clock = pygame.time.Clock()

print("We are assuming Elastic Condition")

left = [0,720/2]
right = [1280,720/2]

class Ball() :
    def __init__(self,Vx, Vy,loc:list,mass,colourr,radius) :
        self.Vx = Vx
        self.Vy = Vy
        self.loc = loc
        self.m = mass
        self.colour=colourr
        self.radius = radius

    def ball_draw(self):
        return pygame.draw.circle(screen,self.colour,self.loc,self.radius)

    def ball_speed(self):
        self.loc[0] += self.Vx
        self.loc[1] += self.Vy

    def collision_wall(self):
        if self.loc[0] - self.radius < 0 or self.loc[0] + self.radius>1280 : 
            self.Vx = -self.Vx
        if self.loc[1] - self.radius < 0 or self.loc[1] + self.radius >720 : 
            self.Vy = -self.Vy


class Collision2B():
    def __init__(self,o1_name,o2_name) : 
        self.o1= o1_name
        self.o2 = o2_name

    def ContColl(self):
        if (((self.o1.loc[0] - self.o2.loc[0])**2) + ((self.o1.loc[1] - self.o2.loc[1])**2)) < (self.o1.radius+self.o2.radius)**2 : 
            self.o1vxm = (((self.o1.m - self.o2.m)/(self.o1.m + self.o2.m))*self.o1.Vx) + (((2*self.o2.m)/(self.o1.m + self.o2.m))*self.o2.Vx)
            self.o1vym = (((self.o1.m - self.o2.m)/(self.o1.m + self.o2.m))*self.o1.Vy) + (((2*self.o2.m)/(self.o1.m + self.o2.m))*self.o2.Vy)

            self.o2vxm = (((self.o2.m - self.o1.m)/(self.o2.m + self.o1.m))*self.o2.Vx) + (((2*self.o1.m)/(self.o2.m + self.o1.m))*self.o1.Vx)
            self.o2vym = (((self.o2.m - self.o1.m)/(self.o2.m + self.o1.m))*self.o2.Vy) + (((2*self.o1.m)/(self.o2.m + self.o1.m))*self.o1.Vy)

            self.o1.Vx = self.o1vxm
            self.o1.Vy = self.o1vym
            self.o2.Vx = self.o2vxm
            self.o2.Vy = self.o2vym

        
vxball1 = float((input("Enter the Vx of Ball 1:")))
vyball1 = float((input("Enter the Vy of Ball 1:")))
radiusball1 = int(input("Enter the radius of ball1 : "))
left1 = left
right1 = right
left1[0] += radiusball1
right1[0] -= radiusball1
locball1 = input("Enter the location of ball1 (left/right):")
if locball1 == "left" :
    locball1=left1
elif locball1 == "right" : 
    locball1 = right1
massball1 = int(input("Enter the mass of ball1:"))
colourball1 = input("Enter the colour of ball 1:")


vxball2 = float((input("Enter the Vx of Ball 2:")))
vyball2 = float((input("Enter the Vy of Ball 2:")))
radiusball2 = int(input("Enter the radius of ball2 : "))
left2 = left
right2 = right
left2[0] += radiusball2
right2[0] -= radiusball2
locball2 = input("Enter the location of ball2 (left/right):")
if locball2 == "left" :
    locball2=left2
elif locball2 == "right" : 
    locball2 = right2
massball2 = int(input("Enter the mass of ball2:"))
colourball2 = input("Enter the colour of ball 2:")


ball1 = Ball(vxball1,vyball1,locball1,massball1,colourball1,radiusball1)
ball2 = Ball(vxball2,vyball2,locball2,massball2,colourball2,radiusball2)

colvar = Collision2B(ball1,ball2)

ball1.ball_draw()
ball2.ball_draw()

while True : 
    for event in pygame.event.get() :
        if event.type == pygame.QUIT :
            sys.exit()
    ball1.ball_speed()
    ball2.ball_speed()
    ball1.collision_wall()
    ball2.collision_wall()
    colvar.ContColl()
    screen.fill("black")
    ball1.ball_draw()
    ball2.ball_draw()
    pygame.display.flip()

    

