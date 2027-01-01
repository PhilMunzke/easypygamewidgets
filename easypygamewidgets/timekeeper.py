# timekeeper.py
# by Phil Munzke
# https://github.com/PhilMunzke/easypygamewidgets
"""A timekeeper (timer/stopwatch) widget for pygame."""

from __future__ import annotations

import math
import time
from typing import Any, cast, Self, TYPE_CHECKING, Unpack

import pygame

from easypygamewidgets import misc
from easypygamewidgets.assets import AttributeHints
from easypygamewidgets.assets.epw_types import color
from easypygamewidgets.assets.events import *
from easypygamewidgets.assets.theme import _style_dic as sd, _themed
from easypygamewidgets.masterWidgets import Animatable, Clonable, Deletable, Screenable, Tooltipable, Widget
from easypygamewidgets.text_renderer import _create_text_surface, _draw_text_transition
from .easing import ease_in_out_sine

if TYPE_CHECKING:
    import easypygamewidgets

pygame.init()

_TO_UPDATE = [f"_{attr}" for attr in [
    "pressed", "state", "is_hovered", "font", "alignment", "alignment_spacing", "hide_text", "hide_background",
    "hide_border", "width", "height", "auto_size", "min_width", "max_width", "min_height", "max_height",
    "border_thickness", "top_left_corner_radius", "top_right_corner_radius", "bottom_left_corner_radius",
    "bottom_right_corner_radius", "hours", "minutes", "is_negative", "show_hours",
    "show_minutes", "show_seconds", "show_milliseconds", "smart_hours", "smart_minutes", "type_order", "time_progress",

    "active_hover_background_color", "active_hover_border_color", "active_hover_text_color",
    "active_pressed_background_color", "active_pressed_border_color", "active_pressed_text_color",
    "active_unpressed_background_color", "active_unpressed_border_color", "active_unpressed_text_color",
    "disabled_hover_background_color", "disabled_hover_border_color", "disabled_hover_text_color",
    "disabled_unpressed_background_color", "disabled_unpressed_border_color", "disabled_unpressed_text_color"
]]

_TIME_ANIMATION_STYLES = ("none", "roll", "slide", "fade")
_TIME_ANIMATION_DEFAULTS: dict[str, Any] = {"duration": .3, "easing": ease_in_out_sine, "style": "roll"}


