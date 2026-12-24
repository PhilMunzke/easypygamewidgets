# entry.py
# by Phil Munzke
# https://github.com/PhilMunzke/easypygamewidgets
"""An entry widget for pygame."""

from __future__ import annotations

import os
import sys
from typing import Any, Self, TYPE_CHECKING, Unpack

import pygame

from easypygamewidgets import misc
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
    "pressed", "state", "is_hovered", "text", "copy_icon", "font", "alignment", "alignment_spacing", "line_spacing", "hide_text",
    "hide_background", "hide_border", "width", "height", "auto_size", "min_width", "max_width", "min_height",
    "max_height", "border_thickness", "top_left_corner_radius", "top_right_corner_radius", "bottom_left_corner_radius",
    "bottom_right_corner_radius", "focused", "cursor_visible", "cursor_position", "blinking_cursor", "scroll_offset",
    "selected_text", "hide_selection", "show", "placeholder_text", "blinking_speed", "show_copy_icon", "copy_icon_alpha",

    "active_hover_background_color", "active_hover_border_color", "active_hover_text_color",
    "active_pressed_background_color", "active_pressed_border_color", "active_pressed_text_color",
    "active_unpressed_background_color", "active_unpressed_border_color", "active_unpressed_text_color",
    "disabled_hover_background_color", "disabled_hover_border_color", "disabled_hover_text_color",
    "disabled_selection_color", "disabled_unpressed_background_color", "disabled_unpressed_border_color",
    "disabled_unpressed_text_color", "selection_color",
    "active_unpressed_copy_highlight_color", "active_hover_copy_highlight_color", "active_pressed_copy_highlight_color"
]]

_COPY_ICON_ANIMATION_STYLES = ("fade", "pop", "slide", "unfold", "expand")
_COPY_ICON_ANIMATION_DEFAULTS: dict[str, Any] = {"duration": .2, "easing": ease_in_out_sine, "style": "fade"}


