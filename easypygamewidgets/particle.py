# particle.py
# by Phil Munzke
# https://github.com/PhilMunzke/easypygamewidgets
"""A single particle created and managed by a ParticleSprayer."""

from __future__ import annotations

import math
from collections.abc import Sequence
from typing import Any, Self, TYPE_CHECKING

import pygame

from easypygamewidgets import misc
from easypygamewidgets.assets.epw_types import color
from easypygamewidgets.masterWidgets import Widget

if TYPE_CHECKING: import easypygamewidgets

pygame.init()

_ADDITIVE_BLEND_MODES = (pygame.BLEND_ADD, pygame.BLEND_SUB, pygame.BLEND_RGB_ADD, pygame.BLEND_RGB_SUB, pygame.BLEND_RGBA_ADD, pygame.BLEND_RGBA_SUB)
_MAX_CACHED_SURFACES = 10_000
_surface_cache: dict[tuple, tuple[pygame.Surface | None, pygame.Surface]] = {}
_obstacle_cache: tuple[int, list[tuple[easypygamewidgets.Widget, pygame.Rect]]] = (-1, [])
_NON_COLLIDING_WIDGETS = ("ParticleSprayer", "Screen", "Tooltip")


class Particle:
    """A single particle spawned by a ParticleSprayer."""

    def __init__(self, sprayer: easypygamewidgets.ParticleSprayer, x: int | float, y: int | float,
                 color_schedule: list[color], texture_schedule: list[pygame.Surface | None],
                 speed_schedule: list[int | float], size_schedule: list[int | float],
                 rotation_schedule: list[int | float], gravity_schedule: list[int | float],
                 direction_schedule: list[int | float], alpha_schedule: list[int],
            avoid_mouse: bool, mouse_radius: int, physics: bool, bounce_restitution: int | float, bounce_damping: int | float,
            generation: int, blend_mode: int, data: Any
    ) -> None:
        """
        Initializes a Particle. Every *_schedule argument is a resolved per-frame list of values that was already chosen by the ParticleSprayer at
        spawn time so that a particle never changes during their life except for following its schedule.

        Args:
            sprayer (easypygamewidgets.ParticleSprayer): the ParticleSprayer that spawned this particle
            x (int | float): the starting x position
            y (int | float): the starting y position
            color_schedule (list[color]): the resolved color for every frame of the particle's life
            texture_schedule (list[pygame.Surface | None]): the resolved texture for every frame of the particle's life. If one frame is None the
                particle is instead drawn as a filled circle using the color_schedule instead.
            speed_schedule (list[int | float]): the resolved travel speed for every frame
            size_schedule (list[int | float]): the resolved size for every frame
            rotation_schedule (list[int | float]): the resolved rotation for every frame
            gravity_schedule (list[int | float]): the resolved downward speed for every frame
            direction_schedule (list[int | float]): the resolved travel direction for every frame in degree
            alpha_schedule (list[int]): the resolved opacity value for every frame
            avoid_mouse (bool): If True, the particle moves away from the mouse cursor
            mouse_radius: The size of the mouse that the particles will use to steer away from if 'particle_avoid_mouse' is True.
            physics (bool): If True, particles can bounce of other widgets
            bounce_restitution (int | float): the amount of speed kept after a bounce
            bounce_damping (int | float): how fast the velocity should go back to the schedule
            generation (int, optional): which split generation this particle belongs to. The original particle spawned directly by the sprayer is the
                first generation and each time a particle splits their children adopt their parents generation+1. Defaults to 1.
            data (Any, optional): arbitrary user data attached to the particle
            blend_mode (int, optional): the pygame special_flags value used when blitting the particle (for example pygame.BLEND_RGB_ADD for a glowing additive look).
                Defaults to 0 which is normal blending.
        """
        self._sprayer = sprayer
        self._x = x
        self._y = y
        self._velocity_x = 0
        self._velocity_y = 0
        self._bounce_x = 0
        self._bounce_y = 0
        self._color_schedule = [misc._normalize_color(step) for step in color_schedule]
        self._texture_schedule = texture_schedule
        self._speed_schedule = speed_schedule
        self._size_schedule = size_schedule
        self._rotation_schedule = rotation_schedule
        self._gravity_schedule = gravity_schedule
        self._direction_schedule = direction_schedule
        self._alpha_schedule = alpha_schedule
        self._avoid_mouse = avoid_mouse
        self._mouse_radius = mouse_radius
        self._physics = physics
        self._bounce_restitution = bounce_restitution
        self._bounce_damping = bounce_damping
        self._generation = generation
        self._data = data
        self._blend_mode = blend_mode
        self._frame = 0
        self._life_time = 0
        self._total_frames = len(self._color_schedule)
        self._alive = True
        self._color = self._color_schedule[0]
        self._texture = self._texture_schedule[0]
        self._speed = self._speed_schedule[0]
        self._size = self._size_schedule[0]
        self._rotation = self._rotation_schedule[0]
        self._gravity = self._gravity_schedule[0]
        self._direction = self._direction_schedule[0]
        self._opacity = self._alpha_schedule[0]

    @property
    def x(self):
        return self._x

    @x.setter
    def x(self, value):
        self._x = value

    @property
    def y(self):
        return self._y

    @y.setter
    def y(self, value):
        self._y = value

    @property
    def data(self):
        return self._data

    @data.setter
    def data(self, value):
        self._data = value

    @property
    def alive(self):
        return self._alive

    @alive.setter
    def alive(self, value):
        self._alive = value

    @property
    def frame(self):
        return self._frame

    @property
    def color(self):
        return self._color

    @property
    def texture(self):
        return self._texture

    @property
    def speed(self):
        return self._speed

    @property
    def size(self):
        return self._size

    @property
    def rotation(self):
        return self._rotation

    @property
    def gravity(self):
        return self._gravity

    @property
    def direction(self):
        return self._direction

    @property
    def generation(self):
        return self._generation

    @property
    def opacity(self):
        return self._opacity

    @property
    def blend_mode(self):
        return self._blend_mode

    @blend_mode.setter
    def blend_mode(self, value):
        self._blend_mode = value

    def _update(self, dt: float | int) -> bool:
        """
        Internally used to update the particle. That means moving and following their schedule.

        Args:
            dt (float): the amount of seconds since the last tick

        Returns:
            bool: True if the particle is still alive and False if it should be deleted.
        """
        if not self._alive: return False
        if self._frame >= self._total_frames:
            self._alive = False
            return False

        frame_index = self._frame
        self._color = self._color_schedule[frame_index]
        self._texture = self._texture_schedule[frame_index]
        self._speed = self._speed_schedule[frame_index]
        self._size = self._size_schedule[frame_index]
        self._rotation = self._rotation_schedule[frame_index]
        self._gravity = self._gravity_schedule[frame_index]
        self._direction = self._direction_schedule[frame_index]
        self._opacity = self._alpha_schedule[frame_index]
        direction_rad = math.radians(self._direction)
        self._velocity_x = math.cos(direction_rad)*self._speed
        self._velocity_y = math.sin(direction_rad)*self._speed+self._gravity

        if self._avoid_mouse:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            delta_x, delta_y = self._x-mouse_x, self._y-mouse_y
            distance = math.hypot(delta_x, delta_y)
            if 0 < distance < self._mouse_radius:
                push_strength = self._speed * (1 - distance / self._mouse_radius)
                self._velocity_x += (delta_x/distance)*push_strength
                self._velocity_y += (delta_y/distance)*push_strength

        base_x, base_y = self._velocity_x, self._velocity_y
        decay = max(0, 1 - self._bounce_damping * dt)
        self._bounce_x *= decay
        self._bounce_y *= decay
        move_x = (base_x + self._bounce_x) * dt
        move_y = (base_y + self._bounce_y) * dt
        if self._physics:
            self._move_with_collision(move_x, move_y, base_x, base_y)
        else:
            self._x += move_x
            self._y += move_y

        self._life_time += dt
        self._frame += 1
        return True

    def _move_with_collision(self, move_x: float | int, move_y: float | int, base_x: float | int, base_y: float | int) -> None:
        """
        Internally used to move the particle step by step so it bounces off the visible pixels of other widgets.

        Args:
            move_x (float): the horizontal distance to travel this tick
            move_y (float): the vertical distance to travel this tick
            base_x (float): the horizontal velocity from the schedule
            base_y (float): the vertical velocity from the schedule
        """
        distance = math.hypot(move_x, move_y)
        if distance == 0: return
        obstacles = _get_collidable_widgets()
        end_x, end_y = self._x + move_x, self._y + move_y
        left, right, top, bottom = min(self._x, end_x), max(self._x, end_x), min(self._y, end_y), max(self._y, end_y)
        if not any(left <= rect.right + 1 and right >= rect.left - 1 and top <= rect.bottom + 1 and bottom >= rect.top - 1 for _, rect in obstacles):
            self._x, self._y = end_x, end_y
            return
        steps = max(1, math.ceil(distance))
        step_x, step_y = move_x / steps, move_y / steps
        ignored = {id(self._sprayer)}
        in_wall = _find_solid_widget((self._x, self._y), obstacles, ignored) is not None
        for _ in range(steps):
            next_x, next_y = self._x + step_x, self._y + step_y
            if in_wall:
                self._x, self._y = next_x, next_y
                continue
            hit = _find_solid_widget((next_x, next_y), obstacles, ignored)
            if hit is None:
                self._x, self._y = next_x, next_y
                continue
            widget, rect = hit
            normal = _get_surface_normal(widget, rect, (next_x, next_y))
            if normal is None:
                incoming = pygame.math.Vector2(step_x, step_y)
                if incoming.length_squared() == 0: return
                normal = -incoming.normalize()
            total = pygame.math.Vector2(base_x + self._bounce_x, base_y + self._bounce_y)
            if total.dot(normal) < 0:
                reflected = (total - 2 * total.dot(normal) * normal) * self._bounce_restitution
                self._bounce_x = reflected.x - base_x
                self._bounce_y = reflected.y - base_y
            self._x += normal.x
            self._y += normal.y
            return

    def _get_draw_item(self) -> tuple[pygame.Surface, pygame.Rect, None, int] | None:
        """
        Internally used to get the cache if it's available.

        Returns:
            tuple[pygame.Surface, pygame.Rect, None, int]: the arguments for one entry of 'pygame.Surface.blits(…)'
            None: the particle is not visible or not cached yet
        """
        if not self._alive: return None
        cached = _get_particle_surface(self)
        if cached is None: return None
        return cached, cached.get_rect(center=(int(self._x), int(self._y))), None, self._blend_mode

    def split(self) -> list[Self]:
        """
        This splits the particle according to their split effect settings.

        Returns:
            list[Self]: the new spawned particles
            []: an empty list will be returned if splitting is disabled or the recursion limit that was set by the sprayer was reached
        """
        if not self._sprayer.particle_split_effect: return []
        if self._generation>=self._sprayer.particle_split_effect_recursion_amount+1: return []
        return self._sprayer._spawn_particles(self._x, self._y, split=True, generation=self._generation+1)


