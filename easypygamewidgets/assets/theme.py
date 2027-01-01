# theme.py
# by Phil Munzke
# https://github.com/PhilMunzke/easypygamewidgets
"""Theme system for styling widgets globally or per widget type. Themes are stored in JSON files."""

import colorsys
import functools
import inspect
import json
import os
import pathlib
import sys
from typing import Callable, ParamSpec, TypeVar, cast

from .. import misc
from ..easing import ease_in_out_sine, ease_out_sine
from ..font import default_font, tooltip_font, timekeeper_font
from ..misc import _normalize_color as nc

_parameters = ParamSpec("_parameters")
_return_type = TypeVar("_return_type")

_accent = None
_ACCENT_DEFAULTS: dict[str, tuple[int, int, int, int]] = {
    "active_unpressed_indicator_color": (255, 255, 255, 255),
    "disabled_unpressed_indicator_color": (150, 150, 150, 255),
    "active_hover_indicator_color": (255, 255, 255, 255),
    "disabled_hover_indicator_color": (150, 150, 150, 255),
    "active_pressed_indicator_color": (200, 200, 200, 255),

    "selection_color": (0, 120, 215, 255),
    "disabled_selection_color": (32, 106, 163, 255),

    "active_unpressed_used_background_color": (40, 40, 40, 255),
    "disabled_unpressed_used_background_color": (20, 20, 20, 255),
    "active_hover_used_background_color": (40, 40, 40, 255),
    "disabled_hover_used_background_color": (20, 20, 20, 255),
    "active_pressed_used_background_color": (40, 40, 40, 255),
    "active_unpressed_dot_color": (255, 255, 255, 255),
    "disabled_unpressed_dot_color": (150, 150, 150, 255),
    "active_hover_dot_color": (255, 255, 255, 255),
    "disabled_hover_dot_color": (150, 150, 150, 255),
    "active_pressed_dot_color": (200, 200, 200, 255),
}
_accent_keys: set[str] = set(_ACCENT_DEFAULTS)
_ACCENT_BASE: dict[str, str] = {
    "active_hover_indicator_color": "active_unpressed_indicator_color",
    "active_pressed_indicator_color": "active_unpressed_indicator_color",
    "disabled_selection_color": "selection_color",
    "disabled_unpressed_used_background_color": "active_unpressed_used_background_color",
    "active_hover_used_background_color": "active_unpressed_used_background_color",
    "disabled_hover_used_background_color": "active_unpressed_used_background_color",
    "active_pressed_used_background_color": "active_unpressed_used_background_color",
    "disabled_unpressed_dot_color": "active_unpressed_dot_color",
    "active_hover_dot_color": "active_unpressed_dot_color",
    "disabled_hover_dot_color": "active_unpressed_dot_color",
    "active_pressed_dot_color": "active_unpressed_dot_color",
}


def _themed(func: Callable[_parameters, _return_type]) -> Callable[_parameters, _return_type]:
    """
    Internally used to apply theme settings to a widget upon creation unless it's set manually.

    Args:
        func (Callable): the callable to wrap

    Returns:
        Callable: the wrapped function
    """
    sig = inspect.signature(func)
    theme_param_names = [name for name in sig.parameters if name in _style_dic]
    widget_name = func.__qualname__.split(".")[0]

    @functools.wraps(func)
    def _wrapper(*args: _parameters.args, **kwargs: _parameters.kwargs) -> _return_type:
        """
        The wrapper function that applies theme settings to a widget.

        Args:
            *args: the arguments to pass to the callable
            **kwargs: the keyword arguments to pass to the callable

        Returns:
            Callable: the wrapped function
        """
        bound = sig.bind_partial(*args, **kwargs)
        possible_overrides = _widget_style_dic.get(widget_name, {})
        accent_bound = []
        for name in theme_param_names:
            if name not in bound.arguments:
                if name in possible_overrides:
                    kwargs[name] = possible_overrides[name]
                else:
                    kwargs[name] = _style_dic[name]
                    if name in _accent_keys: accent_bound.append(name)
        result = func(*args, **kwargs)
        if accent_bound and args:
            try: args[0]._accent_bound = tuple(accent_bound)
            except AttributeError: pass
        return result

    return _wrapper


