# checkbox.py
# by Phil Munzke
# https://github.com/PhilMunzke/easypygamewidgets
"""A checkbox widget for pygame."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any, Self, TYPE_CHECKING, Unpack, Iterable

import pygame

from easypygamewidgets import misc
from easypygamewidgets.animation import Animation
from easypygamewidgets.assets import AttributeHints
from easypygamewidgets.assets.epw_types import color
from easypygamewidgets.assets.events import *
from easypygamewidgets.assets.theme import _style_dic as sd, _themed
from easypygamewidgets.masterWidgets import Animatable, Clonable, Deletable, Screenable, Tooltipable, Widget
from .easing import ease_in_out_sine

if TYPE_CHECKING:
    import easypygamewidgets

pygame.init()

_TO_UPDATE = [f"_{attr}" for attr in [
    "pressed", "state", "is_hovered", "text", "font", "alignment", "alignment_spacing", "line_spacing", "hide_text",
    "hide_background", "hide_border", "width", "height", "auto_size", "min_width", "max_width", "min_height",
    "max_height", "border_thickness", "top_left_corner_radius", "top_right_corner_radius", "bottom_left_corner_radius",
    "bottom_right_corner_radius", "checked", "indicator_progress", "indicator_style", "indicator_points", "indicator_start", "indicator_rotation",

    "active_hover_background_color", "active_hover_border_color", "active_hover_indicator_background_color",
    "active_hover_indicator_color", "active_hover_text_color", "active_pressed_background_color",
    "active_pressed_border_color", "active_pressed_indicator_background_color", "active_pressed_indicator_color",
    "active_pressed_text_color", "active_unpressed_background_color", "active_unpressed_border_color",
    "active_unpressed_indicator_background_color", "active_unpressed_indicator_color", "active_unpressed_text_color",
    "disabled_hover_background_color", "disabled_hover_border_color", "disabled_hover_indicator_background_color",
    "disabled_hover_indicator_color", "disabled_hover_text_color", "disabled_unpressed_background_color",
    "disabled_unpressed_border_color", "disabled_unpressed_indicator_background_color", "disabled_unpressed_indicator_color",
    "disabled_unpressed_text_color"
]]

_INDICATOR_ANIMATION_STYLES = ("stroke", "grow", "wipe", "pop", "fade")
_CHECKBOX_INDICATOR_ANIMATION_DEFAULTS: dict[str, Any] = {
    "rotation": 0, "duration": .2, "easing": ease_in_out_sine, "indicator_points": ((0.15, 0.5), (0.4, 0.8), (0.85, 0.2)), "style": "stroke", "starting_point": (0, 0)
}


class Checkbox(Widget, Tooltipable, Screenable, Deletable, Clonable, Animatable):
    """Initializes a checkbox widget for pygame."""

    @_themed
    def __init__(self, screen: easypygamewidgets.Screen | None = None, auto_size: bool = True, width: int = 180,
                 height: int = 80,
                 text: str = "easypygamewidgets Checkbox", checked: bool = False,
                 checkbox_indicator_animation: dict[str, Any] = sd["checkbox_indicator_animation"],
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
                 active_unpressed_indicator_color: color = sd["active_unpressed_indicator_color"],
                 disabled_unpressed_indicator_color: color = sd["disabled_unpressed_indicator_color"],
                 active_hover_indicator_color: color = sd["active_hover_indicator_color"],
                 disabled_hover_indicator_color: color = sd["disabled_hover_indicator_color"],
                 active_pressed_indicator_color: color = sd["active_pressed_indicator_color"],
                 active_unpressed_indicator_background_color: color = sd["active_unpressed_indicator_background_color"],
                 disabled_unpressed_indicator_background_color: color = sd["disabled_unpressed_indicator_background_color"],
                 active_hover_indicator_background_color: color = sd["active_hover_indicator_background_color"],
                 disabled_hover_indicator_background_color: color = sd["disabled_hover_indicator_background_color"],
                 active_pressed_indicator_background_color: color = sd["active_pressed_indicator_background_color"],
                 border_thickness: int = sd["border_thickness"],
                 hide_text: bool = False,
                 hide_background: bool = False,
                 hide_border: bool = False,
                 active_hover_cursor: pygame.Cursor | int | None = sd["active_hover_cursor"],
                 disabled_hover_cursor: pygame.Cursor | int | None = sd["disabled_hover_cursor"],
                 active_pressed_cursor: pygame.Cursor | int | None = sd["active_pressed_cursor"],
                 font: pygame.font.Font | pygame.font.SysFont = sd["font"], alignment: str = "center",
                 check_command: Callable | None = None, uncheck_command: Callable | None = None,
                 alignment_spacing: int = sd["alignment_spacing"],
                 top_left_corner_radius: int = sd["top_left_corner_radius"],
                 top_right_corner_radius: int = sd["top_right_corner_radius"],
                 bottom_left_corner_radius: int = sd["bottom_left_corner_radius"],
                 bottom_right_corner_radius: int = sd["bottom_right_corner_radius"],
                 layer: int = sd["layer"],
                 line_spacing: int = sd["line_spacing"], tooltip: easypygamewidgets.Tooltip | None = None,
                 min_width: int | None = sd["min_width"], max_width: int | None = sd["max_width"],
                 min_height: int | None = sd["min_height"], max_height: int | None = sd["max_height"],
                 alpha_based_collision_system: bool = sd["alpha_based_collision_system"],
                 anchor_x: str = sd["anchor_x"], anchor_y: str = sd["anchor_y"], visible: bool = sd["visible"],
                 data: Any = None) -> None:
        """
        Initializes a Checkbox widget.

        Args:
            screen: The Screen this checkbox is attached to. If None, the checkbox is created without a parent screen.
            auto_size: If True, width and height are computed from the rendered text instead of using the given
                width/height.
            width: Fixed checkbox width in pixels. Ignored if auto_size is True.
            height: Fixed checkbox height in pixels. Ignored if auto_size is True.
            text: The text displayed next to the indicator.
            checked: Initial checked state.
            checkbox_indicator_animation: Indicator symbol animation. Keys: 'duration', 'easing', 'rotation', 'starting_point', 'indicator_points' and 'style' (styles: 'stroke',
                'grow', 'wipe', 'pop', 'fade')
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
            active_unpressed_indicator_color: RGBA color of the indicator while enabled, not pressed, not hovered.
            disabled_unpressed_indicator_color: RGBA color of the indicator while disabled, not hovered.
            active_hover_indicator_color: RGBA color of the indicator while enabled and hovered.
            disabled_hover_indicator_color: RGBA color of the indicator while disabled and hovered.
            active_pressed_indicator_color: RGBA color of the indicator while enabled and pressed.
            active_unpressed_indicator_background_color: RGBA background color of the indicator box while enabled, not pressed,
                not hovered.
            disabled_unpressed_indicator_background_color: RGBA background color of the indicator box while disabled, not hovered.
            active_hover_indicator_background_color: RGBA background color of the indicator box while enabled and hovered.
            disabled_hover_indicator_background_color: RGBA background color of the indicator box while disabled and hovered.
            active_pressed_indicator_background_color: RGBA background color of the indicator box while enabled and pressed.
            border_thickness: Border width in pixels.
            hide_text: If True, text is not rendered.
            hide_background: If True, the background fill is not rendered.
            hide_border: If True, the border is not rendered.
            active_hover_cursor: Custom cursor shown on hover while enabled.
            disabled_hover_cursor: Custom cursor shown on hover while disabled.
            active_pressed_cursor: Custom cursor shown while pressed.
            font: The pygame font used to render the checkbox text.
            alignment: Text alignment: 'left', 'right', 'center', or 'stretched'
            check_command: Callback bound to the '<CHECK>' event, triggered when the checkbox becomes checked.
            uncheck_command: Callback bound to the '<UNCHECK>' event, triggered when the checkbox becomes unchecked.
            alignment_spacing: Horizontal padding reserved around the indicator and aligned text.
            top_left_corner_radius: Corner radius in pixels for the top-left corner.
            top_right_corner_radius: Corner radius in pixels for the top-right corner.
            bottom_left_corner_radius: Corner radius in pixels for the bottom-left corner.
            bottom_right_corner_radius: Corner radius in pixels for the bottom-right corner.
            layer: Draw order layer; higher values draw on top.
            line_spacing: Line height in pixels for multi-line text.
            tooltip: A Tooltip widget shown on hover, if given.
            min_width: Minimum width in pixels when auto_size is True.
            max_width: Maximum width in pixels when auto_size is True.
            min_height: Minimum height in pixels when auto_size is True.
            max_height: Maximum height in pixels when auto_size is True.
            alpha_based_collision_system: Use a pixel alpha test to check for collisions instead of math calculations.
            anchor_x: Horizontal anchor point: 'left', 'center', or 'right'.
            anchor_y: Vertical anchor point: 'top', 'center', or 'bottom'.
            visible: Initial visibility. Defaults to True.
            data: Arbitrary user data attached to the widget.

        Raises:
            ValueError: If a *_cursor argument is given but is not a pygame.Cursor or int.
        """
        super().__init__()
        self._bindings = {}
        self._screen = None
        if screen:
            screen.add_widget(self)
            if state: self._state = state
        else:
            self._visible = visible
            self._screen = None
            if state: self._state = state
            else: self._state = "enabled"
        self._auto_size = auto_size
        if self._auto_size:
            font.set_linesize(line_spacing)
            lines = text.split("\n")
            total_w = 0
            text_h = font.get_height()
            effective_line_h = max(text_h, line_spacing)
            for line in lines:
                text_w = font.size(line)[0]
                if text_w > total_w:
                    total_w = text_w
            total_h = (len(lines)-1)*effective_line_h+text_h
            vertical_padding = max(20, min(40, text_h//2))
            icon_width = text_h
            icon_gap = 10
            self._width = total_w+alignment_spacing+icon_width+icon_gap
            if min_width:
                self._width = max(self._width, min_width)
            if max_width:
                self._width = min(self._width, max_width)
            self._height = total_h+vertical_padding
            if min_height:
                self._height = max(self._height, min_height)
            if max_height:
                self._height = min(self._height, max_height)
        else:
            self._width = width
            self._height = height
        self._text = text
        self._checked = checked
        self._indicator_progress = 1 if checked else 0
        checkbox_indicator_animation_options = {**_CHECKBOX_INDICATOR_ANIMATION_DEFAULTS, **(checkbox_indicator_animation or {})}
        unknown = set(checkbox_indicator_animation_options)-set(_CHECKBOX_INDICATOR_ANIMATION_DEFAULTS)
        if unknown: raise ValueError(f"got unknown checkbox_indicator_animation keys {sorted(unknown)}\nexpected: {sorted(_CHECKBOX_INDICATOR_ANIMATION_DEFAULTS)}")
        indicator_rotation = checkbox_indicator_animation_options["rotation"]
        indicator_duration = checkbox_indicator_animation_options["duration"]
        indicator_easing = checkbox_indicator_animation_options["easing"]
        indicator_style = checkbox_indicator_animation_options["style"]
        indicator_points = checkbox_indicator_animation_options["indicator_points"]
        indicator_start = checkbox_indicator_animation_options["starting_point"]
        if indicator_duration <= 0: raise ValueError(f"got {indicator_duration} for checkbox_indicator_animation['duration']\nexpected a positive number of seconds")
        if not callable(indicator_easing): raise ValueError(
            f"got {indicator_easing} for checkbox_indicator_animation['easing']\nexpected a function that takes a float from 0 to 1")
        if indicator_style not in _INDICATOR_ANIMATION_STYLES: raise ValueError(
            f"got {indicator_style} for checkbox_indicator_animation['style'], expected one of {_INDICATOR_ANIMATION_STYLES}")
        if not isinstance(indicator_points, Iterable) or len(indicator_points)==0:
            raise ValueError(f"got {indicator_points} for checkbox_indicator_animation['indicator_points']\nexpected an iterable element width numbers from 0 to 1")
        if (len(indicator_start)!=2 or not all(0 <= value <= 1 for value in indicator_start)):
            raise ValueError(f"got {indicator_start} for checkbox_indicator_animation['starting_point']\nexpected: two values from 0 to 1 (x, y)")
        self._indicator_rotation = float(indicator_rotation)
        self._indicator_duration = indicator_duration
        self._indicator_easing = indicator_easing
        self._indicator_style = indicator_style
        self._indicator_points = indicator_points
        self._indicator_start = tuple(indicator_start)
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
        self._active_unpressed_indicator_color = misc._normalize_color(active_unpressed_indicator_color)
        self._disabled_unpressed_indicator_color = misc._normalize_color(disabled_unpressed_indicator_color)
        self._active_hover_indicator_color = misc._normalize_color(active_hover_indicator_color)
        self._disabled_hover_indicator_color = misc._normalize_color(disabled_hover_indicator_color)
        self._active_pressed_indicator_color = misc._normalize_color(active_pressed_indicator_color)
        self._active_unpressed_indicator_background_color = misc._normalize_color(active_unpressed_indicator_background_color)
        self._disabled_unpressed_indicator_background_color = misc._normalize_color(disabled_unpressed_indicator_background_color)
        self._active_hover_indicator_background_color = misc._normalize_color(active_hover_indicator_background_color)
        self._disabled_hover_indicator_background_color = misc._normalize_color(disabled_hover_indicator_background_color)
        self._active_pressed_indicator_background_color = misc._normalize_color(active_pressed_indicator_background_color)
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
        if check_command:
            self.bind(CHECK, check_command)
        if uncheck_command:
            self.bind(UNCHECK, uncheck_command)
        self._top_left_corner_radius = top_left_corner_radius
        self._top_right_corner_radius = top_right_corner_radius
        self._bottom_left_corner_radius = bottom_left_corner_radius
        self._bottom_right_corner_radius = bottom_right_corner_radius
        self._layer = layer
        self.tooltip = tooltip
        if tooltip:
            tooltip.configure(layer=layer+1)
            if not tooltip.style:
                tooltip.configure(
                    active_unpressed_text_color=self._active_unpressed_text_color,
                    active_unpressed_background_color=self._active_unpressed_background_color,
                    active_unpressed_border_color=self._active_unpressed_border_color
                )
        self._line_spacing = line_spacing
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
        self._is_hovered = False
        self._last_visual_state = None
        self._needs_redraw = True
        self._cached_surface = None
        self._needs_transform = True
        self._original_surface = pygame.Surface((1, 1))
        self._dialog = None

        font.set_linesize(line_spacing)

        misc._add_widget(self)

    @property
    def auto_size(self):
        return self._auto_size

    @auto_size.setter
    def auto_size(self, value):
        self._auto_size = value

    @property
    def text(self):
        return self._text

    @text.setter
    def text(self, value):
        self._text = value

    @property
    def checked(self):
        return self._checked

    @checked.setter
    def checked(self, value):
        if value!=self._checked:
            misc._animations[:] = [a for a in misc._animations if not (a._target is self and "_indicator_progress" in a._attr)]
            misc._animations.append(Animation(self, {"_indicator_progress": 1 if value else 0}, duration=self._indicator_duration, easing=self._indicator_easing))
        self._checked = value

    @property
    def indicator_progress(self):
        return self._indicator_progress

    @indicator_progress.setter
    def indicator_progress(self, value):
        self._indicator_progress = value

    @property
    def indicator_rotation(self):
        return self._indicator_rotation

    @indicator_rotation.setter
    def indicator_rotation(self, value):
        self._indicator_rotation = value

    @property
    def indicator_duration(self):
        return self._indicator_duration

    @indicator_duration.setter
    def indicator_duration(self, value):
        self._indicator_duration = value

    @property
    def indicator_easing(self):
        return self._indicator_easing

    @indicator_easing.setter
    def indicator_easing(self, value):
        self._indicator_easing = value

    @property
    def indicator_style(self):
        return self._indicator_style

    @indicator_style.setter
    def indicator_style(self, value):
        self._indicator_style = value

    @property
    def indicator_points(self):
        return self._indicator_points

    @indicator_points.setter
    def indicator_points(self, value):
        self._indicator_points = value

    @property
    def indicator_start(self):
        return self._indicator_start

    @indicator_start.setter
    def indicator_start(self, value):
        self._indicator_start = value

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
    def active_unpressed_indicator_color(self):
        return self._active_unpressed_indicator_color

    @active_unpressed_indicator_color.setter
    def active_unpressed_indicator_color(self, value):
        self._active_unpressed_indicator_color = misc._normalize_color(value)

    @property
    def disabled_unpressed_indicator_color(self):
        return self._disabled_unpressed_indicator_color

    @disabled_unpressed_indicator_color.setter
    def disabled_unpressed_indicator_color(self, value):
        self._disabled_unpressed_indicator_color = misc._normalize_color(value)

    @property
    def active_hover_indicator_color(self):
        return self._active_hover_indicator_color

    @active_hover_indicator_color.setter
    def active_hover_indicator_color(self, value):
        self._active_hover_indicator_color = misc._normalize_color(value)

    @property
    def disabled_hover_indicator_color(self):
        return self._disabled_hover_indicator_color

    @disabled_hover_indicator_color.setter
    def disabled_hover_indicator_color(self, value):
        self._disabled_hover_indicator_color = misc._normalize_color(value)

    @property
    def active_pressed_indicator_color(self):
        return self._active_pressed_indicator_color

    @active_pressed_indicator_color.setter
    def active_pressed_indicator_color(self, value):
        self._active_pressed_indicator_color = misc._normalize_color(value)

    @property
    def active_unpressed_indicator_background_color(self):
        return self._active_unpressed_indicator_background_color

    @active_unpressed_indicator_background_color.setter
    def active_unpressed_indicator_background_color(self, value):
        self._active_unpressed_indicator_background_color = misc._normalize_color(value)

    @property
    def disabled_unpressed_indicator_background_color(self):
        return self._disabled_unpressed_indicator_background_color

    @disabled_unpressed_indicator_background_color.setter
    def disabled_unpressed_indicator_background_color(self, value):
        self._disabled_unpressed_indicator_background_color = misc._normalize_color(value)

    @property
    def active_hover_indicator_background_color(self):
        return self._active_hover_indicator_background_color

    @active_hover_indicator_background_color.setter
    def active_hover_indicator_background_color(self, value):
        self._active_hover_indicator_background_color = misc._normalize_color(value)

    @property
    def disabled_hover_indicator_background_color(self):
        return self._disabled_hover_indicator_background_color

    @disabled_hover_indicator_background_color.setter
    def disabled_hover_indicator_background_color(self, value):
        self._disabled_hover_indicator_background_color = misc._normalize_color(value)

    @property
    def active_pressed_indicator_background_color(self):
        return self._active_pressed_indicator_background_color

    @active_pressed_indicator_background_color.setter
    def active_pressed_indicator_background_color(self, value):
        self._active_pressed_indicator_background_color = misc._normalize_color(value)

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
        self._font.set_linesize(self._line_spacing)

    @property
    def alignment(self):
        return self._alignment

    @alignment.setter
    def alignment(self, value):
        self._alignment = value

    @property
    def command(self):
        return self._bindings[RELEASE]

    @command.setter
    def command(self, value):
        self.bind(RELEASE, value)

    @property
    def check_command(self):
        return self._bindings[CHECK]

    @check_command.setter
    def check_command(self, value):
        self.bind(CHECK, value)

    @property
    def uncheck_command(self):
        return self._bindings[UNCHECK]

    @uncheck_command.setter
    def uncheck_command(self, value):
        self.bind(UNCHECK, value)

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
    def line_spacing(self):
        return self._line_spacing

    @line_spacing.setter
    def line_spacing(self, value):
        self._line_spacing = value
        self._font.set_linesize(value)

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

    @property
    def dialog(self):
        return self._dialog

    @dialog.setter
    def dialog(self, value):
        self._dialog = value

    def configure(self, **kwargs: Unpack[AttributeHints.CheckboxConfig]) -> Self:
        """
        Updates one or more of the checkbox's attributes.

        Args:
            **kwargs: Checkbox attributes to update as defined in TypeHints.CheckboxConfig

        Returns:
            Self (Self): This checkbox instance to allow method chaining.
        """
        for key, value in kwargs.items():
            setattr(self, key, value)
        self._needs_redraw = True
        self._needs_transform = True
        if any(
                k in kwargs for k in
                (
                        'auto_size', 'x', 'y', 'width', 'height', 'text', 'font', 'max_width', 'min_width',
                        'max_height',
                        'min_height', 'line_spacing', 'alignment_spacing', 'anchor_x', 'anchor_y'
                )
        ):
            if self._auto_size:
                self._font.set_linesize(self._line_spacing)
                lines = self._text.split("\n")
                total_w = 0
                text_h = self._font.get_height()
                effective_line_h = max(text_h, self._line_spacing)
                for line in lines:
                    text_w = self._font.size(line)[0]
                    if text_w > total_w:
                        total_w = text_w
                total_h = (len(lines)-1)*effective_line_h+text_h
                vertical_padding = max(20, min(40, text_h//2))
                self._width = total_w+self._alignment_spacing
                if self._min_width:
                    self._width = max(self._width, self._min_width)
                if self._max_width:
                    self._width = min(self._width, self._max_width)
                self._height = total_h+vertical_padding
                if self._min_height:
                    self._height = max(total_h+vertical_padding, self._min_height)
                if self._max_height:
                    self._height = min(total_h+vertical_padding, self._max_height)
            self._rect = pygame.Rect(self._x, self._y, self._width, self._height)
        if 'line_spacing' in kwargs:
            self._font.set_linesize(self._line_spacing)
        return self

    def config(self, **kwargs: Unpack[AttributeHints.CheckboxConfig]) -> Self:
        """
        Updates one or more of the checkbox's attributes.

        Args:
            **kwargs: Checkbox attributes to update as defined in TypeHints.CheckboxConfig

        Returns:
            Self (Self): This checkbox instance to allow method chaining.
        """
        return self.configure(**kwargs)

    def _draw(self, surface: pygame.Surface) -> None:
        """
        Internally used to draw the checkbox.

        Args:
            surface (pygame.Surface): The surface to draw the checkbox on.
        """
        if not self._alive or not self._visible: return
        mouse_pos = pygame.mouse.get_pos()
        is_hovering = misc._is_point_over_widget(self, mouse_pos)
        current_visual_state = misc._get_vars(self, _TO_UPDATE)
        if self._needs_redraw or self._last_visual_state!=current_visual_state:
            _render_checkbox_surface(self, is_hovering)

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
        mouse_pos = pygame.mouse.get_pos()
        is_inside = misc._is_point_over_widget(self, mouse_pos)
        if not event:
            if pygame.mouse.get_pressed()[0] and is_inside and self._pressed:
                self.trigger_event(HOLD)
        else:
            if event.type==pygame.KEYDOWN:
                misc._trigger_key_bindings(self, event)
            elif event.type==pygame.MOUSEBUTTONDOWN:
                if event.button==1:
                    self.trigger_event(PRESS)
                    if is_inside:
                        self._pressed = True
            elif event.type==pygame.MOUSEBUTTONUP:
                if event.button==1 and self._pressed:
                    self.trigger_event(RELEASE)
                    self._pressed = False
                    if is_inside:
                        self.checked = not self._checked
                        if self._checked:
                            self.trigger_event(CHECK)
                        else:
                            self.trigger_event(UNCHECK)


def _render_checkbox_surface(checkbox: Checkbox, is_hovering: bool) -> None:
    """
    Internally used to render the checkbox surface once and cache it.

    Args:
         checkbox (Checkbox): the widget to render the surface for
         is_hovering (bool): whether the mouse is hovering over the widget
    """
    if checkbox.state=="enabled":
        if checkbox.pressed and is_hovering:
            text_color = checkbox.active_pressed_text_color
            bg_color = checkbox.active_pressed_background_color
            brd_color = checkbox.active_pressed_border_color
            indicator_color = checkbox.active_pressed_indicator_color
            indicator_bg_color = checkbox.active_pressed_indicator_background_color
        elif is_hovering:
            text_color = checkbox.active_hover_text_color
            bg_color = checkbox.active_hover_background_color
            brd_color = checkbox.active_hover_border_color
            indicator_color = checkbox.active_hover_indicator_color
            indicator_bg_color = checkbox.active_hover_indicator_background_color
        else:
            text_color = checkbox.active_unpressed_text_color
            bg_color = checkbox.active_unpressed_background_color
            brd_color = checkbox.active_unpressed_border_color
            indicator_color = checkbox.active_unpressed_indicator_color
            indicator_bg_color = checkbox.active_unpressed_indicator_background_color
    else:
        if is_hovering:
            text_color = checkbox.disabled_hover_text_color
            bg_color = checkbox.disabled_hover_background_color
            brd_color = checkbox.disabled_hover_border_color
            indicator_color = checkbox.disabled_hover_indicator_color
            indicator_bg_color = checkbox.disabled_hover_indicator_background_color
        else:
            text_color = checkbox.disabled_unpressed_text_color
            bg_color = checkbox.disabled_unpressed_background_color
            brd_color = checkbox.disabled_unpressed_border_color
            indicator_color = checkbox.disabled_unpressed_indicator_color
            indicator_bg_color = checkbox.disabled_unpressed_indicator_background_color

    base_width = checkbox._width
    base_height = checkbox._height
    cached = pygame.Surface((base_width, base_height), pygame.SRCALPHA)
    local_rect = pygame.Rect(0, 0, base_width, base_height)
    if not checkbox.hide_background:
        pygame.draw.rect(
            cached, bg_color, local_rect,
            border_top_left_radius=checkbox.top_left_corner_radius,
            border_top_right_radius=checkbox.top_right_corner_radius,
            border_bottom_left_radius=checkbox.bottom_left_corner_radius,
            border_bottom_right_radius=checkbox.bottom_right_corner_radius
        )
    if not checkbox.hide_border and checkbox.border_thickness > 0:
        pygame.draw.rect(
            cached, brd_color, local_rect, width=checkbox.border_thickness,
            border_top_left_radius=checkbox.top_left_corner_radius,
            border_top_right_radius=checkbox.top_right_corner_radius,
            border_bottom_left_radius=checkbox.bottom_left_corner_radius,
            border_bottom_right_radius=checkbox.bottom_right_corner_radius
        )

    icon_gap = 10
    icon_width = checkbox.font.get_height()
    icon_left = local_rect.left+checkbox.alignment_spacing//2
    icon_top = local_rect.centery-icon_width//2
    indicator_rect = pygame.Rect(icon_left, icon_top, icon_width, icon_width)
    indicator_box_radius = max(2, icon_width//6)
    pygame.draw.rect(cached, indicator_bg_color, indicator_rect, border_radius=indicator_box_radius)
    indicator_thickness = max(2, icon_width//8)
    inset = max(3, icon_width//5)
    if checkbox._indicator_progress > 0:
        cached.blit(
            _render_checkbox_indicator(icon_width, inset, indicator_thickness, indicator_color, checkbox._indicator_progress, checkbox._indicator_style, checkbox._indicator_start,
                                       checkbox._indicator_rotation, checkbox._indicator_points), indicator_rect)
    text_area_left = icon_left+icon_width+icon_gap

    if not checkbox.hide_text:
        ascent = checkbox.font.get_ascent()
        descent = abs(checkbox.font.get_descent())
        optical_centre_offset = ascent-(ascent-descent)//2
        font_line_h = checkbox.font.get_height()
        effective_line_h = max(font_line_h, checkbox.line_spacing)
        if checkbox.alignment=="stretched" and len(checkbox.text) > 1 and not checkbox.auto_size:
            total_char_width = sum(checkbox.font.render(char, True, text_color).get_width() for char in checkbox.text)
            available_width = local_rect.width-checkbox.alignment_spacing-icon_width-icon_gap
            if available_width > total_char_width:
                spacing = (available_width-total_char_width)/(len(checkbox.text)-1)
                current_x = text_area_left
                char_y = local_rect.centery-optical_centre_offset+ascent
                for char in checkbox.text:
                    char_surf = checkbox.font.render(char, True, text_color)
                    char_surf.set_alpha(text_color[3])
                    surf_top = char_y-checkbox.font.get_ascent()
                    surf_top = max(local_rect.top, min(local_rect.bottom-char_surf.get_height(), surf_top))
                    cached.blit(char_surf, (current_x, surf_top))
                    current_x += char_surf.get_width()+spacing
            else:
                text_surf = checkbox.font.render(checkbox.text, True, text_color)
                text_surf.set_alpha(text_color[3])
                surf_top = local_rect.centery-optical_centre_offset
                surf_top = max(local_rect.top, min(local_rect.bottom-text_surf.get_height(), surf_top))
                text_center_x = text_area_left+(local_rect.right-text_area_left)//2
                cached.blit(text_surf, text_surf.get_rect(centerx=text_center_x, top=surf_top))
        else:
            lines = checkbox.text.split("\n")
            total_text_height = (len(lines)-1)*effective_line_h+font_line_h
            block_top = local_rect.centery-total_text_height//2
            for i, line in enumerate(lines):
                text_surf = checkbox.font.render(line, True, text_color)
                text_surf.set_alpha(text_color[3])
                surf_top = block_top+i*effective_line_h
                surf_top = max(local_rect.top, min(local_rect.bottom-text_surf.get_height(), surf_top))
                if checkbox.alignment=="left":
                    cached.blit(text_surf, (text_area_left, surf_top))
                elif checkbox.alignment=="right":
                    cached.blit(
                        text_surf,
                        (local_rect.right-checkbox.alignment_spacing//2-text_surf.get_width(), surf_top)
                    )
                else:
                    text_center_x = text_area_left+(local_rect.right-text_area_left)//2
                    cached.blit(text_surf, text_surf.get_rect(centerx=text_center_x, top=surf_top))
    checkbox.original_surface = cached
    checkbox.cached_surface = cached
    checkbox._last_visual_state = misc._get_vars(checkbox, _TO_UPDATE)
    checkbox._needs_redraw = False
    checkbox._needs_transform = True


def _draw_line(surface: pygame.Surface, color: color, a: pygame.Vector2, b: pygame.Vector2, radius: float | int) -> None:
    """
    Internally used to draw one thick line with round ends for the indicator.

    Args:
        surface (pygame.Surface): the surface to draw on
        color (color): RGBA color of the line
        a (pygame.Vector2): start of the line
        b (pygame.Vector2): end of the line
        radius (float): half the stroke width
    """
    if a==b: return
    normal = (b-a).normalize().rotate(90)*radius
    pygame.draw.polygon(surface, color, [a+normal, b+normal, b-normal, a-normal])
    pygame.draw.circle(surface, color, a, radius)
    pygame.draw.circle(surface, color, b, radius)


def _render_checkbox_indicator(size: int, inset: int, thickness: int, indicator_color: color, progress: float | int, style: str, start: tuple[float | int, float | int],
                               rotation: float | int, indicator_points: tuple[float | int]) -> pygame.Surface:
    """
    Internally used to render the checkbox indicator with smooth edges and round ends.

    Args:
        size (int): width and height of the indicator box
        inset (int): distance between the box edge and the ends of the indicator
        thickness (int): stroke width
        indicator_color (color): RGBA color of the indicator
        progress (float | int): how much of the indicator is drawn
        style (str): one of _INDICATOR_STYLES
        start (tuple[float | int, float | int]): (x, y) from 0 to 1 within the box where the drawing starts
        rotation (float | int): degrees to rotate the finished indicator counter-clockwise
        indicator_points (tuple[float | int]): all points that resemble the indicator symbol

    Returns:
        pygame.Surface: the indicator surface
    """
    out = pygame.Surface((size, size), pygame.SRCALPHA)
    if progress <= 0: return out
    factor = 4
    big = size*factor
    span = big-2*inset*factor
    radius = max(thickness, size*0.14)*factor/2
    origin = pygame.Vector2(start[0]*big, start[1]*big)
    path = [pygame.Vector2(inset*factor+x*span, inset*factor+y*span) for x, y in indicator_points]
    if (origin-path[-1]).length() < (origin-path[0]).length(): path.reverse()
    total = sum((b-a).length() for a, b in zip(path, path[1:]))
    points = path
    line_radius = radius
    if style=="stroke":
        remaining = total*min(1, progress)
        points = [path[0]]
        for a, b in zip(path, path[1:]):
            if remaining <= 0: break
            segment = (b-a).length()
            if remaining >= segment:
                points.append(b)
                remaining -= segment
            else:
                points.append(a.lerp(b, remaining/segment))
                break
    elif style=="grow":
        eased = 1-(1-min(1, progress))**3
        line_radius = max(0.5, radius*eased)
    surface = pygame.Surface((big, big), pygame.SRCALPHA)
    for a, b in zip(points, points[1:]):
        _draw_line(surface, indicator_color, a, b, line_radius)
    if style=="wipe":
        visible = int(big*min(1, progress))
        surface.fill((0, 0, 0, 0), pygame.Rect(visible, 0, big-visible, big))
    small = pygame.transform.smoothscale(surface, (size, size))
    if style=="fade": small.set_alpha(round(255*min(1, progress)))
    scale = progress if style=="pop" else 1
    if scale!=1 or rotation: small = pygame.transform.rotozoom(small, rotation, scale)
    centre = pygame.Vector2(size/2, size/2)
    pivot = pygame.Vector2(start[0]*size, start[1]*size)
    target = pivot+(centre-pivot)*scale if style=="pop" else centre
    out.blit(small, small.get_rect(center=(round(target.x), round(target.y))))
    return out