def _get_surface_normal(
        widget: Widget, rect: pygame.Rect, point: tuple[int | float, int | float],
        radii: Sequence[int | float] = (3, 7), samples: int = 12
) -> pygame.math.Vector2 | None:
    """
    Internally used to estimate the direction a widget's edge is facing. This will take samples around the given point and averages the direction it is looking at.

    Args:
        widget (Widget): the widget that was hit
        rect (pygame.Rect): the widget's offsetet rect
        point (tuple[int | float, int | float]): the position of the collision
        radii (Sequence[int | float], optional): the radii of the rings in pixels
        samples (int, optional): the amount of samples per ring

    Returns:
        pygame.math.Vector2: the normalized vector
        None: the given point is not near an edge
    """
    normal = pygame.math.Vector2()
    for radius in radii:
        for i in range(samples):
            offset = pygame.math.Vector2(radius, 0).rotate(360 * i / samples)
            if not misc._is_point_over_widget(widget, (point[0] + offset.x, point[1] + offset.y), rect, force_alpha=True): normal += offset
    if normal.length_squared() == 0: return None
    return normal.normalize()


def _get_collidable_widgets() -> list[tuple[easypygamewidgets.Widget, pygame.Rect]]:
    """
    Internally used to get every widget a particle can bounce off.

    Returns:
        list[tuple[Widget, pygame.Rect]]: all created widgets
    """
    global _obstacle_cache
    if _obstacle_cache[0] == misc._frame_id: return _obstacle_cache[1]
    obstacles = []
    for widget in misc._all_widgets:
        if isinstance(widget, tuple) or widget.__class__.__name__ in _NON_COLLIDING_WIDGETS: continue
        if not hasattr(widget, "rect"): continue
        if not getattr(widget, "_alive", True) or not getattr(widget, "_visible", True): continue
        if getattr(widget, "_opacity", 255) <= 0: continue
        screen = getattr(widget, "screen", None)
        if screen is not None and not getattr(screen, "_visible", True): continue
        obstacles.append((widget, widget.rect.move(misc._get_offset(widget))))
    _obstacle_cache = (misc._frame_id, obstacles)
    return obstacles