_widget_style_dic: dict[str, dict] = {
    "Combobox": {
        "min_width": 250
    },
    "Entry": {
        "min_width": 250
    },
    "Dialog": {
        "layer": 2000
    },
    "Label": {
        "active_hover_background_color": None,
        "active_hover_border_color": None,
        "active_pressed_background_color": None,
        "active_pressed_border_color": None,
        "active_unpressed_background_color": None,
        "active_unpressed_border_color": None,
        "disabled_hover_background_color": None,
        "disabled_hover_border_color": None,
        "disabled_unpressed_background_color": None,
        "disabled_unpressed_border_color": None
    },
    "ParticleSprayer": {
        "spraying": True,
        "repeated_spraying": True,
        "particle_interpolate": True,
        "particle_color": (255, 255, 255, 255),
        "particle_texture": None,
        "particle_amount": 5,
        "particle_speed": 3,
        "particle_duration": 60,
        "particle_size": 5,
        "particle_rotation": 0,
        "particle_gravity": 1,
        "particle_direction": 180,
        "particle_alpha_keyframes": [(1.0, 0, 10)],
        "particle_avoid_mouse": False,
        "particle_mouse_radius": 80,
        "particle_physics": False,
        "bounce_restitution": 2,
        "bounce_damping": 4,
        "particle_blend_mode": 0,
        "particle_split_effect": False,
        "particle_split_effect_recursion_amount": 3,
        "particle_split_effect_color": (255, 255, 255, 255),
        "particle_split_effect_texture": None,
        "particle_split_effect_amount": 5,
        "particle_split_effect_speed": 3,
        "particle_split_duration": 60,
        "particle_split_effect_size": 5,
        "particle_split_rotation": 0,
        "particle_split_effect_gravity": 1,
        "particle_split_effect_direction": 180,
        "particle_split_effect_alpha_keyframes": [(1.0, 0, 10)],
        "particle_split_effect_avoid_mouse": False,
        "particle_split_effect_physics": False
    },
    "Slider": {
        "active_pressed_text_color": (255, 255, 255, 255)
    },
    "Surface": {
        "alpha_based_collision_system": True
    },
    "Tooltip": {
        "font": tooltip_font,
        "alignment_spacing": 20,
        "active_unpressed_text_color": None,
        "active_unpressed_background_color": None,
        "active_unpressed_border_color": None,
        "disabled_unpressed_text_color": None,
        "disabled_unpressed_background_color": None,
        "disabled_unpressed_border_color": None,
        "active_hover_text_color": None,
        "active_hover_background_color": None,
        "active_hover_border_color": None,
        "disabled_hover_text_color": None,
        "disabled_hover_background_color": None,
        "disabled_hover_border_color": None,
        "active_pressed_text_color": None,
        "active_pressed_background_color": None,
        "active_pressed_border_color": None,
        "visible": False
    },
    "Timekeeper": {
        "active_pressed_text_color": (255, 255, 255, 255),
        "active_hover_background_color": (50, 50, 50, 255),
        "active_pressed_background_color": (50, 50, 50, 255),
        "active_hover_border_color": (100, 100, 100, 255),
        "active_pressed_border_color": (100, 100, 100, 255),
        "font": timekeeper_font
    }
}