class Timekeeper(Widget, Tooltipable, Screenable, Deletable, Clonable, Animatable):
    """Initializes a timekeeper (timer/stopwatch) widget for pygame."""

    @_themed
    def __init__(self, screen: easypygamewidgets.Screen | None = None, auto_size: bool = True, width: int = 160,
                 height: int = 50, start_at: float | int = 60, end_at: float | int | None = None,
                 show_milliseconds: bool = sd["show_milliseconds"], show_seconds: bool = sd["show_seconds"],
                 show_minutes: bool = sd["show_minutes"], smart_minutes: bool = sd["smart_minutes"],
                 show_hours: bool = sd["show_hours"], smart_hours: bool = sd["smart_hours"],
                 time_animation: dict[str, Any] = sd["time_animation"],
                 state: str | None = None,
                 active_unpressed_text_color: color = sd["active_unpressed_text_color"],
                 disabled_unpressed_text_color: color = sd["disabled_unpressed_text_color"],
                 active_hover_text_color: color = sd["active_hover_text_color"],
                 disabled_hover_text_color: color = sd["disabled_hover_text_color"],
                 active_pressed_text_color: color = sd["active_pressed_text_color"],
                 active_unpressed_background_color: color = sd["active_unpressed_background_color"],
                 disabled_unpressed_background_color: color = sd["disabled_unpressed_background_color"],
                 active_hover_background_color: color = sd["active_hover_background_color"],
                 disabled_hover_background_color: color = sd["disabled_hover_background_color"],
                 active_pressed_background_color: color = sd["active_pressed_background_color"],
                 active_unpressed_border_color: color = sd["active_unpressed_border_color"],
                 disabled_unpressed_border_color: color = sd["disabled_unpressed_border_color"],
                 active_hover_border_color: color = sd["active_hover_border_color"],
                 disabled_hover_border_color: color = sd["disabled_hover_border_color"],
                 active_pressed_border_color: color = sd["active_pressed_border_color"],
                 border_thickness: int = sd["border_thickness"],
                 hide_text: bool = False,
                 hide_background: bool = False,
                 hide_border: bool = False,
                 active_hover_cursor: pygame.Cursor | int | None = sd["active_hover_cursor"],
                 disabled_hover_cursor: pygame.Cursor | int | None = sd["disabled_hover_cursor"],
                 active_pressed_cursor: pygame.Cursor | int | None = sd["active_pressed_cursor"],
                 font: pygame.font.Font | pygame.font.SysFont = sd["font"], alignment: str = "center",
                 alignment_spacing: int = sd["alignment_spacing"],
                 top_left_corner_radius: int = sd["top_left_corner_radius"],
                 top_right_corner_radius: int = sd["top_right_corner_radius"],
                 bottom_left_corner_radius: int = sd["bottom_left_corner_radius"],
                 bottom_right_corner_radius: int = sd["bottom_right_corner_radius"],
                 ticking: bool = False,
                 type_order: list[str] | tuple[str, ...] = sd["type_order"],
                 reversed_ticking: bool = False,
                 layer: int = sd["layer"],
                 tooltip: easypygamewidgets.Tooltip | None = None, min_width: int | None = sd["min_width"],
                 max_width: int | None = sd["max_width"], min_height: int | None = sd["min_height"],
                 max_height: int | None = sd["max_height"],
                 alpha_based_collision_system: bool = sd["alpha_based_collision_system"],
                 anchor_x: str = sd["anchor_x"], anchor_y: str = sd["anchor_y"],
                 visible: bool = sd["visible"], data: Any = None) -> None:
        """
        Initializes a Timekeeper widget.

        Args:
            screen: The Screen this timekeeper is attached to. If None, the timekeeper is created without a
                parent screen.
            auto_size: If True, width and height are computed from the rendered time instead of using
                the given width/height.
            width: Fixed timekeeper width in pixels. Ignored if auto_size is True.
            height: Fixed timekeeper height in pixels. Ignored if auto_size is True.
            start_at: The starting time in seconds.
            end_at: The time in seconds at which ticking should stop. None means endless.
            show_milliseconds: If milliseconds are included in the time.
            show_seconds: If seconds are included in the time.
            show_minutes: If minutes are included in the time.
            smart_minutes: If minutes are shown whenever they're not zero even if show_minutes is False.
            show_hours: If hours are included in the time.
            smart_hours: If hours are shown whenever they're non-zero, even if show_hours is False.
            time_animation (dict[str, Any]): Animation of the time changing. Keys: 'duration', 'easing' and 'style' (styles: 'none', 'roll', 'slide' and 'fade'). Milliseconds
                never animate.
            state: Initial state, 'enabled' or 'disabled'. (Default: 'enabled')
            active_unpressed_text_color: RGBA text color while enabled, not pressed, not hovered.
            disabled_unpressed_text_color: RGBA text color while disabled, not hovered.
            active_hover_text_color: RGBA text color while enabled and hovered.
            disabled_hover_text_color: RGBA text color while disabled and hovered.
            active_pressed_text_color: RGBA text color while enabled and pressed.
            active_unpressed_background_color: RGBA background color while enabled, not pressed, not hovered.
            disabled_unpressed_background_color: RGBA background color while disabled, not hovered.
            active_hover_background_color: RGBA background color while enabled and hovered.
            disabled_hover_background_color: RGBA background color while disabled and hovered.
            active_pressed_background_color: RGBA background color while enabled and pressed.
            active_unpressed_border_color: RGBA border color while enabled, not pressed, not hovered.
            disabled_unpressed_border_color: RGBA border color while disabled, not hovered.
            active_hover_border_color: RGBA border color while enabled and hovered.
            disabled_hover_border_color: RGBA border color while disabled and hovered.
            active_pressed_border_color: RGBA border color while enabled and pressed.
            border_thickness: Border width in pixels.
            hide_text: If True, the time is not rendered.
            hide_background: If True, the background fill is not rendered.
            hide_border: If True, the border is not rendered.
            active_hover_cursor: Custom cursor shown on hover while enabled.
            disabled_hover_cursor: Custom cursor shown on hover while disabled.
            active_pressed_cursor: Custom cursor shown while pressed.
            font: The pygame font used to render the time.
            alignment: Text alignment: 'left', 'right', 'center', or 'stretched'
            alignment_spacing: Horizontal padding reserved around the aligned time.
            top_left_corner_radius: Corner radius in pixels for the top-left corner.
            top_right_corner_radius: Corner radius in pixels for the top-right corner.
            bottom_left_corner_radius: Corner radius in pixels for the bottom-left corner.
            bottom_right_corner_radius: Corner radius in pixels for the bottom-right corner.
            ticking: If True, the timekeeper starts counting immediately.
            type_order: The order and separators used to display the time. Default: ('h', ':', 'm', ':', 's', '.', 'ms')
            reversed_ticking: If True, time counts down instead of up.
            layer: Draw order layer; higher values draw on top.
            tooltip: A Tooltip widget shown on hover, if given.
            min_width: Minimum width in pixels when auto_size is True.
            max_width: Maximum width in pixels when auto_size is True.
            min_height: Minimum height in pixels when auto_size is True.
            max_height: Maximum height in pixels when auto_size is True.
            alpha_based_collision_system: Use a pixel alpha test to check for collisions instead of math
                calculations.
            anchor_x: Horizontal anchor point: 'left', 'center', or 'right'.
            anchor_y: Vertical anchor point: 'top', 'center', or 'bottom'.
            visible: Initial visibility. Defaults to True.
            data: Arbitrary user data attached to the widget.

        Raises:
            ValueError: If a *_cursor argument is given but is not a pygame.Cursor or int or if time_animation has unknown keys or invalid values.
        """
        super().__init__()
        self._screen = None
        if screen:
            screen.add_widget(self)
            if state: self._state = state
        else:
            self._visible = visible
            if state: self._state = state
            else: self._state = "enabled"
        self._auto_size = auto_size
        self._width = width
        self._height = height
        if auto_size:
            if min_width: self._width = max(width, min_width)
            if max_width: self._width = min(width, max_width)
            if min_height: self._height = max(height, min_height)
            if max_height: self._height = min(height, max_height)
        self._start_at = start_at
        self._end_at = end_at
        self._show_milliseconds = show_milliseconds
        self._show_seconds = show_seconds
        self._show_minutes = show_minutes
        self._smart_minutes = smart_minutes
        self._show_hours = show_hours
        self._smart_hours = smart_hours
        time_animation_options = {**_TIME_ANIMATION_DEFAULTS, **(time_animation or {})}
        unknown = set(time_animation_options)-set(_TIME_ANIMATION_DEFAULTS)
        if unknown: raise ValueError(f"got unknown time_animation keys {unknown}\nexpected: {_TIME_ANIMATION_DEFAULTS}")
        if time_animation_options["duration"] <= 0:
            raise ValueError(f"got {time_animation_options['duration']} for time_animation['duration']\nexpected a positive number of seconds")
        if not callable(time_animation_options["easing"]):
            raise ValueError(f"got {time_animation_options['easing']} for time_animation['easing']\nexpected a function that takes a float from 0 to 1")
        if time_animation_options["style"] not in _TIME_ANIMATION_STYLES:
            raise ValueError(f"got {time_animation_options['style']} for time_animation['style']\nexpected one of: {_TIME_ANIMATION_STYLES}")
        self._time_animation_style = time_animation_options["style"]
        self._time_animation_duration = time_animation_options["duration"]
        self._time_animation_easing = time_animation_options["easing"]
        self._active_unpressed_text_color = misc._normalize_color(active_unpressed_text_color)
        self._disabled_unpressed_text_color = misc._normalize_color(disabled_unpressed_text_color)
        self._active_hover_text_color = misc._normalize_color(active_hover_text_color)
        self._disabled_hover_text_color = misc._normalize_color(disabled_hover_text_color)
        self._active_pressed_text_color = misc._normalize_color(active_pressed_text_color)
        self._active_unpressed_background_color = misc._normalize_color(active_unpressed_background_color)
        self._disabled_unpressed_background_color = misc._normalize_color(disabled_unpressed_background_color)
        self._active_hover_background_color = misc._normalize_color(active_hover_background_color)
        self._disabled_hover_background_color = misc._normalize_color(disabled_hover_background_color)
        self._active_pressed_background_color = misc._normalize_color(active_pressed_background_color)
        self._active_unpressed_border_color = misc._normalize_color(active_unpressed_border_color)
        self._disabled_unpressed_border_color = misc._normalize_color(disabled_unpressed_border_color)
        self._active_hover_border_color = misc._normalize_color(active_hover_border_color)
        self._disabled_hover_border_color = misc._normalize_color(disabled_hover_border_color)
        self._active_pressed_border_color = misc._normalize_color(active_pressed_border_color)
        self._border_thickness = border_thickness
        self._hide_text = hide_text
        self._hide_background = hide_background
        self._hide_border = hide_border
        cursor_input = {
            "active_hover": active_hover_cursor,
            "disabled_hover": disabled_hover_cursor,
            "active_pressed": active_pressed_cursor
        }
        self._cursors = {}
        for name, cursor in cursor_input.items():
            if isinstance(cursor, (pygame.cursors.Cursor, int)): self._cursors[name] = cursor
            else:
                if cursor is not None:
                    raise ValueError(f"got {cursor} for {name}_cursor, expected pygame.cursors.Cursor or int")
                self._cursors[name] = None
        self._font = font
        self._alignment = alignment
        self._alignment_spacing = alignment_spacing
        self._top_left_corner_radius = top_left_corner_radius
        self._top_right_corner_radius = top_right_corner_radius
        self._bottom_left_corner_radius = bottom_left_corner_radius
        self._bottom_right_corner_radius = bottom_right_corner_radius
        self._ticking = ticking
        self._type_order = type_order
        self._reversed_ticking = reversed_ticking
        self._layer = layer
        self.tooltip = tooltip
        if tooltip:
            tooltip.configure(layer=self._layer+1)
            if not tooltip.style:
                tooltip.configure(
                    active_unpressed_text_color=self._active_unpressed_text_color,
                    active_unpressed_background_color=self._active_unpressed_background_color,
                    active_unpressed_border_color=self._active_unpressed_border_color
                )
        self._min_width = min_width
        self._max_width = max_width
        self._min_height = min_height
        self._max_height = max_height
        self._alpha_based_collision_system = alpha_based_collision_system
        self._anchor_x = anchor_x
        self._anchor_y = anchor_y
        self._data = data
        self._x = 0
        self._y = 0
        self._alive = True
        self._pressed = False
        self._rect = pygame.Rect(self._x, self._y, self._width, self._height)
        self._original_cursor = None
        self._last_updated = None
        self._is_negative = False
        self._bindings = {}
        self._time_progress = 1
        self._previous_text = None
        self._dialog = None
        self._is_hovered = False
        self._last_visual_state = None
        self._needs_redraw = True
        self._needs_transform = True
        self._original_surface = pygame.Surface((1, 1))
        self._cached_surface = None

        self._milliseconds = None
        self._seconds = None
        self._minutes = None
        self._hours = None
        _split_to_values(self, start_at)

        misc._add_widget(self)

    @property
    def auto_size(self):
        return self._auto_size

    @auto_size.setter
    def auto_size(self, value):
        self._auto_size = value

    @property
    def start_at(self):
        return self._start_at

    @start_at.setter
    def start_at(self, value):
        self._start_at = value

    @property
    def end_at(self):
        return self._end_at

    @end_at.setter
    def end_at(self, value):
        self._end_at = value

    @property
    def show_milliseconds(self):
        return self._show_milliseconds

    @show_milliseconds.setter
    def show_milliseconds(self, value):
        self._show_milliseconds = value

    @property
    def show_seconds(self):
        return self._show_seconds

    @show_seconds.setter
    def show_seconds(self, value):
        self._show_seconds = value

    @property
    def show_minutes(self):
        return self._show_minutes

    @show_minutes.setter
    def show_minutes(self, value):
        self._show_minutes = value

    @property
    def smart_minutes(self):
        return self._smart_minutes

    @smart_minutes.setter
    def smart_minutes(self, value):
        self._smart_minutes = value

    @property
    def show_hours(self):
        return self._show_hours

    @show_hours.setter
    def show_hours(self, value):
        self._show_hours = value

    @property
    def smart_hours(self):
        return self._smart_hours

    @smart_hours.setter
    def smart_hours(self, value):
        self._smart_hours = value

    @property
    def time_animation_style(self):
        return self._time_animation_style

    @time_animation_style.setter
    def time_animation_style(self, value):
        self._time_animation_style = value

    @property
    def time_animation_duration(self):
        return self.time_animation_duration

    @time_animation_duration.setter
    def time_animation_duration(self, value):
        self._time_animation_duration = value

    @property
    def time_animation_easing(self):
        return self._time_animation_easing

    @time_animation_easing.setter
    def time_animation_easing(self, value):
        self._time_animation_easing = value

    @property
    def active_unpressed_text_color(self):
        return self._active_unpressed_text_color

    @active_unpressed_text_color.setter
    def active_unpressed_text_color(self, value):
        self._active_unpressed_text_color = misc._normalize_color(value)

    @property
    def disabled_unpressed_text_color(self):
        return self._disabled_unpressed_text_color

    @disabled_unpressed_text_color.setter
    def disabled_unpressed_text_color(self, value):
        self._disabled_unpressed_text_color = misc._normalize_color(value)

    @property
    def active_hover_text_color(self):
        return self._active_hover_text_color

    @active_hover_text_color.setter
    def active_hover_text_color(self, value):
        self._active_hover_text_color = misc._normalize_color(value)

    @property
    def disabled_hover_text_color(self):
        return self._disabled_hover_text_color

    @disabled_hover_text_color.setter
    def disabled_hover_text_color(self, value):
        self._disabled_hover_text_color = misc._normalize_color(value)

    @property
    def active_pressed_text_color(self):
        return self._active_pressed_text_color

    @active_pressed_text_color.setter
    def active_pressed_text_color(self, value):
        self._active_pressed_text_color = misc._normalize_color(value)

    @property
    def active_unpressed_background_color(self):
        return self._active_unpressed_background_color

    @active_unpressed_background_color.setter
    def active_unpressed_background_color(self, value):
        self._active_unpressed_background_color = misc._normalize_color(value)

    @property
    def disabled_unpressed_background_color(self):
        return self._disabled_unpressed_background_color

    @disabled_unpressed_background_color.setter
    def disabled_unpressed_background_color(self, value):
        self._disabled_unpressed_background_color = misc._normalize_color(value)

    @property
    def active_hover_background_color(self):
        return self._active_hover_background_color

    @active_hover_background_color.setter
    def active_hover_background_color(self, value):
        self._active_hover_background_color = misc._normalize_color(value)

    @property
    def disabled_hover_background_color(self):
        return self._disabled_hover_background_color

    @disabled_hover_background_color.setter
    def disabled_hover_background_color(self, value):
        self._disabled_hover_background_color = misc._normalize_color(value)

    @property
    def active_pressed_background_color(self):
        return self._active_pressed_background_color

    @active_pressed_background_color.setter
    def active_pressed_background_color(self, value):
        self._active_pressed_background_color = misc._normalize_color(value)

    @property
    def active_unpressed_border_color(self):
        return self._active_unpressed_border_color

    @active_unpressed_border_color.setter
    def active_unpressed_border_color(self, value):
        self._active_unpressed_border_color = misc._normalize_color(value)

    @property
    def disabled_unpressed_border_color(self):
        return self._disabled_unpressed_border_color

    @disabled_unpressed_border_color.setter
    def disabled_unpressed_border_color(self, value):
        self._disabled_unpressed_border_color = misc._normalize_color(value)

    @property
    def active_hover_border_color(self):
        return self._active_hover_border_color

    @active_hover_border_color.setter
    def active_hover_border_color(self, value):
        self._active_hover_border_color = misc._normalize_color(value)

    @property
    def disabled_hover_border_color(self):
        return self._disabled_hover_border_color

    @disabled_hover_border_color.setter
    def disabled_hover_border_color(self, value):
        self._disabled_hover_border_color = misc._normalize_color(value)

    @property
    def active_pressed_border_color(self):
        return self._active_pressed_border_color

    @active_pressed_border_color.setter
    def active_pressed_border_color(self, value):
        self._active_pressed_border_color = misc._normalize_color(value)

    @property
    def border_thickness(self):
        return self._border_thickness

    @border_thickness.setter
    def border_thickness(self, value):
        self._border_thickness = value

    @property
    def hide_text(self):
        return self._hide_text

    @hide_text.setter
    def hide_text(self, value):
        self._hide_text = value

    @property
    def hide_background(self):
        return self._hide_background

    @hide_background.setter
    def hide_background(self, value):
        self._hide_background = value

    @property
    def hide_border(self):
        return self._hide_border

    @hide_border.setter
    def hide_border(self, value):
        self._hide_border = value

    @property
    def font(self):
        return self._font

    @font.setter
    def font(self, value):
        self._font = value

    @property
    def alignment(self):
        return self._alignment

    @alignment.setter
    def alignment(self, value):
        self._alignment = value

    @property
    def alignment_spacing(self):
        return self._alignment_spacing

    @alignment_spacing.setter
    def alignment_spacing(self, value):
        self._alignment_spacing = value

    @property
    def top_left_corner_radius(self):
        return self._top_left_corner_radius

    @top_left_corner_radius.setter
    def top_left_corner_radius(self, value):
        self._top_left_corner_radius = value

    @property
    def top_right_corner_radius(self):
        return self._top_right_corner_radius

    @top_right_corner_radius.setter
    def top_right_corner_radius(self, value):
        self._top_right_corner_radius = value

    @property
    def bottom_left_corner_radius(self):
        return self._bottom_left_corner_radius

    @bottom_left_corner_radius.setter
    def bottom_left_corner_radius(self, value):
        self._bottom_left_corner_radius = value

    @property
    def bottom_right_corner_radius(self):
        return self._bottom_right_corner_radius

    @bottom_right_corner_radius.setter
    def bottom_right_corner_radius(self, value):
        self._bottom_right_corner_radius = value

    @property
    def ticking(self):
        return self._ticking

    @ticking.setter
    def ticking(self, value):
        self._ticking = value

    @property
    def type_order(self):
        return self._type_order

    @type_order.setter
    def type_order(self, value):
        self._type_order = value

    @property
    def reversed_ticking(self):
        return self._reversed_ticking

    @reversed_ticking.setter
    def reversed_ticking(self, value):
        self._reversed_ticking = value

    @property
    def layer(self):
        return self._layer

    @layer.setter
    def layer(self, value):
        self._layer = value
        if self._tooltip:
            self._tooltip.configure(layer=self._layer+1)
        misc._resort_layers()

    @property
    def tooltip(self):
        return self._tooltip

    @tooltip.setter
    def tooltip(self, value):
        self._tooltip = value
        if value is not None: self.set_tooltip(value)

    @property
    def min_width(self):
        return self._min_width

    @min_width.setter
    def min_width(self, value):
        self._min_width = value

    @property
    def max_width(self):
        return self._max_width

    @max_width.setter
    def max_width(self, value):
        self._max_width = value

    @property
    def min_height(self):
        return self._min_height

    @min_height.setter
    def min_height(self, value):
        self._min_height = value

    @property
    def max_height(self):
        return self._max_height

    @max_height.setter
    def max_height(self, value):
        self._max_height = value

    @property
    def alpha_based_collision_system(self):
        return self._alpha_based_collision_system

    @alpha_based_collision_system.setter
    def alpha_based_collision_system(self, value):
        self._alpha_based_collision_system = value

    @property
    def anchor_x(self):
        return self._anchor_x

    @anchor_x.setter
    def anchor_x(self, value):
        self._anchor_x = value

    @property
    def anchor_y(self):
        return self._anchor_y

    @anchor_y.setter
    def anchor_y(self, value):
        self._anchor_y = value

    @property
    def data(self):
        return self._data

    @data.setter
    def data(self, value):
        self._data = value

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
    def alive(self):
        return self._alive

    @alive.setter
    def alive(self, value):
        self._alive = value

    @property
    def pressed(self):
        return self._pressed

    @pressed.setter
    def pressed(self, value):
        self._pressed = value

    @property
    def rect(self):
        return self._rect

    @rect.setter
    def rect(self, value):
        self._rect = value

    @property
    def original_cursor(self):
        return self._original_cursor

    @original_cursor.setter
    def original_cursor(self, value):
        self._original_cursor = value

    @property
    def last_updated(self):
        return self._last_updated

    @last_updated.setter
    def last_updated(self, value):
        self._last_updated = value

    @property
    def is_negative(self):
        return self._is_negative

    @is_negative.setter
    def is_negative(self, value):
        self._is_negative = value

    @property
    def milliseconds(self):
        return self._milliseconds

    @milliseconds.setter
    def milliseconds(self, value):
        self._milliseconds = value

    @property
    def seconds(self):
        return self._seconds

    @seconds.setter
    def seconds(self, value):
        self._seconds = value

    @property
    def minutes(self):
        return self._minutes

    @minutes.setter
    def minutes(self, value):
        self._minutes = value

    @property
    def hours(self):
        return self._hours

    @hours.setter
    def hours(self, value):
        self._hours = value

    @property
    def time_progress(self):
        return self._time_progress

    @time_progress.setter
    def time_progress(self, value):
        self._time_progress = max(min(value, 1), 0)

    @property
    def previous_text(self):
        return self._previous_text

    @previous_text.setter
    def previous_text(self, value):
        self._previous_text = value

    @property
    def dialog(self):
        return self._dialog

    @dialog.setter
    def dialog(self, value):
        self._dialog = value

    @property
    def is_hovered(self):
        return self._is_hovered

    @is_hovered.setter
    def is_hovered(self, value):
        self._is_hovered = value

    @property
    def last_visual_state(self):
        return self._last_visual_state

    @last_visual_state.setter
    def last_visual_state(self, value):
        self._last_visual_state = value

    @property
    def needs_redraw(self):
        return self._needs_redraw

    @needs_redraw.setter
    def needs_redraw(self, value):
        self._needs_redraw = value

    @property
    def cached_surface(self):
        return self._cached_surface

    @cached_surface.setter
    def cached_surface(self, value):
        self._cached_surface = value

    @property
    def needs_transform(self):
        return self._needs_transform

    @needs_transform.setter
    def needs_transform(self, value):
        self._needs_transform = value

    @property
    def original_surface(self):
        return self._original_surface

    @original_surface.setter
    def original_surface(self, value):
        self._original_surface = value

    @property
    def scale(self):
        return self._scale

    @scale.setter
    def scale(self, value):
        self._scale = value
        self._needs_transform = True

    @property
    def rotation(self):
        return self._rotation

    @rotation.setter
    def rotation(self, value):
        self._rotation = value
        self._needs_transform = True

    @property
    def offset_x(self):
        return self._offset_x

    @offset_x.setter
    def offset_x(self, value):
        self._offset_x = value

    @property
    def offset_y(self):
        return self._offset_y

    @offset_y.setter
    def offset_y(self, value):
        self._offset_y = value

    def configure(self, **kwargs: Unpack[AttributeHints.TimekeeperConfig]) -> Self:
        """
        Updates one or more of the timekeeper's attributes.

        Args:
            **kwargs: Timekeeper attributes to update as defined in TypeHints.TimekeeperConfig

        Returns:
            Self (Self): This timekeeper instance to allow method chaining.
        """
        for key, value in kwargs.items():
            setattr(self, key, value)
        self._needs_redraw = True
        _update_size(self)
        if any(
                k in kwargs for k in
                (
                        'auto_size', 'x', 'y', 'width', 'height', 'min_width', 'max_width', 'min_height', 'max_height',
                        'anchor_x', 'anchor_y', 'milliseconds', 'seconds', 'minutes', 'hours', 'smart_minutes',
                        'smart_hours', 'show_milliseconds', 'show_seconds', 'show_minutes', 'show_hours'
                )
        ):
            if self._auto_size:
                if self._min_width: self._width = max(self._width, self._min_width)
                if self._max_width: self._width = min(self._width, self._max_width)
                if self._min_height: self._height = max(self._height, self._min_height)
                if self._max_height: self._height = min(self._height, self._max_height)
            self._rect = pygame.Rect(self._x, self._y, self._width, self._height)
        if 'screen' in kwargs:
            self.set_screen(kwargs["screen"])
        if 'layer' in kwargs:
            misc._resort_layers()
        return self

    def config(self, **kwargs: Unpack[AttributeHints.TimekeeperConfig]) -> Self:
        """
        Updates one or more of the timekeeper's attributes.

        Args:
            **kwargs: Timekeeper attributes to update as defined in TypeHints.TimekeeperConfig

        Returns:
            Self (Self): This timekeeper instance to allow method chaining.
        """
        return self.configure(**kwargs)

    def get_display_text(self, include_milliseconds: bool = True) -> str:
        """
        Returns the currently formatted time according to type_order, show_* and smart_* settings.

        Args:
            include_milliseconds: If False, milliseconds are removed even if 'show_milliseconds' is True.

        Returns:
            str: The formatted display text.
        """
        values = {
            "ms": self._milliseconds if (self._show_milliseconds and include_milliseconds) else None,
            "s": self._seconds if self._show_seconds else None,
            "m": self._minutes if (self._show_minutes or (self._smart_minutes and self._minutes!=0) or (self._smart_minutes and self._hours!=0)) else None,
            "h": self._hours if (self._show_hours or (self._smart_hours and self._hours!=0)) else None
        }
        parts = []
        pending_sep = None
        for token in self._type_order:
            if token in values:
                value = values[token]
                if value is not None and isinstance(value, (int, float)):
                    if pending_sep and parts: parts.append(pending_sep)
                    if token=="ms":
                        ms_int = int(round(value, 4)*100)%100
                        parts.append(f"{ms_int:02}")
                    else:
                        parts.append(f"{value:02}")
                    pending_sep = None
            else: pending_sep = token
        display_str = "".join(parts)
        if self._is_negative:
            display_str = "-"+display_str
        return display_str

    def set(self, milliseconds: int = 0, seconds: int = 0, minutes: int = 0, hours: int = 0) -> Self:
        """
        Sets the timekeeper's current time.

        Args:
            milliseconds (int): Amount of milliseconds of the new time.
            seconds (int): Amount of seconds of the new time.
            minutes (int): Amount of minutes of the new time.
            hours (int): Amount of hours of the new time.

        Returns:
            Self (Self): This timekeeper instance to allow method chaining.
        """
        _split_to_values(self, hours*3600+minutes*60+seconds+milliseconds/1000)
        return self

    def stop(self) -> Self:
        """
        Stops the timekeeper from ticking.

        Returns:
            Self (Self): This timekeeper instance to allow method chaining.
        """
        self._ticking = False
        self._last_updated = None
        return self

    def resume(self) -> Self:
        """
        Resumes ticking from the current time.

        Returns:
            Self (Self): This timekeeper instance to allow method chaining.
        """
        self._ticking = True
        self._last_updated = None
        return self

    def start(self) -> Self:
        """
        Starts the timekeeper ticking from the current time.

        Returns:
            Self (Self): This timekeeper instance to allow method chaining.
        """
        self._ticking = True
        self._last_updated = None
        return self

    def reset(self) -> Self:
        """
        Resets the timekeeper's time back to start_at. This function will not change the ticking state.

        Returns:
            Self (Self): This timekeeper instance to allow method chaining.
        """
        _split_to_values(self, self._start_at)
        self._last_updated = None
        return self

    def add(self, amount: int) -> Self:
        """
        Adds an amount of seconds to the timekeeper's current time.

        Args:
            amount: The number of seconds to add.

        Returns:
            Self (Self): This timekeeper instance to allow method chaining.
        """
        sign = -1 if self._is_negative else 1
        curr = ((self._hours*3600)+(self._minutes*60)+self._seconds+self._milliseconds)*sign
        curr += amount
        _split_to_values(self, curr)
        return self

    def subtract(self, amount: int) -> Self:
        """
        Subtracts an amount of seconds from the timekeeper's current time.

        Args:
            amount: The number of seconds to subtract.

        Returns:
            Self (Self): This timekeeper instance to allow method chaining.
        """
        sign = -1 if self._is_negative else 1
        curr = ((self._hours*3600)+(self._minutes*60)+self._seconds+self._milliseconds)*sign
        curr -= amount
        _split_to_values(self, curr)
        return self

    def _get_to_update_list(self) -> list[str]:
        """Internally used to get the list of variables to update with the least amount of useless cache
        calculations."""
        to_update = _TO_UPDATE.copy()
        if self.show_milliseconds: to_update.append("_milliseconds")
        if self.show_seconds: to_update.append("_seconds")
        return to_update

    def _draw(self, surface: pygame.Surface) -> None:
        """
        Internally used to draw the timekeeper.

        Args:
            surface (pygame.Surface): The surface to draw the timekeeper on.
        """
        if not self._alive or not self._visible: return
        mouse_pos = pygame.mouse.get_pos()
        is_hovering = misc._is_point_over_widget(self, mouse_pos)

        current_visual_state = misc._get_vars(self, self._get_to_update_list())
        if self._needs_redraw or self._last_visual_state!=current_visual_state:
            _render_timekeeper_surface(self, is_hovering)

        if self._needs_transform: self._apply_transform()
        draw_rect = self._rect.move(misc._get_offset(self))
        surface.blit(self._cached_surface, draw_rect)

        if is_hovering:
            if self._state=="enabled":
                if self._pressed:
                    cursor_key = "active_pressed"
                else:
                    cursor_key = "active_hover"
            else:
                cursor_key = "disabled_hover"
            target_cursor = self._cursors.get(cursor_key)
            if target_cursor:
                current_cursor = pygame.mouse.get_cursor()
                if current_cursor!=target_cursor:
                    if self._original_cursor is None:
                        self._original_cursor = current_cursor
                    pygame.mouse.set_cursor(target_cursor)
        else:
            if self._original_cursor:
                pygame.mouse.set_cursor(self._original_cursor)
                self._original_cursor = None

        if is_hovering and not self._is_hovered:
            self._is_hovered = True
            self.trigger_event(MOUSE_IN)
            if self._tooltip:
                self._tooltip.show()
        elif is_hovering and self._is_hovered:
            self._is_hovered = True
            self.trigger_event(HOVER)
        elif not is_hovering and self._is_hovered:
            self._is_hovered = False
            self.trigger_event(MOUSE_OUT)
            if self._tooltip:
                self._tooltip.hide()

    def _react(self, event: pygame.Event | None = None) -> None:
        """
        Internally used to react to events.

        Args:
            event (pygame.Event, optional): The event to react to.
        """
        if self._state!="enabled" or not self._visible:
            self._pressed = False
            return
        is_inside = misc._is_point_over_widget(self, pygame.mouse.get_pos())
        if event:
            if event.type==pygame.MOUSEBUTTONDOWN and event.button==1 and is_inside:
                self._pressed = True
                self.trigger_event(PRESS)
            elif event.type==pygame.MOUSEBUTTONUP and event.button==1 and self._pressed:
                self._pressed = False
                self.trigger_event(RELEASE)
            elif event.type==pygame.KEYDOWN:
                misc._trigger_key_bindings(self, event)
        else:
            if self._ticking:
                now = time.time()
                if not self._last_updated:
                    self._last_updated = now
                dt = now-self._last_updated
                self._last_updated = now
                sign = -1 if self._is_negative else 1
                curr = ((self._hours*3600)+(
                        self._minutes*60)+self._seconds+self._milliseconds)*sign
                change = -dt if self._reversed_ticking else dt
                next_value = curr+change
                if self._end_at is not None:
                    reached_limit = False
                    if not self._reversed_ticking and next_value >= self._end_at:
                        reached_limit = True
                    elif self._reversed_ticking and next_value <= self._end_at:
                        reached_limit = True
                    if reached_limit:
                        _split_to_values(self, self._end_at)
                        self.stop()
                        self.trigger_event(FINISHED)
                        return
                _split_to_values(self, next_value)


