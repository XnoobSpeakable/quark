import pygame as pg
import physics.fields as fields
import physics.particles as particles
import physics.neat_particles as neat_particles


physics = {
    "f": fields,
    "p": particles,
    "n": neat_particles
}[input("type of physics? f, p, or n: ")]

# pygame setup
pg.init()
screen = pg.display.set_mode((1200, 800))
clock = pg.time.Clock()
running = True
physics.init(pg)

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
    physics.update()

    # flip() the display to put your work on screen
    pg.display.flip()

    clock.tick(60)  # limits FPS to 60

pg.quit()