_style_dic = {
    # border thickness
    "border_thickness": 0,

    # collision system
    "alpha_based_collision_system": False,

    # corner radius
    "top_left_corner_radius": 17,
    "top_right_corner_radius": 17,
    "bottom_left_corner_radius": 17,
    "bottom_right_corner_radius": 17,

    # cursor
    "active_hover_cursor": None,
    "disabled_hover_cursor": None,
    "active_pressed_cursor": None,

    # font
    "font": default_font,
    "title_font": default_font,
    "description_font": default_font,

    # geometry
    "alignment_spacing": 40,
    "line_spacing": 30,
    "min_width": None,
    "max_width": None,
    "min_height": None,
    "max_height": None,
    "title_line_spacing": 30,
    "description_line_spacing": 30,
    "title_alignment_spacing": 40,
    "description_alignment_spacing": 40,
    "widget_area_padding": 20,
    "widgets_spacing": 20,
    "row_spacing": 10,
    "column_spacing": 10,

    # overlay
    "darken_background_with_alpha": 100,

    # placement
    "anchor_x": "left",
    "anchor_y": "top",
    "layer": 1000,

    # visibility
    "visible": True,

    # widget specific
    # checkbox specific
    "checkbox_indicator_animation": {"rotation": 0, "duration": .2, "easing": ease_in_out_sine, "indicator_points": ((0.15, 0.5), (0.4, 0.8), (0.85, 0.2)), "style": "stroke",
                                     "starting_point": (0, 0)},
    # combobox specific
    "dropdown_animation": {"duration": .2, "easing": ease_in_out_sine, "style": "slide"},
    # dialog specific
    "divider_thickness": 1,
    # entry specific
    "blinking_cursor": "|",
    "blinking_speed": 500,
    "character_limit": None,
    "repeat_delay": 500,
    "repeat_interval": 50,
    "copy_icon": os.path.join(pathlib.Path(__file__).resolve().parent, "entry", "copy.png"),
    "copy_icon_animation": {"duration": .2, "easing": ease_in_out_sine, "style": "fade"},
    # particle sprayer
    "spraying": True,
    "repeated_spraying": True,
    "particle_interpolate": True,
    "particle_color": (255, 255, 255, 255),
    "particle_texture": None,
    "particle_amount": 5,
    "particle_speed": 3,
    "particle_duration": 60,
    "particle_size": 5,
    "particle_rotation": 0,
    "particle_gravity": 1,
    "particle_direction": 180,
    "particle_alpha_keyframes": [(1, 0, 10)],
    "particle_avoid_mouse": False,
    "particle_mouse_radius": 80,
    "particle_physics": False,
    "bounce_restitution": 2,
    "bounce_damping": 4,
    "particle_blend_mode": 0,
    "particle_split_effect": False,
    "particle_split_effect_recursion_amount": 3,
    "particle_split_effect_color": (255, 255, 255, 255),
    "particle_split_effect_texture": None,
    "particle_split_effect_amount": 5,
    "particle_split_effect_speed": 3,
    "particle_split_duration": 60,
    "particle_split_effect_size": 5,
    "particle_split_rotation": 0,
    "particle_split_effect_gravity": 1,
    "particle_split_effect_direction": 180,
    "particle_split_effect_alpha_keyframes": [(1, 0, 10)],
    "particle_split_effect_avoid_mouse": False,
    "particle_split_effect_physics": False,
    # slider specific
    "dot_radius": None,
    "max_extra_dot_radius": None,
    "move_text_with_dot_radius": False,
    "round_display_value": 0,
    "show_full_rounding_of_whole_numbers": False,
    "show_value_when_disabled": False,
    "show_value_when_hovered": True,
    "show_value_when_pressed": True,
    "show_value_when_unpressed": False,
    "trigger_hold_delay": 150,
    "slider_animation": {"duration": .3, "easing": ease_out_sine},
    # surface specific
    "fps": 60,
    "looping": True,
    "playing": False,
    # timekeeper specific
    "show_milliseconds": False,
    "show_seconds": True,
    "show_minutes": False,
    "smart_minutes": True,
    "show_hours": False,
    "smart_hours": True,
    "type_order": ("h", ":", "m", ":", "s", ".", "ms"),
    "time_animation": {"duration": .3, "easing": ease_in_out_sine, "style": "roll"},

    # color
    "active_unpressed_text_color": (255, 255, 255, 255),
    "disabled_unpressed_text_color": (150, 150, 150, 255),
    "active_hover_text_color": (255, 255, 255, 255),
    "disabled_hover_text_color": (150, 150, 150, 255),
    "active_pressed_text_color": (200, 200, 200, 255),
    "active_unpressed_background_color": (50, 50, 50, 255),
    "disabled_unpressed_background_color": (40, 40, 40, 255),
    "active_hover_background_color": (70, 70, 70, 255),
    "disabled_hover_background_color": (40, 40, 40, 255),
    "active_pressed_background_color": (40, 40, 40, 255),
    "active_unpressed_border_color": (100, 100, 100, 255),
    "disabled_unpressed_border_color": (60, 60, 60, 255),
    "active_hover_border_color": (150, 150, 150, 255),
    "disabled_hover_border_color": (60, 60, 60, 255),
    "active_pressed_border_color": (50, 50, 50, 255),

    "active_unpressed_indicator_color": _ACCENT_DEFAULTS["active_unpressed_indicator_color"],
    "disabled_unpressed_indicator_color": _ACCENT_DEFAULTS["disabled_unpressed_indicator_color"],
    "active_hover_indicator_color": _ACCENT_DEFAULTS["active_hover_indicator_color"],
    "disabled_hover_indicator_color": _ACCENT_DEFAULTS["disabled_hover_indicator_color"],
    "active_pressed_indicator_color": _ACCENT_DEFAULTS["active_pressed_indicator_color"],
    "active_unpressed_indicator_background_color": (40, 40, 40, 255),
    "disabled_unpressed_indicator_background_color": (20, 20, 20, 255),
    "active_hover_indicator_background_color": (45, 45, 45, 255),
    "disabled_hover_indicator_background_color": (20, 20, 20, 255),
    "active_pressed_indicator_background_color": (25, 25, 25, 255),

    "active_unpressed_text_dropdown_color": (255, 255, 255, 255),
    "disabled_unpressed_text_dropdown_color": (150, 150, 150, 255),
    "active_hover_text_dropdown_color": (255, 255, 255, 255),
    "disabled_hover_text_dropdown_color": (150, 150, 150, 255),
    "active_pressed_text_dropdown_color": (200, 200, 200, 255),
    "active_unpressed_background_dropdown_color": (50, 50, 50, 255),
    "disabled_unpressed_background_dropdown_color": (40, 40, 40, 255),
    "active_hover_background_dropdown_color": (70, 70, 70, 255),
    "disabled_hover_background_dropdown_color": (40, 40, 40, 255),
    "active_pressed_background_dropdown_color": (40, 40, 40, 255),
    "active_unpressed_border_dropdown_color": (100, 100, 100, 255),
    "disabled_unpressed_border_dropdown_color": (60, 60, 60, 255),
    "active_hover_border_dropdown_color": (150, 150, 150, 255),
    "disabled_hover_border_dropdown_color": (60, 60, 60, 255),
    "active_pressed_border_dropdown_color": (50, 50, 50, 255),

    "active_unpressed_title_color": (255, 255, 255, 255),
    "disabled_unpressed_title_color": (200, 200, 200, 255),
    "active_hover_title_color": (255, 255, 255, 255),
    "disabled_hover_title_color": (200, 200, 200, 255),
    "active_pressed_title_color": (220, 220, 220, 255),
    "active_unpressed_description_color": (200, 200, 200, 255),
    "disabled_unpressed_description_color": (150, 150, 150, 255),
    "active_hover_description_color": (200, 200, 200, 255),
    "disabled_hover_description_color": (150, 150, 150, 255),
    "active_pressed_description_color": (180, 180, 180, 255),
    "active_unpressed_divider_color": (100, 100, 100, 255),
    "disabled_unpressed_divider_color": (60, 60, 60, 255),
    "active_hover_divider_color": (150, 150, 150, 255),
    "disabled_hover_divider_color": (60, 60, 60, 255),
    "active_pressed_divider_color": (50, 50, 50, 255),

    "selection_color": _ACCENT_DEFAULTS["selection_color"],
    "disabled_selection_color": _ACCENT_DEFAULTS["disabled_selection_color"],
    "active_unpressed_copy_highlight_color": (255, 255, 255, 50),
    "active_hover_copy_highlight_color": (255, 255, 255, 70),
    "active_pressed_copy_highlight_color": (255, 255, 255, 30),

    "active_unpressed_shadow_color": (50, 50, 50, 200),
    "disabled_unpressed_shadow_color": (50, 50, 50, 200),
    "active_hover_shadow_color": (50, 50, 50, 200),
    "disabled_hover_shadow_color": (50, 50, 50, 200),
    "active_pressed_shadow_color": (50, 50, 50, 200),
    "active_unpressed_underline_color": None,
    "disabled_unpressed_underline_color": None,
    "active_hover_underline_color": None,
    "disabled_hover_underline_color": None,
    "active_pressed_underline_color": None,
    "active_unpressed_strikethrough_color": None,
    "disabled_unpressed_strikethrough_color": None,
    "active_hover_strikethrough_color": None,
    "disabled_hover_strikethrough_color": None,
    "active_pressed_strikethrough_color": None,

    "active_unpressed_used_background_color": _ACCENT_DEFAULTS["active_unpressed_used_background_color"],
    "disabled_unpressed_used_background_color": _ACCENT_DEFAULTS["disabled_unpressed_used_background_color"],
    "active_hover_used_background_color": _ACCENT_DEFAULTS["active_hover_used_background_color"],
    "disabled_hover_used_background_color": _ACCENT_DEFAULTS["disabled_hover_used_background_color"],
    "active_pressed_used_background_color": _ACCENT_DEFAULTS["active_pressed_used_background_color"],
    "active_unpressed_unused_background_color": (60, 60, 60, 255),
    "disabled_unpressed_unused_background_color": (40, 40, 40, 255),
    "active_hover_unused_background_color": (60, 60, 60, 255),
    "disabled_hover_unused_background_color": (40, 40, 40, 255),
    "active_pressed_unused_background_color": (60, 60, 60, 255),
    "active_unpressed_dot_color": _ACCENT_DEFAULTS["active_unpressed_dot_color"],
    "disabled_unpressed_dot_color": _ACCENT_DEFAULTS["disabled_unpressed_dot_color"],
    "active_hover_dot_color": _ACCENT_DEFAULTS["active_hover_dot_color"],
    "disabled_hover_dot_color": _ACCENT_DEFAULTS["disabled_hover_dot_color"],
    "active_pressed_dot_color": _ACCENT_DEFAULTS["active_pressed_dot_color"],
    "active_unpressed_display_color": (255, 255, 255, 255),
    "disabled_unpressed_display_color": (150, 150, 150, 255),
    "active_hover_display_color": (255, 255, 255, 255),
    "disabled_hover_display_color": (150, 150, 150, 255),
    "active_pressed_display_color": (255, 255, 255, 255)
}