def _render_timekeeper_surface(timekeeper: Timekeeper, is_hovering: bool) -> None:
    """
    Internally used to draw the timekeeper surface once and cache it.

    Args:
        timekeeper (Timekeeper): the widget to render the surface for
        is_hovering (bool): whether the mouse is hovering over the widget
    """
    if timekeeper.state=="enabled":
        if timekeeper.pressed and is_hovering:
            text_color = timekeeper.active_pressed_text_color
            bg_color = timekeeper.active_pressed_background_color
            brd_color = timekeeper.active_pressed_border_color
        elif is_hovering:
            text_color = timekeeper.active_hover_text_color
            bg_color = timekeeper.active_hover_background_color
            brd_color = timekeeper.active_hover_border_color
        else:
            text_color = timekeeper.active_unpressed_text_color
            bg_color = timekeeper.active_unpressed_background_color
            brd_color = timekeeper.active_unpressed_border_color
    else:
        if is_hovering:
            text_color = timekeeper.disabled_hover_text_color
            bg_color = timekeeper.disabled_hover_background_color
            brd_color = timekeeper.disabled_hover_border_color
        else:
            text_color = timekeeper.disabled_unpressed_text_color
            bg_color = timekeeper.disabled_unpressed_background_color
            brd_color = timekeeper.disabled_unpressed_border_color

    display_text = timekeeper.get_display_text()
    cached = pygame.Surface((timekeeper._width, timekeeper._height), pygame.SRCALPHA)
    draw_rect = pygame.Rect(0, 0, timekeeper._width, timekeeper._height)
    if not timekeeper.hide_background:
        pygame.draw.rect(
            cached, bg_color, draw_rect,
            border_top_left_radius=timekeeper.top_left_corner_radius,
            border_top_right_radius=timekeeper.top_right_corner_radius,
            border_bottom_left_radius=timekeeper.bottom_left_corner_radius,
            border_bottom_right_radius=timekeeper.bottom_right_corner_radius
        )
    if not timekeeper.hide_border and timekeeper.border_thickness > 0:
        pygame.draw.rect(
            cached, brd_color, draw_rect, width=timekeeper.border_thickness,
            border_top_left_radius=timekeeper.top_left_corner_radius,
            border_top_right_radius=timekeeper.top_right_corner_radius,
            border_bottom_left_radius=timekeeper.bottom_left_corner_radius,
            border_bottom_right_radius=timekeeper.bottom_right_corner_radius
        )
    old_clip = cached.get_clip()
    clip_rect = draw_rect.inflate(-4, -4)
    cached.set_clip(clip_rect)
    if timekeeper.time_progress < 1 and timekeeper._previous_text is not None and not timekeeper.hide_text:
        animated_text = timekeeper.get_display_text(False)
        static_tail = len(display_text)-len(animated_text) if display_text.startswith(animated_text) else 0
        _draw_text_transition(surface=cached, font=timekeeper.font, old_text=timekeeper._previous_text, new_text=display_text, progress=timekeeper._time_progress,
                              style=timekeeper._time_animation_style, text_color=text_color, rect=draw_rect, alignment=timekeeper.alignment, spacing=timekeeper.alignment_spacing,
                              static_tail=static_tail)
    elif not timekeeper.hide_text:
        text_alignment = "center" if timekeeper.alignment=="stretched" and timekeeper.auto_size else timekeeper.alignment
        text_surf = _create_text_surface(text=display_text, font=timekeeper.font, text_color=text_color, alignment=text_alignment, alignment_spacing=timekeeper.alignment_spacing,
                                         size=(draw_rect.width, draw_rect.height))
        cached.blit(text_surf, draw_rect.topleft)
    cached.set_clip(old_clip)
    timekeeper.original_surface = cached
    timekeeper._last_visual_state = misc._get_vars(timekeeper, timekeeper._get_to_update_list())
    timekeeper._needs_redraw = False
    timekeeper._needs_transform = True