def _find_solid_widget(
        point: tuple[int | float, int | float], obstacles: list[tuple[easypygamewidgets.Widget, pygame.Rect]],
        ignored: set[int] | None = None
) -> tuple[easypygamewidgets.Widget, pygame.Rect] | None:
    """
    Internally used to find the first widget that has a visible pixel at a specific point.

    Args:
        point (tuple[int | float, int | float]): the position it should check
        obstacles (list[tuple[Widget, pygame.Rect]]): the widgets from '_get_collidable_widgets(…)'
        ignored (set[int] | None, optional): the ID of widgets it should skip

    Returns:
        tuple[Widget, pygame.Rect]: the widget and its rect
        None: no widget was hit
    """
    for widget, rect in obstacles:
        if ignored and id(widget) in ignored: continue
        if rect.collidepoint(point) and misc._is_point_over_widget(widget, point, rect, force_alpha=True): return widget, rect
    return None


def _get_particle_surface(particle: Particle) -> pygame.Surface | None:
    """
    Internally used to get the surface of a particle. Particles that look the same share one surface so it is only rendered once.

    Args:
        particle (Particle): the particle to get the surface for

    Returns:
        pygame.Surface: the surface
        None: the particle is invisible
    """
    texture = particle._texture
    size = max(int(particle._size), 1)
    opacity = particle._opacity if texture is not None else particle._opacity * particle._color[3] // 255
    opacity = min(255, ((opacity + 4) >> 3) << 3)
    if opacity <= 0: return None
    rotation = round(particle._rotation / 2) * 2 % 360 if texture is not None else 0
    color = tuple(particle._color[:3]) if texture is None else None
    additive = particle._blend_mode in _ADDITIVE_BLEND_MODES
    key = (id(texture), size, rotation, opacity, color, additive)
    cached = _surface_cache.get(key)
    if cached is not None: return cached[1]
    if len(_surface_cache) >= _MAX_CACHED_SURFACES: _surface_cache.clear()
    if texture is None:
        surface = pygame.Surface((size, size), pygame.SRCALPHA)
        if additive:
            draw_color = (color[0] * opacity // 255, color[1] * opacity // 255, color[2] * opacity // 255, 255)
        else:
            draw_color = (*color, opacity)
        pygame.draw.circle(surface, draw_color, (size // 2, size // 2), size // 2)
    else:
        surface = pygame.transform.smoothscale(texture, (size, size))
        if rotation: surface = pygame.transform.rotate(surface, rotation)
        if additive:
            surface = surface.premul_alpha()
            surface.fill((opacity, opacity, opacity, opacity), special_flags=pygame.BLEND_RGBA_MULT)
        else:
            surface.set_alpha(opacity)
    _surface_cache[key] = (texture, surface)
    return surface
