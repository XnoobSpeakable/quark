import random
from types import new_class
import math
import pygame as pg

print("wow such particle")  # yes -L # inb0 this stays in the final version -L
# ah, yes, there's a call feature in code with me -L
# ok so we need to get a 2 scene / window -X
# i'm thinking pygame -L
#LGTM -X # lesbian gay tisexual mransgender -L
# looks hood to me -X

# Example file showing a basic pygame "game loop"

# CONSTANTS
# put constants here for the later simulation crap -X
e = 1.602176634e-19
k_e = 2e2#9
c = 25
#1px/0.1fm -l
#proton diameter: 8.4192 pixels
#electron diameter: doesnt exist, lets set it to like 2px idfk
print(e)

# pygame setup
pg.init()
screen = pg.display.set_mode((1200, 800))
clock = pg.time.Clock()
running = True


class Particle(pg.sprite.Sprite):
    """A ball that will move across the screen
    Returns: ball object
    Functions: update, calcnewpos
    Attributes: area, vector"""

    charge = 0
    mass = 0
    color = pg.Color(255, 255, 255)
    affected_by_nf = False
    radius = 1
    antiparticle = None
    is_photon = False

    def __init__(self, position, vector=(0, 0)):
        pg.sprite.Sprite.__init__(self)
        self.pos = pg.Vector2(position)
        self.vector = pg.Vector2(vector)
        if self.is_photon:
            self.vector = self.normalize_v() * c
        self.collide_vector = pg.Vector2()
        self.annihilated = False
        self.draw()
    
    def get_mass(self):
        return self.mass * 1.1**self.vector.length()

    def normalize_v(self):
        v = self.vector.copy()
        if self.vector.length() == 0:
            v = pg.Vector2.from_polar((1, random.randint(0, 359)))
        v.normalize_ip()
        return v

    def move(self, vector):
        sx, sy = screen.get_size()
        v = self.pos + vector
        if v.x < 0:
            v.x = max(-v.x, 1)
            self.vector.x = -self.vector.x
        if v.x > sx:
            v.x = min(-v.x + 2 * sx, sx - 1)
            self.vector.x = -self.vector.x
        if v.y < 0:
            v.y = max(-v.y, 1)
            self.vector.y = -self.vector.y
        if v.y > sy:
            v.y = min(v.y + 2 * sy, sy - 1)
            self.vector.y = -self.vector.y
        self.pos = v

    def update(self):
        self.move(self.calc_fixed_vector())
        self.vector *= 1-(1/(self.vector.length()+1))/50

    def draw(self):
        pg.draw.circle(screen, self.color, self.pos, self.radius)
        pg.draw.line(screen, "white", self.pos, self.pos + self.calc_fixed_vector())

    def calc_fixed_vector(self):
        self.vector += pg.Vector2.from_polar((.01, random.randint(0, 359)))
        #if self.vector.length() != 0:
        #    self.vector.clamp_magnitude_ip(c)
        return pg.Vector2.from_polar((((1 - 1.1**(-self.vector.as_polar()[0]))*c/1, self.vector.as_polar()[1])))

    def add_em_push(self, particle):
        angle = (particle.pos - self.pos).as_polar()[1]
        try:
            force = 0
            if self.mass != 0:
                force = (self.charge * particle.charge * k_e / -self.pos.distance_squared_to(particle.pos)) / self.get_mass()
        except ZeroDivisionError:
            force = 0
        if self.pos.distance_to(particle.pos) < 16:
            if self.charge * particle.charge:
                force = 0
            else:
                force = 0#0
        self.vector += pg.Vector2.from_polar((force, angle))

    def add_nf_pull(self, particle):
        if not (self.affected_by_nf and particle.affected_by_nf):
            return
        if self.pos.distance_to(particle.pos) > 50:
            return
        angle = (particle.pos - self.pos).as_polar()[1]
        try:
            force = 0
            if self.mass != 0:
                force = (k_e * 20 / self.pos.distance_squared_to(particle.pos)) / self.get_mass()
        except ZeroDivisionError:
            force = 0
        if self.pos.distance_to(particle.pos) < 16:
            force = -force / 10
        self.vector += pg.Vector2.from_polar((force, angle))

    def collide_calc(self, particle):
        self.collide_vector = pg.Vector2()
        d = self.pos.distance_to(particle.pos)
        di = self.radius + particle.radius
        if d < di:
            angle = (particle.pos - self.pos).as_polar()[1]
            self.collide_vector += pg.Vector2.from_polar((-(di-d)/2, angle))
        else:
            self.collide_vector += pg.Vector2(0, 0)

    def annihilate(self, anni_rad, particle):
        if self.antiparticle != type(particle):
            return
        d = self.pos.distance_to(particle.pos)
        di = self.radius + particle.radius
        if d < di:
            self.annihilated = True
            particle.annihilated = True
            anni_rad.add(Photon(self.pos.xy, self.normalize_v()))

    def collide(self):
        if self.collide_vector.xy != (0, 0):
            print(self.pos, self.collide_vector, end=" ")
            self.move(self.collide_vector)
            print(self.pos)

