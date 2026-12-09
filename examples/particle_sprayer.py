# particle_sprayer.py
# by Phil Munzke
# https://github.com/PhilMunzke/easypygamewidgets

import pygame

import easypygamewidgets as epw

pygame.init()
window = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()
epw.link_pygame_window(window)

sprayer = epw.ParticleSprayer(
    spraying=True, repeated_spraying=True, particle_blend_mode=pygame.BLEND_ADD,
    particle_amount=4, particle_color=[(255, 255, 230), (255, 200, 70), (255, 90, 20), (80, 20, 10)], particle_speed=(120, 260),
    particle_duration=350, particle_size=[(20, 44), (6, 13.2)], particle_gravity=45, particle_direction=[(90, 60)],
    particle_physics=True, particle_avoid_mouse=True
).place(100, 200)

epw.Button(text="Particles can interact with widgets.", anchor_x="center", anchor_y="center").place(x=50, y=90, mode="%")

running = True
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running = False
        epw.handle_event(event)
    epw.handle_special_events()
    window.fill((12, 12, 20))
    epw.flip()
    clock.tick(60)
pygame.quit()