def load_global_theme(path: str | os.PathLike) -> None:
    """
    Load a theme file that contains theme settings for every widget. If a widget supports the specified
    values it'll apply them upon creation.

    Values:
        - border_thickness
        - alpha_based_collision_system
        - every possible anchor attribute
        - every possible color attribute
        - every possible corner_radius attribute
        - every possible cursor attribute
        - darken_background_with_alpha
        - every possible font attribute
        - layer
        - slider dot settings
        - visible
        - every possible spacing, min/max size attribute

    There are two different types of themes.
    1. global themes: These apply to every widget.
    2. widget-specific themes: These apply only to a specific widget type.

    priority order:
        1st set value when creating
        2nd widget-specific theme
        3rd global theme
        4th default value

    Args:
        path (str | os.PathLike): The path to the JSON file.

    Raises:
        ValueError: If the specified path does not exist or is not a valid JSON file.
    """
    path = os.fspath(str(path))
    if not path.endswith(".json"): raise ValueError("The specified path is not a JSON file.")
    if not os.path.exists(path): raise ValueError("The specified path does not exist.")
    with open(path) as f:
        data = json.load(f)
    if not isinstance(data, dict): raise ValueError("The specified path does not use the correct JSON format.")

    widget_blocks = {key: value for key, value in data.items() if isinstance(value, dict)}
    global_data = {key: value for key, value in data.items() if key not in widget_blocks}

    _apply_theme_data(global_data, _style_dic)
    _accent_keys.difference_update(global_data)
    for widget_name, widget_data in widget_blocks.items():
        target = _widget_style_dic.setdefault(widget_name, {})
        _apply_theme_data(widget_data, target)