class Entry(Widget, Tooltipable, Screenable, Deletable, Clonable, Animatable):
    """Initializes an entry widget for pygame."""

    @_themed
    def __init__(self, screen: easypygamewidgets.Screen | None = None, auto_size: bool = True, width: int = 180,
                 height: int = 80, placeholder_text: str = "",
                 text: str = "", character_limit: int | None = sd["character_limit"], read_only: bool = False, copy_icon: str | os.PathLike | pygame.Surface = sd["copy_icon"],
                 copy_icon_animation: dict[str, Any] = sd["copy_icon_animation"],
                 show: str | None = None, state: str | None = None,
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
                 selection_color: color = sd["selection_color"],
                 disabled_selection_color: color = sd["disabled_selection_color"],
                 active_unpressed_copy_highlight_color: color = sd["active_unpressed_copy_highlight_color"],
                 active_hover_copy_highlight_color: color = sd["active_hover_copy_highlight_color"],
                 active_pressed_copy_highlight_color: color = sd["active_pressed_copy_highlight_color"],
                 border_thickness: int = sd["border_thickness"],
                 hide_text: bool = False,
                 hide_background: bool = False,
                 hide_border: bool = False,
                 hide_selection: bool = False,
                 active_hover_cursor: pygame.Cursor | int | None = sd["active_hover_cursor"],
                 disabled_hover_cursor: pygame.Cursor | int | None = sd["disabled_hover_cursor"],
                 active_pressed_cursor: pygame.Cursor | int | None = sd["active_pressed_cursor"],
                 blinking_cursor: str = sd["blinking_cursor"], blinking_speed: int = sd["blinking_speed"],
                 font: pygame.font.Font | pygame.font.SysFont = sd["font"], alignment: str = "left",
                 alignment_spacing: int = sd["alignment_spacing"],
                 top_left_corner_radius: int = sd["top_left_corner_radius"],
                 top_right_corner_radius: int = sd["top_right_corner_radius"],
                 bottom_left_corner_radius: int = sd["bottom_left_corner_radius"],
                 bottom_right_corner_radius: int = sd["bottom_right_corner_radius"],
                 repeat_delay: int = sd["repeat_delay"], repeat_interval: int = sd["repeat_interval"],
                 layer: int = sd["layer"], line_spacing: int = sd["line_spacing"],
                 tooltip: easypygamewidgets.Tooltip | None = None, min_width: int | None = sd["min_width"],
                 max_width: int | None = sd["max_width"], min_height: int | None = sd["min_height"],
                 max_height: int | None = sd["max_height"],
                 alpha_based_collision_system: bool = sd["alpha_based_collision_system"],
                 anchor_x: str = sd["anchor_x"], anchor_y: str = sd["anchor_y"], visible: bool = sd["visible"],
                 data: Any = None) -> None:
        """
        Initializes an Entry widget.

        Args:
            screen: The Screen this entry is attached to. If None, the entry is created without a parent screen.
            auto_size: If True, width and height are computed from the text or placeholder text instead of using the
                given width/height.
            width: Fixed entry width in pixels. Ignored if auto_size is True.
            height: Fixed entry height in pixels. Ignored if auto_size is True.
            placeholder_text: Text shown when the entry is empty and not focused.
            text: Initial text content.
            character_limit: Maximum number of characters allowed. None means no limit.
            read_only: If this is enabled, the user can select text and copy it but can't type anything. example use case: codeblocks, id/seed copying (Default: False)
            copy_icon: The icon path or a surface that should be used for the copy icon when 'read_only' is active.
            copy_icon_animation (dict[str, Any]): Animation of the copy icon when 'read_only' is active. Keys: 'duration', 'easing' and 'style' (styles: 'fade', 'pop', 'slide',
                'unfold' and 'expand')
            show: If given, each character is masked and displayed as this character (e.g. for password fields).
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
            selection_color: RGBA background color for selected text while enabled.
            disabled_selection_color: RGBA background color for selected text while disabled.
            active_unpressed_copy_highlight_color: RGBA highlight color behind the copy icon of a 'read_only' entry while the icon is not pressed and not hovered.
                (Default: (255, 255, 255, 50))
            active_hover_copy_highlight_color: RGBA highlight color behind the copy icon of a 'read_only' entry while the icon is enabled and hovered.
                (Default: (255, 255, 255, 70))
            active_pressed_copy_highlight_color: RGBA highlight color behind the copy icon of a 'read_only' entry while the icon is enabled and pressed.
                (Default: (255, 255, 255, 30))
            border_thickness: Border width in pixels.
            hide_text: If True, text is not rendered.
            hide_background: If True, the background fill is not rendered.
            hide_border: If True, the border is not rendered.
            hide_selection: If True, the text selection highlight is not rendered.
            active_hover_cursor: Custom cursor shown on hover while enabled.
            disabled_hover_cursor: Custom cursor shown on hover while disabled.
            active_pressed_cursor: Custom cursor shown while pressed.
            blinking_cursor: The character used to render the blinking text cursor.
            blinking_speed: Time in milliseconds between blink toggles.
            font: The pygame font used to render the entry text.
            alignment: Text alignment: 'left', 'right', 'center' or 'stretched'
            alignment_spacing: Horizontal padding reserved around the aligned text.
            top_left_corner_radius: Corner radius in pixels for the top-left corner.
            top_right_corner_radius: Corner radius in pixels for the top-right corner.
            bottom_left_corner_radius: Corner radius in pixels for the bottom-left corner.
            bottom_right_corner_radius: Corner radius in pixels for the bottom-right corner.
            repeat_delay: Time in milliseconds before a held key starts repeating.
            repeat_interval: Time in milliseconds between repeats of a held key.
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
        self._width = width
        self._height = height
        if auto_size:
            display_text = ""
            if text:
                if show:
                    display_text = show*len(text)
                else:
                    display_text = text
            elif placeholder_text: display_text = placeholder_text
            lines = display_text.split("\n")
            total_w = 0
            text_h = font.size(display_text)[1]
            for line in lines:
                text_w, text_h = font.size(line)
                if text_w > total_w:
                    total_w = text_w
            total_h = len(lines)*text_h

            self._width = total_w+alignment_spacing*2
            if min_width:
                self._width = max(self._width, min_width)
            if max_width:
                self._width = min(self._width, max_width)
            self._height = total_h+20
            if min_height:
                self._height = max(self._height, min_height)
            if max_height:
                self._height = min(self._height, max_height)
        self._placeholder_text = placeholder_text
        self._text = text
        self._character_limit = character_limit
        self._read_only = read_only
        if not isinstance(copy_icon, (pygame.Surface, str, os.PathLike)):
            raise ValueError(f"'copy_icon' does not match any required type.\ngot: {type(copy_icon)}\nexpected any of: pygame.Surface, str, os.PathLike")
        if isinstance(copy_icon, (str, os.PathLike)) and not os.path.exists(copy_icon): raise FileNotFoundError("'copy_icon' does not refer to a valid path")
        self._copy_icon = copy_icon if isinstance(copy_icon, pygame.Surface) else pygame.image.load(copy_icon).convert_alpha()
        self._copy_icon_alpha = 0
        copy_icon_animation_options = {**_COPY_ICON_ANIMATION_DEFAULTS, **(copy_icon_animation or {})}
        unknown = set(copy_icon_animation_options)-set(_COPY_ICON_ANIMATION_DEFAULTS)
        if unknown: raise ValueError(f"got unknown copy_icon_animation keys {unknown}\nexpected: {_COPY_ICON_ANIMATION_DEFAULTS}")
        if copy_icon_animation_options["duration"] <= 0:
            raise ValueError(f"got {copy_icon_animation_options["duration"]} for copy_icon_animation['duration']\nexpected a positive number of seconds")
        if not callable(copy_icon_animation_options["easing"]):
            raise ValueError(f"got {copy_icon_animation_options["easing"]} for copy_icon_animation['easing']\nexpected a function that takes a float from 0 to 1")
        if copy_icon_animation_options["style"] not in _COPY_ICON_ANIMATION_STYLES:
            raise ValueError(f"got {copy_icon_animation_options['style']} for copy_icon_animation['style']\nexpected one of: {_COPY_ICON_ANIMATION_STYLES}")
        self._copy_icon_animation_style = copy_icon_animation_options["style"]
        self._copy_icon_animation_duration = copy_icon_animation_options["duration"]
        self._copy_icon_animation_easing = copy_icon_animation_options["easing"]
        self._show = show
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
        self._selection_color = misc._normalize_color(selection_color)
        self._disabled_selection_color = misc._normalize_color(disabled_selection_color)
        self._active_unpressed_copy_highlight_color = misc._normalize_color(active_unpressed_copy_highlight_color)
        self._active_hover_copy_highlight_color = misc._normalize_color(active_hover_copy_highlight_color)
        self._active_pressed_copy_highlight_color = misc._normalize_color(active_pressed_copy_highlight_color)
        self._border_thickness = border_thickness
        self._hide_text = hide_text
        self._hide_background = hide_background
        self._hide_border = hide_border
        self._hide_selection = hide_selection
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
        self._blinking_cursor = blinking_cursor
        self._blinking_speed = blinking_speed
        self._font = font
        self._alignment = alignment
        self._alignment_spacing = alignment_spacing
        self._top_left_corner_radius = top_left_corner_radius
        self._top_right_corner_radius = top_right_corner_radius
        self._bottom_left_corner_radius = bottom_left_corner_radius
        self._bottom_right_corner_radius = bottom_right_corner_radius
        self._repeat_delay = repeat_delay
        self._repeat_interval = repeat_interval
        self._layer = layer
        self._line_spacing = line_spacing
        self.tooltip = tooltip
        if tooltip:
            tooltip.configure(layer=layer+1)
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
        self._selected_text = None
        self._focused = False
        if text:
            self._cursor_position = len(text)
        else:
            self._cursor_position = 0
        self._scroll_offset = 0
        self._selection_anchor = None
        self._last_text_x = self._rect.left
        self._held_key_info = None
        self._next_repeat_time = 0
        self._cursor_visible = visible
        self._last_blink_time = pygame.time.get_ticks()
        self._show_copy_icon = False
        self._copy_button_rect = None
        self._pressed_copy_button = False
        self._copy_button_radius = 0
        self._bindings = {}
        self._is_hovered = False
        self._last_visual_state = None
        self._needs_redraw = True
        self._cached_surface = None
        self._local_text_x = 0
        self._needs_transform = True
        self._original_surface = pygame.Surface((1, 1))
        self._dialog = None

        self._font.set_linesize(line_spacing)

        misc._add_widget(self)

    @property
    def auto_size(self):
        return self._auto_size

    @auto_size.setter
    def auto_size(self, value):
        self._auto_size = value

    @property
    def placeholder_text(self):
        return self._placeholder_text

    @placeholder_text.setter
    def placeholder_text(self, value):
        self._placeholder_text = value

    @property
    def text(self):
        return self._text

    @text.setter
    def text(self, value):
        self._text = value

    @property
    def character_limit(self):
        return self._character_limit

    @character_limit.setter
    def character_limit(self, value):
        self._character_limit = value

    @property
    def read_only(self):
        return self._read_only

    @read_only.setter
    def read_only(self, value):
        self._read_only = value

    @property
    def copy_icon(self):
        return self._copy_icon

    @copy_icon.setter
    def copy_icon(self, value):
        if not isinstance(value, (pygame.Surface, str, os.PathLike)):
            raise ValueError(f"'copy_icon' does not match any required type.\ngot: {type(value)}\nexpected any of: pygame.Surface, str, os.PathLike")
        if isinstance(value, (str, os.PathLike)) and not os.path.exists(value): raise FileNotFoundError("'copy_icon' does not refer to a valid path")
        self._copy_icon = value if isinstance(value, pygame.Surface) else pygame.image.load(value).convert_alpha()

    @property
    def show(self):
        return self._show

    @show.setter
    def show(self, value):
        self._show = value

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
    def selection_color(self):
        return self._selection_color

    @selection_color.setter
    def selection_color(self, value):
        self._selection_color = misc._normalize_color(value)

    @property
    def disabled_selection_color(self):
        return self._disabled_selection_color

    @disabled_selection_color.setter
    def disabled_selection_color(self, value):
        self._disabled_selection_color = misc._normalize_color(value)

    @property
    def active_unpressed_copy_highlight_color(self):
        return self._active_unpressed_copy_highlight_color

    @active_unpressed_copy_highlight_color.setter
    def active_unpressed_copy_highlight_color(self, value):
        self._active_unpressed_copy_highlight_color = misc._normalize_color(value)

    @property
    def active_hover_copy_highlight_color(self):
        return self._active_hover_copy_highlight_color

    @active_hover_copy_highlight_color.setter
    def active_hover_copy_highlight_color(self, value):
        self._active_hover_copy_highlight_color = misc._normalize_color(value)

    @property
    def active_pressed_copy_highlight_color(self):
        return self._active_pressed_copy_highlight_color

    @active_pressed_copy_highlight_color.setter
    def active_pressed_copy_highlight_color(self, value):
        self._active_pressed_copy_highlight_color = misc._normalize_color(value)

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
    def hide_selection(self):
        return self._hide_selection

    @hide_selection.setter
    def hide_selection(self, value):
        self._hide_selection = value

    @property
    def blinking_cursor(self):
        return self._blinking_cursor

    @blinking_cursor.setter
    def blinking_cursor(self, value):
        self._blinking_cursor = value

    @property
    def blinking_speed(self):
        return self._blinking_speed

    @blinking_speed.setter
    def blinking_speed(self, value):
        self._blinking_speed = value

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
    def repeat_delay(self):
        return self._repeat_delay

    @repeat_delay.setter
    def repeat_delay(self, value):
        self._repeat_delay = value

    @property
    def repeat_interval(self):
        return self._repeat_interval

    @repeat_interval.setter
    def repeat_interval(self, value):
        self._repeat_interval = value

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
    def line_spacing(self):
        return self._line_spacing

    @line_spacing.setter
    def line_spacing(self, value):
        self._line_spacing = value
        self._font.set_linesize(value)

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
    def is_hovered(self):
        return self._is_hovered

    @is_hovered.setter
    def is_hovered(self, value):
        self._is_hovered = value

    @property
    def selected_text(self):
        return self._selected_text

    @selected_text.setter
    def selected_text(self, value):
        self._selected_text = value

    @property
    def focused(self):
        return self._focused

    @focused.setter
    def focused(self, value):
        self._focused = value

    @property
    def cursor_position(self):
        return self._cursor_position

    @cursor_position.setter
    def cursor_position(self, value):
        self._cursor_position = value

    @property
    def scroll_offset(self):
        return self._scroll_offset

    @scroll_offset.setter
    def scroll_offset(self, value):
        self._scroll_offset = value

    @property
    def selection_anchor(self):
        return self._selection_anchor

    @selection_anchor.setter
    def selection_anchor(self, value):
        self._selection_anchor = value

    @property
    def last_text_x(self):
        return self._last_text_x

    @last_text_x.setter
    def last_text_x(self, value):
        self._last_text_x = value

    @property
    def held_key_info(self):
        return self._held_key_info

    @held_key_info.setter
    def held_key_info(self, value):
        self._held_key_info = value

    @property
    def next_repeat_time(self):
        return self._next_repeat_time

    @next_repeat_time.setter
    def next_repeat_time(self, value):
        self._next_repeat_time = value

    @property
    def cursor_visible(self):
        return self._cursor_visible

    @cursor_visible.setter
    def cursor_visible(self, value):
        self._cursor_visible = value

    @property
    def last_blink_time(self):
        return self._last_blink_time

    @last_blink_time.setter
    def last_blink_time(self, value):
        self._last_blink_time = value

    @property
    def show_copy_icon(self):
        return self._show_copy_icon

    @show_copy_icon.setter
    def show_copy_icon(self, value):
        if value==self._show_copy_icon: return
        self._show_copy_icon = value
        self.animate(copy_icon_alpha=255 if value else 0, duration=self._copy_icon_animation_duration, easing=self._copy_icon_animation_easing or ease_in_out_sine)

    @property
    def copy_icon_alpha(self):
        return self._copy_icon_alpha

    @copy_icon_alpha.setter
    def copy_icon_alpha(self, value):
        self._copy_icon_alpha = max(min(value, 255), 0)

    @property
    def copy_button_rect(self):
        return self._copy_button_rect

    @copy_button_rect.setter
    def copy_button_rect(self, value):
        self._copy_button_rect = value

    @property
    def pressed_copy_button(self):
        return self._pressed_copy_button

    @pressed_copy_button.setter
    def pressed_copy_button(self, value):
        self._pressed_copy_button = value

    @property
    def copy_button_radius(self):
        return self._copy_button_radius

    @copy_button_radius.setter
    def copy_button_radius(self, value):
        self._copy_button_radius = value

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
    def local_text_x(self):
        return self._local_text_x

    @local_text_x.setter
    def local_text_x(self, value):
        self._local_text_x = value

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

    def configure(self, **kwargs: Unpack[AttributeHints.EntryConfig]) -> Self:
        """
        Updates one or more of the entry's attributes.

        Args:
            **kwargs: Entry attributes to update as defined in TypeHints.EntryConfig

        Returns:
            Self (Self): This entry instance to allow method chaining.
        """
        for key, value in kwargs.items():
            setattr(self, key, value)
        self._needs_redraw = True
        if any(
                k in kwargs for k in
                (
                        'auto_size', 'x', 'y', 'width', 'height', 'max_width', 'min_width', 'max_height', 'min_height',
                        'anchor_x', 'anchor_y'
                )
        ):
            self._width = self._width
            self._height = self._height
            if self._auto_size:
                display_text = ""
                if self._text:
                    if self._show: display_text = self._show*len(self._text)
                    else: display_text = self._text
                elif self._placeholder_text and self._text.split()==[]: display_text = self._placeholder_text
                lines = display_text.split("\n")
                total_w = 0
                text_h = self._font.size(display_text)[1]
                for line in lines:
                    text_w, text_h = self._font.size(line)
                    if text_w > total_w:
                        total_w = text_w
                total_h = len(lines)*text_h
                self._width = total_w+self._alignment_spacing*2
                if self._min_width:
                    self._width = max(self._width, self._min_width)
                if self._max_width:
                    self._width = min(self._width, self._max_width)
                self._height = total_h+20
                if self._min_height:
                    self._height = max(self._height, self._min_height)
                if self._max_height:
                    self._height = min(self._height, self._max_height)
            self._rect = pygame.Rect(self._x, self._y, self._width, self._height)
        if 'screen' in kwargs:
            self.set_screen(kwargs["screen"])
        return self

    def config(self, **kwargs: Unpack[AttributeHints.EntryConfig]) -> Self:
        """
        Updates one or more of the entry's attributes.

        Args:
            **kwargs: Entry attributes to update as defined in TypeHints.EntryConfig

        Returns:
            Self (Self): This entry instance to allow method chaining.
        """
        return self.configure(**kwargs)

    def get(self) -> str:
        """
        Returns the entry's current text content.

        Returns:
            str: The entry's current text.
        """
        return self._text

    def text_delete(self, position_start: int = 0, position_end: int | None = None) -> None:
        """
        Deletes text between two character positions.

        Args:
            position_start: The start index of the range to delete inclusively.
            position_end: The end index of the range to delete exclusively. if None: deletes to the end of the text.
        """
        if position_end is None:
            position_end = len(self._text)
        position_start = max(0, min(position_start, len(self._text)))
        position_end = max(0, min(position_end, len(self._text)))
        if position_start < position_end:
            self._text = self._text[:position_start]+self._text[position_end:]
            if self._cursor_position > position_end:
                self._cursor_position -= (position_end-position_start)
            elif self._cursor_position > position_start:
                self._cursor_position = position_start
        self.reset_cursor_blink()

    def text_insert(self, text: str, position: int | None = None) -> None:
        """
        Inserts text at a given character position.

        Args:
            text: The text to insert.
            position: The character index to insert at. if None: inserts at the end of the text.

        Note:
            If character_limit is set and the resulting text would exceed it, the insertion is skipped entirely.
        """
        if position is None:
            position = len(self._text)
        if self._character_limit is not None and len(self._text)+len(text) > self._character_limit:
            return
        self._text = self._text[:position]+text+self._text[position:]
        self._cursor_position += len(text)
        self.reset_cursor_blink()

    def text_select(self, position_start: int = 0, position_end: int | None = None) -> None:
        """
        Selects text between two character positions.

        Args:
            position_start: The start index of the selection.
            position_end: The end index of the selection. if None: selects to the end of the text.
        """
        if position_end is None:
            position_end = len(self._text)
        self._selected_text = [min(position_start, position_end), max(position_start, position_end)]
        self.reset_cursor_blink()

    def text_copy(self) -> None:
        """Copies the currently selected text to the system clipboard if any text is selected."""
        if self._selected_text and self._selected_text[0]!=self._selected_text[1]:
            start, end = self._selected_text
            clipboard_text = self._text[start:end]
            pygame.scrap.put_text(clipboard_text)

    def text_cut(self) -> None:
        """Copies the currently selected text to the system clipboard and removes it from the entry."""
        if self._selected_text and self._selected_text[0]!=self._selected_text[1]:
            self.text_copy()
            self.text_delete(self._selected_text[0], self._selected_text[1])
            self._selected_text = None

    def text_paste(self) -> None:
        """Pastes text from the system clipboard at the cursor position replacing any current selection."""
        if self._selected_text:
            self.text_delete(self._selected_text[0], self._selected_text[1])
            self._selected_text = None
        clipboard = pygame.scrap.get_text()
        if clipboard:
            try:
                paste_text = clipboard.split('\x00')[0]
                self.text_insert(paste_text, self._cursor_position)
            except Exception as e:
                print(f"Paste error: {e}")

    def reset_cursor_blink(self) -> None:
        """Makes the blinking text cursor visible and restarts its blink timer."""
        self._cursor_visible = True
        self._last_blink_time = pygame.time.get_ticks()

    def get_display_text(self) -> str:
        """
        Returns the text that should currently be displayed, considering for masking (show attribute) and the
        placeholder text.

        Returns:
            str: the masked text
        """
        if self._text:
            if self._show: return self._show*len(self._text)
            return self._text
        elif self._placeholder_text and self._text.split()==[]: return self._placeholder_text
        return ""

    def _draw(self, surface: pygame.Surface) -> None:
        """
        Internally used to draw the entry.

        Args:
            surface (pygame.Surface): The surface to draw the entry on.
        """
        if not self._alive or not self._visible:
            return
        if self._focused and self._held_key_info:
            current_time = pygame.time.get_ticks()
            if current_time >= self._next_repeat_time:
                key, unicode_char = self._held_key_info
                _process_key_action(self, key, unicode_char)
                self._next_repeat_time = current_time+self._repeat_interval

        mouse_pos = pygame.mouse.get_pos()
        is_hovering = misc._is_point_over_widget(self, mouse_pos)
        now = pygame.time.get_ticks()
        display_text = self.get_display_text()

        has_selection = self._selected_text and self._selected_text[0]!=self._selected_text[1]
        if self._focused and self._state=="enabled" and not has_selection:
            if now-self._last_blink_time > self._blinking_speed:
                self._cursor_visible = not self._cursor_visible
                self._last_blink_time = now

        self._font.set_linesize(self._line_spacing)
        if self._auto_size:
            lines = display_text.split("\n")
            total_w = 0
            text_h = self._font.size(display_text)[1]
            for line in lines:
                text_w, text_h = self._font.size(line)
                if text_w > total_w:
                    total_w = text_w
            total_h = len(lines)*text_h

            required_width = total_w+self._alignment_spacing*2
            if self._min_width:
                required_width = max(required_width, self._min_width)
            if self._max_width:
                required_width = min(required_width, self._max_width)
            required_height = total_h+20
            if self._min_height:
                required_height = max(required_height, self._min_height)
            if self._max_height:
                required_height = min(required_height, self._max_height)

            if self._width!=required_width:
                self._width = required_width
                self._needs_redraw = True
            if self._height!=required_height:
                self._height = required_height
                self._needs_redraw = True

        current_visual_state = misc._get_vars(self, _TO_UPDATE)
        if self._needs_redraw or self._last_visual_state!=current_visual_state:
            temp_center = self._rect.center
            self._rect.size = (self._width, self._height)
            self._rect.center = temp_center
            _render_entry_surface(self, is_hovering)

        if self._needs_transform: self._apply_transform()
        draw_rect = self._rect.move(misc._get_offset(self))
        surface.blit(self._cached_surface, draw_rect)

        self._last_text_x = self._local_text_x+draw_rect.x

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

        if is_hovering and not getattr(self, "is_hovered", False):
            self._is_hovered = True
            self.trigger_event(MOUSE_IN)
            if self._tooltip: self._tooltip.show()
            if self.read_only: self.show_copy_icon = True
        elif is_hovering and getattr(self, "is_hovered", False):
            self._is_hovered = True
            self.trigger_event(HOVER)
        elif not is_hovering and getattr(self, "is_hovered", False):
            self._is_hovered = False
            self.trigger_event(MOUSE_OUT)
            if self._tooltip: self._tooltip.hide()
            if self.read_only: self.show_copy_icon = False

    def _react(self, event: pygame.Event | None = None) -> None:
        """
        Internally used to react to events.

        Args:
            event (pygame.Event, optional): The event to react to.
        """
        if self._state!="enabled" or not self._visible:
            self._pressed = False
            self._focused = False
            self._pressed_copy_button = False
            return
        display_text = self.get_display_text()
        is_inside = misc._is_point_over_widget(self, pygame.mouse.get_pos())

        def get_idx_at_mouse(mouse_x: int) -> int:
            """
            Internally used to get the index position where the mouse currently is.

            Args:
                 mouse_x (int): The x-coordinate of the mouse.

            Returns:
                 int: The index position where the mouse currently is.
            """
            curr_x = self._last_text_x
            for i, char in enumerate(display_text):
                char_w = self._font.size(char)[0]
                if mouse_x < curr_x+char_w/2: return i
                curr_x += char_w
            return min(len(display_text), len(self._text))

        if event:
            if event.type in (pygame.MOUSEBUTTONDOWN, pygame.MOUSEBUTTONUP) and event.button==1 and self._copy_button_rect is not None:
                draw_topleft = self._rect.move(misc._get_offset(self)).topleft
                local_mouse_x, local_mouse_y = event.pos[0]-draw_topleft[0]+0.5, event.pos[1]-draw_topleft[1]+0.5
                corner_dx = local_mouse_x-min(max(local_mouse_x, self._copy_button_rect.left+self._copy_button_radius), self._copy_button_rect.right-self._copy_button_radius)
                corner_dy = local_mouse_y-min(max(local_mouse_y, self._copy_button_rect.top+self._copy_button_radius), self._copy_button_rect.bottom-self._copy_button_radius)
                on_copy_button = is_inside and self._copy_button_rect.collidepoint(local_mouse_x, local_mouse_y) and corner_dx**2+corner_dy**2 <= self._copy_button_radius**2
            else: on_copy_button = False
            if event.type==pygame.MOUSEBUTTONDOWN and event.button==1 and on_copy_button: self._pressed_copy_button = True
            elif event.type==pygame.MOUSEBUTTONUP and event.button==1 and self._pressed_copy_button:
                self._pressed_copy_button = False
                if on_copy_button:
                    pygame.scrap.put_text(self._text)
                    self.trigger_event(COPY)
            elif event.type==pygame.MOUSEBUTTONDOWN and event.button==1:
                if is_inside:
                    self.trigger_event(PRESS)
                if not self._focused:
                    self.trigger_event(FOCUS_IN)
                if is_inside:
                    self._pressed = True
                    idx = get_idx_at_mouse(event.pos[0])
                    # This somehow has to be redone because """return min(len(display_text), len(self._text))""" doesn't work
                    self._cursor_position = min(len(self._text), idx)
                    self._selection_anchor = idx
                    self._selected_text = None
                    if not self._focused:
                        self._focused = True
                    self.reset_cursor_blink()
                else:
                    if self._focused:
                        self.trigger_event(FOCUS_OUT)
                    self._focused = False
            elif event.type==pygame.MOUSEBUTTONUP and event.button==1:
                if self._pressed:
                    self.trigger_event(RELEASE)
                self._pressed = False
                self._selection_anchor = None
            elif event.type==pygame.MOUSEMOTION and self._pressed:
                if self._selection_anchor is not None:
                    self._cursor_position = get_idx_at_mouse(event.pos[0])
                    self.text_select(self._selection_anchor, self._cursor_position)
                    self.reset_cursor_blink()
            elif event.type==pygame.KEYDOWN:
                if self._focused:
                    _process_key_action(self, event.key, event.unicode)
                    self._held_key_info = (event.key, event.unicode)
                    self._next_repeat_time = pygame.time.get_ticks()+self._repeat_delay
                misc._trigger_key_bindings(self, event)
            elif event.type==pygame.KEYUP:
                if self._held_key_info and event.key==self._held_key_info[0]:
                    self._held_key_info = None


def _process_key_action(entry: Entry, key: int, unicode_char: str) -> None:
    """
    Internally used to handle a single keydown/repeat action for an entry, covering
    cursor movement, selection, clipboard shortcuts, deletion, and character insertion.

    Args:
        entry (Entry): The entry receiving the key action.
        key (int): The pygame key constant that was pressed.
        unicode_char (str): The Unicode character produced by the key press, if any.
    """
    is_linux = sys.platform.startswith("linux")
    mods = pygame.key.get_mods()
    ctrl = (mods & pygame.KMOD_CTRL) or (mods & pygame.KMOD_META)
    shift = mods & pygame.KMOD_SHIFT
    entry.reset_cursor_blink()
    if key in (pygame.K_LEFT, pygame.K_RIGHT, pygame.K_HOME, pygame.K_END):
        if shift and entry.selected_text is None:
            entry.selection_anchor = entry.cursor_position
        if key==pygame.K_LEFT:
            entry.cursor_position = max(0, entry.cursor_position-1)
        elif key==pygame.K_RIGHT:
            entry.cursor_position = min(len(entry.text), entry.cursor_position+1)
        elif key==pygame.K_HOME:
            entry.cursor_position = 0
        elif key==pygame.K_END:
            entry.cursor_position = len(entry.text)
        if shift:
            entry.text_select(entry.selection_anchor, entry.cursor_position)
        else:
            entry.selected_text = None
            entry.selection_anchor = None
        return
    if ctrl:
        if not is_linux or shift:
            if key==pygame.K_c:
                entry.text_copy()
                entry.trigger_event(COPY)
            elif key==pygame.K_v:
                if not entry.read_only:
                    entry.text_paste()
                    entry.trigger_event(PASTE)
            elif key==pygame.K_x:
                if not entry.read_only:
                    entry.text_cut()
                    entry.trigger_event(CUT)
        if key==pygame.K_a:
            entry.selection_anchor = 0
            entry.cursor_position = len(entry.text)
            entry.text_select(position_end=len(entry.text))
            entry.trigger_event(SELECT_ALL)
        return
    if not entry.read_only:
        if key==pygame.K_BACKSPACE:
            if entry.selected_text:
                entry.text_delete(*entry.selected_text)
                entry.selected_text = None
            elif entry.cursor_position > 0: entry.text_delete(entry.cursor_position-1, entry.cursor_position)
            entry.trigger_event(BACKSPACE)
            return
        elif key==pygame.K_DELETE:
            if entry.selected_text:
                entry.text_delete(*entry.selected_text)
                entry.selected_text = None
            elif entry.cursor_position < len(entry.text): entry.text_delete(entry.cursor_position, entry.cursor_position+1)
            entry.trigger_event(DELETE)
            return
        elif unicode_char.isprintable() and unicode_char!="":
            if entry.selected_text:
                entry.text_delete(*entry.selected_text)
                entry.selected_text = None
            entry.text_insert(unicode_char, entry.cursor_position)
            entry.trigger_event(TYPING)


def _render_entry_surface(entry: Entry, is_hovering: bool) -> None:
    """
    Internally used to draw the entry surface once and cache it.

    Args:
        entry (Entry): the widget to render the surface for
        is_hovering (bool): whether the mouse is hovering over the widget
    """
    if entry.state=="enabled":
        if entry.pressed and is_hovering:
            text_color = entry.active_pressed_text_color
            bg_color = entry.active_pressed_background_color
            brd_color = entry.active_pressed_border_color
        elif is_hovering:
            text_color = entry.active_hover_text_color
            bg_color = entry.active_hover_background_color
            brd_color = entry.active_hover_border_color
        else:
            text_color = entry.active_unpressed_text_color
            bg_color = entry.active_unpressed_background_color
            brd_color = entry.active_unpressed_border_color
        selection_color = entry.selection_color
    else:
        if is_hovering:
            text_color = entry.disabled_hover_text_color
            bg_color = entry.disabled_hover_background_color
            brd_color = entry.disabled_hover_border_color
        else:
            text_color = entry.disabled_unpressed_text_color
            bg_color = entry.disabled_unpressed_background_color
            brd_color = entry.disabled_unpressed_border_color
        selection_color = entry.disabled_selection_color
    base_width = entry._width
    base_height = entry._height
    cached = pygame.Surface((base_width, base_height), pygame.SRCALPHA)
    local_rect = pygame.Rect(0, 0, base_width, base_height)
    if not entry.hide_background:
        pygame.draw.rect(
            cached, bg_color, local_rect, border_top_left_radius=entry.top_left_corner_radius,
            border_top_right_radius=entry.top_right_corner_radius,
            border_bottom_left_radius=entry.bottom_left_corner_radius,
            border_bottom_right_radius=entry.bottom_right_corner_radius
        )
    if not entry.hide_border and entry.border_thickness > 0:
        pygame.draw.rect(
            cached, brd_color, local_rect, width=entry.border_thickness,
            border_top_left_radius=entry.top_left_corner_radius,
            border_top_right_radius=entry.top_right_corner_radius,
            border_bottom_left_radius=entry.bottom_left_corner_radius,
            border_bottom_right_radius=entry.bottom_right_corner_radius
        )
    clip_rect = local_rect.inflate(-4, -4)
    cached.set_clip(clip_rect)
    ascent = entry.font.get_ascent()
    descent = abs(entry.font.get_descent())
    optical_centre_offset = ascent-(ascent-descent)//2
    surf_top = local_rect.centery-optical_centre_offset
    surf_top = max(local_rect.top, min(local_rect.bottom-entry.font.get_height(), surf_top))
    display_text = entry.get_display_text()
    drawn_stretched = False
    if not entry.hide_text and entry.alignment=="stretched" and len(display_text) > 1 and not entry.auto_size:
        total_char_width = sum(entry.font.render(char, True, text_color).get_width() for char in display_text)
        available_width = local_rect.width-(entry.alignment_spacing*2)
        if available_width > total_char_width:
            drawn_stretched = True
            spacing = (available_width-total_char_width)/(len(display_text)-1)
            current_x = local_rect.left+entry.alignment_spacing
            for char in display_text:
                char_surf = entry.font.render(char, True, text_color)
                char_surf.set_alpha(text_color[3])
                cached.blit(char_surf, (current_x, surf_top))
                current_x += char_surf.get_width()+spacing
    if not drawn_stretched:
        text_surf = entry.font.render(display_text, True, text_color)
        text_surf.set_alpha(text_color[3])
        text_rect = text_surf.get_rect()
        visible_left = local_rect.left+entry.alignment_spacing
        visible_right = local_rect.right-entry.alignment_spacing
        visible_width = visible_right-visible_left
        cursor_x_rel = entry.font.size(display_text[:entry.cursor_position])[0]
        if entry.auto_size: entry.scroll_offset = 0
        if text_rect.width > visible_width and not entry.auto_size:
            text_rect.topleft = (visible_left+entry.scroll_offset, surf_top)
            cursor_screen_x = text_rect.x+cursor_x_rel
            if cursor_screen_x > visible_right: entry.scroll_offset -= (cursor_screen_x-visible_right)
            elif cursor_screen_x < visible_left: entry.scroll_offset += (visible_left-cursor_screen_x)
            min_scroll = visible_width-text_rect.width
            max_scroll = 0
            entry.scroll_offset = max(min_scroll, min(max_scroll, entry.scroll_offset))
            text_rect.x = visible_left+entry.scroll_offset
        else:
            entry.scroll_offset = 0
            if entry.alignment=="left": text_rect.topleft = (visible_left, surf_top)
            elif entry.alignment=="right": text_rect.topright = (visible_right, surf_top)
            else: text_rect.topleft = (local_rect.centerx-text_rect.width//2, surf_top)
        if entry.selected_text and entry.selected_text[0]!=entry.selected_text[1]:
            start_idx = min(entry.selected_text)
            end_idx = max(entry.selected_text)
            sel_start_x = entry.font.size(display_text[:start_idx])[0]
            sel_end_x = entry.font.size(display_text[:end_idx])[0]
            highlight_rect = pygame.Rect(text_rect.x+sel_start_x, text_rect.top, sel_end_x-sel_start_x, text_rect.height)
            if not entry.hide_selection:
                sel_surf = pygame.Surface((highlight_rect.width, highlight_rect.height), pygame.SRCALPHA)
                sel_surf.fill(selection_color)
                cached.blit(sel_surf, highlight_rect)
                pygame.draw.rect(cached, selection_color, highlight_rect)
        if not entry.hide_text:
            cached.blit(text_surf, text_rect)
        has_selection = entry.selected_text and entry.selected_text[0]!=entry.selected_text[1]
        if entry.focused and entry.state=="enabled" and not has_selection:
            if entry.cursor_visible:
                line_x = text_rect.x+cursor_x_rel
                if visible_left-2 <= line_x <= visible_right+2:
                    cursor_surf = entry.font.render(entry.blinking_cursor, True, text_color)
                    cursor_surf.set_alpha(text_color[3])
                    cursor_rect = cursor_surf.get_rect(center=(line_x, text_rect.centery))
                    cached.blit(cursor_surf, cursor_rect)
        entry.local_text_x = text_rect.x
    if entry.read_only and entry.copy_icon_alpha > 0 and entry.state=="enabled":
        raw_width, raw_height = entry._copy_icon.get_size()
        scale_factor = min(base_width/raw_width, base_height/raw_height)/2
        copy_icon = pygame.transform.scale(entry._copy_icon, (max(1, int(raw_width*scale_factor)), max(1, int(raw_height*scale_factor))))
        padding = max(2, copy_icon.get_width()//5)
        highlight_rect = pygame.Rect(0, 0, copy_icon.get_width()+padding*2, copy_icon.get_height()+padding*2)
        edge_gap = (base_height-highlight_rect.height)/2
        highlight_rect.midright = (base_width-edge_gap, local_rect.centery)
        copy_icon_rect = copy_icon.get_rect(center=highlight_rect.center)
        draw_topleft = entry._rect.move(misc._get_offset(entry)).topleft
        mouse_x, mouse_y = pygame.mouse.get_pos()
        entry._copy_button_rect = highlight_rect
        outer_radius = min(entry.top_right_corner_radius, entry.bottom_right_corner_radius, base_height/2)
        corner_radius = outer_radius-edge_gap
        # my idea was that entries with a weird ratio should have a different formula to calculate the corner_radius because it would've been 0 otherwise
        if corner_radius < 5: corner_radius = max(outer_radius-edge_gap, highlight_rect.height/4)/2
        entry.copy_button_radius = min(corner_radius, highlight_rect.width/3, highlight_rect.height/3)
        local_mouse_x, local_mouse_y = mouse_x-draw_topleft[0]+0.5, mouse_y-draw_topleft[1]+0.5
        corner_dx = local_mouse_x-min(max(local_mouse_x, highlight_rect.left+entry._copy_button_radius), highlight_rect.right-entry._copy_button_radius)
        corner_dy = local_mouse_y-min(max(local_mouse_y, highlight_rect.top+entry._copy_button_radius), highlight_rect.bottom-entry._copy_button_radius)
        icon_hovered = is_hovering and highlight_rect.collidepoint(local_mouse_x, local_mouse_y) and corner_dx**2+corner_dy**2 <= entry._copy_button_radius**2
        alpha = int(entry.copy_icon_alpha)
        t = alpha/255
        style = entry._copy_icon_animation_style
        highlight_scale = t if style=="expand" else 1
        draw_highlight = pygame.Rect(0, 0, max(1, int(highlight_rect.width*highlight_scale)), max(1, int(highlight_rect.height*highlight_scale)))
        draw_highlight.center = highlight_rect.center
        if style=="slide": draw_highlight.x += int((1-t)*highlight_rect.width)
        highlight_surface = pygame.Surface(draw_highlight.size, pygame.SRCALPHA)
        if icon_hovered and entry._pressed_copy_button: highlight_color = entry.active_pressed_copy_highlight_color
        elif icon_hovered and not entry._pressed_copy_button: highlight_color = entry.active_hover_copy_highlight_color
        else: highlight_color = entry.active_unpressed_copy_highlight_color
        pygame.draw.rect(highlight_surface, highlight_color, highlight_surface.get_rect(), border_radius=int(corner_radius*highlight_scale))
        icon = copy_icon
        if style=="unfold": icon = pygame.transform.scale(icon, (max(1, int(icon.get_width()*t)), icon.get_height()))
        if style=="pop": icon = pygame.transform.scale(icon, (max(1, int(icon.get_width()*t)), max(1, int(icon.get_height()*t))))
        icon_rect = icon.get_rect(center=copy_icon_rect.center)
        if style=="slide": icon_rect.x += int((1-t)*highlight_rect.width)
        highlight_surface.set_alpha(alpha)
        icon.set_alpha(alpha)
        cached.blit(highlight_surface, draw_highlight)
        cached.blit(icon, icon_rect)
    else: entry._copy_button_rect = None
    cached.set_clip(None)
    entry.original_surface = cached
    entry._last_visual_state = misc._get_vars(entry, _TO_UPDATE)
    entry._needs_redraw = entry.read_only and entry.show_copy_icon
    entry._needs_transform = True