#TODO: NEED TO ANNIHILATE ELECTRON AND POSITRON

class Electron(Particle):
    charge = -1
    mass = 1
    color = pg.Color(25, 120, 255)
    affected_by_nf = False
    radius = 2
    antiparticle = None

class Proton(Particle):
    charge = 1
    mass = 1836.15267
    color = pg.Color(255, 0, 0)
    affected_by_nf = True
    radius = 4
    antiparticle = None

class Neutron(Particle):
    charge = 0
    mass = 1838.68366
    color = pg.Color(255, 255, 255)
    affected_by_nf = True
    radius = 4
    antiparticle = None

class Neutrino(Particle):
    charge = 0
    mass =  0.0000015
    color = pg.Color(5, 255, 50)
    affected_by_nf = False
    radius = 1
    antiparticle = None

class Positron(Particle):
    charge = 1
    mass = 1
    color = pg.Color(255, 120, 25)
    affected_by_nf = False
    radius = 2
    antiparticle = Electron
Electron.antiparticle = Positron

class Antineutrino(Particle):
    charge = 0
    mass =  0.0000015
    color = pg.Color(50, 255, 5)
    affected_by_nf = False
    radius = 1
    antiparticle = Neutrino
Neutrino.antiparticle = Antineutrino

class Photon(Particle):
    charge = 0
    mass =  0
    color = pg.Color(255, 255, 255)
    affected_by_nf = False
    radius = 1
    antiparticle = None
    is_photon = True
    # TODO: NEEDS TO MOVE REAL FAST

particles = set()
def create_particle(typ, position, vector=(0, 0)):
    particles.add(typ(position, vector))
for x in range(10):
    for y in range(10):
        create_particle(random.choice((
                Electron,
                Proton,
                Neutron,
                #Positron,
            )), (x*50, y*50),
        )#pg.Vector2.from_polar((1, random.randint(0, 359))))

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("black")

    # RENDER YOUR GAME HERE
    #i forgot how to draw a circle -l
    # i found it in the docs but youre already writing it lol -X
    #we should probably make a particle class -l
    # i dont remember how classes even work in python (pyoth -l) but yeah i agree -X
    #also i wonder if the call feature of code with me would be doable for you -l
    #hmm idk -X. I can audiorelay the call receiving sound to my phone but ill have to use the webcam mic which is scary cuz it can pick up the stuff others say around me -x
    #oh god lack of soft wrap -l i have now enabled soft wrap -l
    #its still not working on my end but IDGAF -X
    # lets do the class stuff like now -X lemme pull up the docs on that -l
    # meanwhile im reading wikipedia on how the fundamental force of electromangetism works -X
    #then i think i can start with the electromagnetic force, it should be fairly simple to implement -X
    #I think that QCD is gonna be a huge pain and we wont be able to simulate it properly but we can do a strange version of the strong force if needed -X
    # you do the class stuff, i do the force stuff. Plan? -X sounds like a plan worthy of athena -l
    # sounds like a plan worthy of plan -X lmfao -l
    #pygame.draw.circle(screen, "white", (100, 100), 20, 20)
    anni = set()
    for particle in particles:
        if particle.annihilated:
            anni.add(particle)
    particles.difference_update(anni)
    for particle in particles:
        if particle.is_photon:
            continue
        for particle2 in particles-{particle}:
            particle.add_em_push(particle2)
            particle.add_nf_pull(particle2)
    for particle in particles:
        particle.update()
    anni_rad = set()
    for particle in particles:
        for particle2 in particles-{particle}:
            particle.annihilate(anni_rad, particle2)
            particle.collide_calc(particle2)
    for particle in particles:
        pass#particle.collide()
    particles.update(anni_rad)
    for particle in particles:
        particle.draw()

    # flip() the display to put your work on screen
    pg.display.flip()

    clock.tick(60)  # limits FPS to 60

pg.quit()