_COLOR_KEYS: frozenset[str] = frozenset[str](
    {
        "active_unpressed_text_color", "disabled_unpressed_text_color", "active_hover_text_color",
        "disabled_hover_text_color", "active_pressed_text_color",
        "active_unpressed_background_color", "disabled_unpressed_background_color",
        "active_hover_background_color", "disabled_hover_background_color", "active_pressed_background_color",
        "active_unpressed_border_color", "disabled_unpressed_border_color", "active_hover_border_color",
        "disabled_hover_border_color", "active_pressed_border_color",
        "active_unpressed_indicator_color", "disabled_unpressed_indicator_color", "active_hover_indicator_color",
        "disabled_hover_indicator_color", "active_pressed_indicator_color",
        "active_unpressed_indicator_background_color", "disabled_unpressed_indicator_background_color",
        "active_hover_indicator_background_color", "disabled_hover_indicator_background_color",
        "active_pressed_indicator_background_color",
        "active_unpressed_text_dropdown_color", "disabled_unpressed_text_dropdown_color",
        "active_hover_text_dropdown_color", "disabled_hover_text_dropdown_color",
        "active_pressed_text_dropdown_color", "active_unpressed_background_dropdown_color",
        "disabled_unpressed_background_dropdown_color", "active_hover_background_dropdown_color",
        "disabled_hover_background_dropdown_color", "active_pressed_background_dropdown_color",
        "active_unpressed_border_dropdown_color", "disabled_unpressed_border_dropdown_color",
        "active_hover_border_dropdown_color", "disabled_hover_border_dropdown_color",
        "active_pressed_border_dropdown_color",
        "active_unpressed_title_color", "disabled_unpressed_title_color", "active_hover_title_color",
        "disabled_hover_title_color", "active_pressed_title_color",
        "active_unpressed_description_color", "disabled_unpressed_description_color",
        "active_hover_description_color", "disabled_hover_description_color", "active_pressed_description_color",
        "active_unpressed_divider_color", "disabled_unpressed_divider_color", "active_hover_divider_color",
        "disabled_hover_divider_color", "active_pressed_divider_color",
        "selection_color", "disabled_selection_color", "active_unpressed_copy_highlight_color", "active_hover_copy_highlight_color", "active_pressed_copy_highlight_color",
        "active_unpressed_shadow_color", "disabled_unpressed_shadow_color", "active_hover_shadow_color",
        "disabled_hover_shadow_color", "active_pressed_shadow_color",
        "active_unpressed_underline_color", "disabled_unpressed_underline_color", "active_hover_underline_color",
        "disabled_hover_underline_color", "active_pressed_underline_color",
        "active_unpressed_strikethrough_color", "disabled_unpressed_strikethrough_color",
        "active_hover_strikethrough_color", "disabled_hover_strikethrough_color", "active_pressed_strikethrough_color",
        "active_unpressed_used_background_color", "disabled_unpressed_used_background_color",
        "active_hover_used_background_color", "disabled_hover_used_background_color",
        "active_pressed_used_background_color",
        "active_unpressed_unused_background_color", "disabled_unpressed_unused_background_color",
        "active_hover_unused_background_color", "disabled_hover_unused_background_color",
        "active_pressed_unused_background_color",
        "active_unpressed_dot_color", "disabled_unpressed_dot_color", "active_hover_dot_color",
        "disabled_hover_dot_color", "active_pressed_dot_color",
        "active_unpressed_display_color", "disabled_unpressed_display_color", "active_hover_display_color",
        "disabled_hover_display_color", "active_pressed_display_color"
    }
)