def _update_size(timekeeper: Timekeeper) -> None:
    """
    Internally used to recompute the timekeeper's width and height from its time when auto_size is enabled.

    Args:
        timekeeper (Timekeeper): The timekeeper to resize.
    """
    if timekeeper.auto_size:
        display_text = timekeeper.get_display_text()
        text_w, text_h = timekeeper.font.size(display_text)
        extra_w = text_w+(timekeeper.alignment_spacing*2)
        timekeeper._width = (extra_w+39)//40*40
        timekeeper._height = (text_h+39)//40*40
        if timekeeper.min_width: timekeeper._width = max(timekeeper._width, cast(int, timekeeper.min_width))
        if timekeeper.max_width: timekeeper._width = min(timekeeper._width, cast(int, timekeeper.max_width))
        if timekeeper.min_height: timekeeper._height = max(timekeeper._height, cast(int, timekeeper.min_height))
        if timekeeper.max_height: timekeeper._height = min(timekeeper._height, cast(int, timekeeper.max_height))
        timekeeper.rect = pygame.Rect(timekeeper.x, timekeeper.y, timekeeper.width, timekeeper.height)


def _split_to_values(timekeeper: Timekeeper, total_seconds: float) -> None:
    """
    Internally used to split a total number of seconds into hours/minutes/seconds/milliseconds and store them on the timekeeper, updating its size, triggering the '<TICKING>'
    event and starting the time animation if the display text changed.

    Args:
        timekeeper (Timekeeper): The timekeeper to update.
        total_seconds (float): The total time in seconds, positive or negative.
    """
    old_display_text = timekeeper.get_display_text()
    old_animated_text = timekeeper.get_display_text(False)
    base_seconds = math.floor(total_seconds)
    timekeeper.is_negative = base_seconds < 0
    abs_secs = abs(base_seconds)
    timekeeper.hours = int(abs_secs//3600)
    timekeeper.minutes = int((abs_secs%3600)//60)
    timekeeper.seconds = int(abs_secs%60)
    timekeeper.milliseconds = abs(total_seconds)-int(abs(abs_secs))
    _update_size(timekeeper)
    if timekeeper.get_display_text()!=old_display_text:
        timekeeper.needs_redraw = True
        timekeeper.trigger_event(TICKING)
        if timekeeper._time_animation_style!="none" and old_display_text and timekeeper.get_display_text(False)!=old_animated_text:
            timekeeper._previous_text = old_display_text
            timekeeper.time_progress = 0
            timekeeper.animate(time_progress=1, duration=timekeeper._time_animation_duration, easing=timekeeper._time_animation_easing)