def _apply_theme_data(data: dict, target: dict) -> None:
    """
    Internally used to write JSON theme data into a dictionary.

    Args:
        data (dict): the theme settings to write
        target (dict): the target to write the data into
    """
    for key, value in data.items(): target[key] = nc(value) if key in _COLOR_KEYS else value


def _update_accent_color() -> None:
    """
    Internally used to set the accent color that is selected on the OS. This functionality can be disabled with 'easypygamewidgets.disable_custom_accent_color()'.
    NOTE: This only works on Windows for now.
    """
    if sys.platform!="win32": return None

    global _accent
    if misc._disable_custom_accent_color: new_color = None
    else:
        from winrt.windows.ui.viewmanagement import UISettings, UIColorType
        new_color = UISettings().get_color_value(UIColorType.ACCENT)
        new_color = (new_color.r, new_color.g, new_color.b, 255)
    if new_color==_accent: return
    _accent = new_color
    changes = {}
    for key in _accent_keys:
        old_value = nc(cast(tuple[int, int, int, int], _style_dic[key]))
        default = _ACCENT_DEFAULTS[key]
        if new_color is None: value = nc(default)
        else:
            base = _ACCENT_DEFAULTS[_ACCENT_BASE.get(key, key)]
            hue, light, saturation = colorsys.rgb_to_hls(*(c/255 for c in new_color[:3]))
            base_light, base_saturation = colorsys.rgb_to_hls(*(c/255 for c in base[:3]))[1:]
            key_light, key_saturation = colorsys.rgb_to_hls(*(c/255 for c in default[:3]))[1:]
            light = min(1, max(0, light+key_light-base_light))
            saturation = min(1, max(0, saturation+key_saturation-base_saturation))
            red, green, blue = colorsys.hls_to_rgb(hue, light, saturation)
            value = nc((round(red*255), round(green*255), round(blue*255), new_color[3]))
        _style_dic[key] = value
        changes[key] = (old_value, value)
    for widget in misc._all_widgets:
        bound = getattr(widget, "_accent_bound", None)
        if not bound: continue
        for key in bound:
            if key not in changes: continue
            old_value, new_value = changes[key]
            if getattr(widget, f"_{key}", None)==old_value:
                setattr(widget, f"_{key}", new_value)
                widget._needs_redraw = True


_update_accent_color()