# AttributeHints.py
# by Phil Munzke
# https://github.com/PhilMunzke/easypygamewidgets
"""
This file contains type hints for the easypygamewidgets library.
They're used for the config and configure commands on widgets.
"""

from __future__ import annotations

import os
from collections.abc import Callable, Iterable
from typing import Any, TYPE_CHECKING, TypedDict

import pygame

from easypygamewidgets.assets.epw_types import color

if TYPE_CHECKING:
    from easypygamewidgets import Widget
    import easypygamewidgets


class BindingConfig(TypedDict):
    """AttributeHints for Bindings"""
    command: Callable | None
    require_hover: bool


class AnimatableAttributes(TypedDict, total=False):
    """AttributeHints for AnimatableAttributes"""
    scale: float | int
    rotation: float | int
    offset_x: float | int
    offset_y: float | int
    opacity: int


class ButtonConfig(TypedDict, total=False):
    """AttributeHints for Buttons"""
    bindings: dict[str, BindingConfig]
    width: int
    height: int
    screen: easypygamewidgets.Screen
    state: str
    auto_size: bool
    text: str
    active_unpressed_text_color: color
    disabled_unpressed_text_color: color
    active_hover_text_color: color
    disabled_hover_text_color: color
    active_pressed_text_color: color
    active_unpressed_background_color: color
    disabled_unpressed_background_color: color
    active_hover_background_color: color
    disabled_hover_background_color: color
    active_pressed_background_color: color
    active_unpressed_border_color: color
    disabled_unpressed_border_color: color
    active_hover_border_color: color
    disabled_hover_border_color: color
    active_pressed_border_color: color
    border_thickness: int
    hide_text: bool
    hide_background: bool
    hide_border: bool
    active_hover_cursor: pygame.Cursor | int | None
    disabled_hover_cursor: pygame.Cursor | int | None
    active_pressed_cursor: pygame.Cursor | int | None
    cursors: dict[str, pygame.Cursor]
    font: pygame.font.Font | pygame.font.SysFont
    alignment: str
    alignment_spacing: int
    command: Callable | None
    top_left_corner_radius: int
    top_right_corner_radius: int
    bottom_left_corner_radius: int
    bottom_right_corner_radius: int
    layer: int
    tooltip: easypygamewidgets.Tooltip
    line_spacing: int
    min_width: int
    max_width: int
    min_height: int
    max_height: int
    alpha_based_collision_system: bool
    anchor_x: str
    anchor_y: str
    visible: bool
    data: Any
    x: int
    y: int
    alive: bool
    pressed: bool
    rect: pygame.Rect
    original_cursor: pygame.Cursor | int
    is_hovered: bool
    last_visual_state: tuple[bool, bool]
    needs_redraw: bool
    cached_surface: pygame.Surface
    needs_transform: bool
    original_surface: pygame.Surface
    scale: float | int
    rotation: float | int
    offset_x: float | int
    offset_y: float | int
    opacity: int
    dialog: easypygamewidgets.Dialog | None


class CheckboxConfig(TypedDict, total=False):
    """AttributeHints for Checkboxes"""
    bindings: dict[str, BindingConfig]
    width: int
    height: int
    screen: easypygamewidgets.Screen
    state: str
    auto_size: bool
    text: str
    checked: bool
    indicator_progress: float | int
    indicator_rotation: int
    indicator_duration: float | int
    indicator_easing: Callable
    indicator_style: str
    indicator_points: Iterable[float | int]
    indicator_start: Iterable[float | int]
    active_unpressed_text_color: color
    disabled_unpressed_text_color: color
    active_hover_text_color: color
    disabled_hover_text_color: color
    active_pressed_text_color: color
    active_unpressed_background_color: color
    disabled_unpressed_background_color: color
    active_hover_background_color: color
    disabled_hover_background_color: color
    active_pressed_background_color: color
    active_unpressed_border_color: color
    disabled_unpressed_border_color: color
    active_hover_border_color: color
    disabled_hover_border_color: color
    active_pressed_border_color: color
    active_unpressed_indicator_color: color
    disabled_unpressed_indicator_color: color
    active_hover_indicator_color: color
    disabled_hover_indicator_color: color
    active_pressed_indicator_color: color
    active_unpressed_indicator_background_color: color
    disabled_unpressed_indicator_background_color: color
    active_hover_indicator_background_color: color
    disabled_hover_indicator_background_color: color
    active_pressed_indicator_background_color: color
    border_thickness: int
    hide_text: bool
    hide_background: bool
    hide_border: bool
    active_hover_cursor: pygame.Cursor | int | None
    disabled_hover_cursor: pygame.Cursor | int | None
    active_pressed_cursor: pygame.Cursor | int | None
    cursors: dict[str, pygame.Cursor]
    font: pygame.font.Font | pygame.font.SysFont
    alignment: str
    alignment_spacing: int
    command: Callable | None
    check_command: Callable | None
    uncheck_command: Callable | None
    top_left_corner_radius: int
    top_right_corner_radius: int
    bottom_left_corner_radius: int
    bottom_right_corner_radius: int
    layer: int
    tooltip: easypygamewidgets.Tooltip
    line_spacing: int
    min_width: int
    max_width: int
    min_height: int
    max_height: int
    alpha_based_collision_system: bool
    anchor_x: str
    anchor_y: str
    visible: bool
    data: Any
    x: int
    y: int
    alive: bool
    pressed: bool
    rect: pygame.Rect
    original_cursor: pygame.Cursor | int
    is_hovered: bool
    last_visual_state: tuple[bool, bool]
    needs_redraw: bool
    cached_surface: pygame.Surface
    needs_transform: bool
    original_surface: pygame.Surface
    scale: float | int
    rotation: float | int
    offset_x: float | int
    offset_y: float | int
    opacity: int
    dialog: easypygamewidgets.Dialog | None


class ComboboxConfig(TypedDict, total=False):
    """AttributeHints for Comboboxes"""
    screen: easypygamewidgets.Screen
    state: str
    auto_size: bool
    width: int
    height: int
    placeholder_text: str
    text: str
    character_limit: int | None
    show: str
    values: Iterable[Any] | None
    max_dropdown_items: int
    floating_dropdown: bool
    dropdown_offset: Iterable[int]
    casesensitive: bool
    dropdown_spacing: int
    dropdown_alignment: str
    dropdown_alignment_spacing: int
    dropdown_alpha: int
    dropdown_animation_style: str
    dropdown_animation_duration: float | int
    dropdown_animation_easing: Callable
    active_unpressed_text_color: color
    disabled_unpressed_text_color: color
    active_hover_text_color: color
    disabled_hover_text_color: color
    active_pressed_text_color: color
    active_unpressed_background_color: color
    disabled_unpressed_background_color: color
    active_hover_background_color: color
    disabled_hover_background_color: color
    active_pressed_background_color: color
    active_unpressed_border_color: color
    disabled_unpressed_border_color: color
    active_hover_border_color: color
    disabled_hover_border_color: color
    active_pressed_border_color: color
    selection_color: color
    disabled_selection_color: color
    active_unpressed_text_dropdown_color: color
    disabled_unpressed_text_dropdown_color: color
    active_hover_text_dropdown_color: color
    disabled_hover_text_dropdown_color: color
    active_pressed_text_dropdown_color: color
    active_unpressed_background_dropdown_color: color
    disabled_unpressed_background_dropdown_color: color
    active_hover_background_dropdown_color: color
    disabled_hover_background_dropdown_color: color
    active_pressed_background_dropdown_color: color
    active_unpressed_border_dropdown_color: color
    disabled_unpressed_border_dropdown_color: color
    active_hover_border_dropdown_color: color
    disabled_hover_border_dropdown_color: color
    active_pressed_border_dropdown_color: color
    border_thickness: int
    hide_text: bool
    hide_background: bool
    hide_border: bool
    hide_selection: bool
    hide_dropdown_text: bool
    hide_dropdown_background: bool
    hide_dropdown_border: bool
    active_hover_cursor: pygame.Cursor | int | None
    disabled_hover_cursor: pygame.Cursor | int | None
    active_pressed_cursor: pygame.Cursor | int | None
    cursors: dict[str, pygame.Cursor]
    blinking_cursor: str
    blinking_speed: int
    font: pygame.font.Font | pygame.font.SysFont
    alignment: str
    alignment_spacing: int
    top_left_corner_radius: int
    top_right_corner_radius: int
    bottom_left_corner_radius: int
    bottom_right_corner_radius: int
    repeat_delay: int
    repeat_interval: int
    layer: int
    line_spacing: int
    tooltip: easypygamewidgets.Tooltip
    min_width: int
    max_width: int
    min_height: int
    max_height: int
    alpha_based_collision_system: bool
    anchor_x: str
    anchor_y: str
    visible: bool
    data: Any
    x: int
    y: int
    alive: bool
    pressed: bool
    rect: pygame.Rect
    original_cursor: pygame.Cursor | int
    selected_text: str
    focused: bool
    cursor_position: int
    scroll_offset: int
    selection_anchor: int
    last_text_x: int
    held_key_info: tuple[int, str]
    next_repeat_time: int
    cursor_visible: bool
    last_blink_time: int
    bindings: dict[str, BindingConfig]
    is_hovered: bool
    last_visual_state: tuple[bool, bool]
    needs_redraw: bool
    cached_surface: pygame.Surface
    local_text_x: int
    dropdown_open: bool
    dropdown_alpha: int
    dropdown_hovered: bool
    filtering: bool
    highlight: int
    dropdown_scroll: int
    last_text: str
    draw_rect: pygame.Rect
    dropdown_above: bool
    list_local: pygame.Rect | None
    needs_transform: bool
    original_surface: pygame.Surface
    scale: float | int
    rotation: float | int
    offset_x: float | int
    offset_y: float | int
    opacity: int
    dialog: easypygamewidgets.Dialog | None


class DialogConfig(TypedDict, total=False):
    """AttributeHints for Dialoges"""
    screen: easypygamewidgets.Screen
    state: str
    auto_size: bool
    width: int
    height: int
    title: str
    description: str
    require_value: bool
    widgets: list[easypygamewidgets.Button | easypygamewidgets.Checkbox | easypygamewidgets.Dialog |
                  easypygamewidgets.Entry | easypygamewidgets.Label | easypygamewidgets.Slider |
                  easypygamewidgets.Surface | easypygamewidgets.Timekeeper | easypygamewidgets.Tooltip]
    widgets_spacing: int
    widget_alignment: str
    active_unpressed_title_color: color
    disabled_unpressed_title_color: color
    active_hover_title_color: color
    disabled_hover_title_color: color
    active_pressed_title_color: color
    active_unpressed_description_color: color
    disabled_unpressed_description_color: color
    active_hover_description_color: color
    disabled_hover_description_color: color
    active_pressed_description_color: color
    active_unpressed_background_color: color
    disabled_unpressed_background_color: color
    active_hover_background_color: color
    disabled_hover_background_color: color
    active_pressed_background_color: color
    active_unpressed_border_color: color
    disabled_unpressed_border_color: color
    active_hover_border_color: color
    disabled_hover_border_color: color
    active_pressed_border_color: color
    active_unpressed_divider_color: color
    disabled_unpressed_divider_color: color
    active_hover_divider_color: color
    disabled_hover_divider_color: color
    active_pressed_divider_color: color
    border_thickness: int
    divider_thickness: int
    darken_background_with_alpha: int
    hide_text: bool
    hide_background: bool
    hide_border: bool
    active_hover_cursor: pygame.Cursor | int | None
    disabled_hover_cursor: pygame.Cursor | int | None
    active_pressed_cursor: pygame.Cursor | int | None
    cursors: dict[str, pygame.Cursor]
    title_font: pygame.font.Font | pygame.font.SysFont
    title_alignment: str
    title_alignment_spacing: int
    description_font: pygame.font.Font | pygame.font.SysFont
    description_alignment: str
    description_alignment_spacing: int
    top_left_corner_radius: int
    top_right_corner_radius: int
    bottom_left_corner_radius: int
    bottom_right_corner_radius: int
    layer: int
    title_line_spacing: int
    description_line_spacing: int
    widget_area_padding: int
    min_width: int
    max_width: int
    min_height: int
    max_height: int
    alpha_based_collision_system: bool
    anchor_x: str
    anchor_y: str
    visible: bool
    data: Any
    x: int
    y: int
    alive: bool
    pressed: bool
    rect: pygame.Rect
    original_cursor: pygame.Cursor | int
    is_hovered: bool
    last_visual_state: tuple[bool, bool]
    needs_redraw: bool
    cached_surface: pygame.Surface
    cached_darken_surface: pygame.Surface
    needs_transform: bool
    original_surface: pygame.Surface
    scale: float | int
    rotation: float | int
    offset_x: float | int
    offset_y: float | int
    opacity: int
    bindings: dict[str, BindingConfig]


class EntryConfig(TypedDict, total=False):
    """AttributeHints for Entries"""
    screen: easypygamewidgets.Screen
    state: str
    auto_size: bool
    width: int
    height: int
    placeholder_text: str
    text: str
    character_limit: int | None
    read_only: bool
    copy_icon: pygame.Surface | str | os.PathLike
    copy_icon_alpha: int
    copy_icon_animation_style: str
    copy_icon_animation_duration: float | int
    copy_icon_animation_easing: Callable
    show: str
    active_unpressed_text_color: color
    disabled_unpressed_text_color: color
    active_hover_text_color: color
    disabled_hover_text_color: color
    active_pressed_text_color: color
    active_unpressed_background_color: color
    disabled_unpressed_background_color: color
    active_hover_background_color: color
    disabled_hover_background_color: color
    active_pressed_background_color: color
    active_unpressed_border_color: color
    disabled_unpressed_border_color: color
    active_hover_border_color: color
    disabled_hover_border_color: color
    active_pressed_border_color: color
    selection_color: color
    disabled_selection_color: color
    active_unpressed_copy_highlight_color: color
    active_hover_copy_highlight_color: color
    active_pressed_copy_highlight_color: color
    border_thickness: int
    hide_text: bool
    hide_background: bool
    hide_border: bool
    hide_selection: bool
    active_hover_cursor: pygame.Cursor | int | None
    disabled_hover_cursor: pygame.Cursor | int | None
    active_pressed_cursor: pygame.Cursor | int | None
    cursors: dict[str, pygame.Cursor]
    blinking_cursor: str
    blinking_speed: int
    font: pygame.font.Font | pygame.font.SysFont
    alignment: str
    alignment_spacing: int
    top_left_corner_radius: int
    top_right_corner_radius: int
    bottom_left_corner_radius: int
    bottom_right_corner_radius: int
    repeat_delay: int
    repeat_interval: int
    layer: int
    line_spacing: int
    tooltip: easypygamewidgets.Tooltip
    min_width: int
    max_width: int
    min_height: int
    max_height: int
    alpha_based_collision_system: bool
    anchor_x: str
    anchor_y: str
    visible: bool
    data: Any
    x: int
    y: int
    alive: bool
    pressed: bool
    rect: pygame.Rect
    original_cursor: pygame.Cursor | int
    selected_text: str
    focused: bool
    cursor_position: int
    scroll_offset: int
    selection_anchor: int
    last_text_x: int
    held_key_info: tuple[int, str]
    next_repeat_time: int
    cursor_visible: bool
    last_blink_time: int
    bindings: dict[str, BindingConfig]
    is_hovered: bool
    last_visual_state: tuple[bool, bool]
    needs_redraw: bool
    cached_surface: pygame.Surface
    local_text_x: int
    needs_transform: bool
    original_surface: pygame.Surface
    scale: float | int
    rotation: float | int
    offset_x: float | int
    offset_y: float | int
    opacity: int
    dialog: easypygamewidgets.Dialog | None


class LabelConfig(TypedDict, total=False):
    """AttributeHints for Labels"""
    screen: easypygamewidgets.Screen
    state: str
    strikethrough: bool
    underline: bool
    auto_size: bool
    width: int
    height: int
    text: str
    active_unpressed_text_color: color
    disabled_unpressed_text_color: color
    active_hover_text_color: color
    disabled_hover_text_color: color
    active_pressed_text_color: color
    active_unpressed_shadow_color: color
    disabled_unpressed_shadow_color: color
    active_hover_shadow_color: color
    disabled_hover_shadow_color: color
    active_pressed_shadow_color: color
    active_unpressed_background_color: color
    disabled_unpressed_background_color: color
    active_hover_background_color: color
    disabled_hover_background_color: color
    active_pressed_background_color: color
    active_unpressed_underline_color: color
    disabled_unpressed_underline_color: color
    active_hover_underline_color: color
    disabled_hover_underline_color: color
    active_pressed_underline_color: color
    active_unpressed_strikethrough_color: color
    disabled_unpressed_strikethrough_color: color
    active_hover_strikethrough_color: color
    disabled_hover_strikethrough_color: color
    active_pressed_strikethrough_color: color
    active_unpressed_border_color: color
    disabled_unpressed_border_color: color
    active_hover_border_color: color
    disabled_hover_border_color: color
    active_pressed_border_color: color
    border_thickness: int
    hide_text: bool
    hide_shadow: bool
    hide_background: bool
    hide_underline: bool
    hide_strikethrough: bool
    hide_border: bool
    active_hover_cursor: pygame.Cursor | int | None
    disabled_hover_cursor: pygame.Cursor | int | None
    active_pressed_cursor: pygame.Cursor | int | None
    cursors: dict[str, pygame.Cursor]
    font: pygame.font.Font | pygame.font.SysFont
    alignment: str
    alignment_spacing: int
    dragable: bool
    top_left_corner_radius: int
    top_right_corner_radius: int
    bottom_left_corner_radius: int
    bottom_right_corner_radius: int
    layer: int
    tooltip: easypygamewidgets.Tooltip
    line_spacing: int
    min_width: int
    max_width: int
    min_height: int
    max_height: int
    alpha_based_collision_system: bool
    anchor_x: str
    anchor_y: str
    visible: bool
    data: Any
    x: int
    y: int
    alive: bool
    pressed: bool
    rect: pygame.Rect
    original_cursor: pygame.Cursor | int
    drag_offset: tuple[int, int]
    is_dragging: bool
    last_checked_dragging: float | int
    bindings: dict[str, BindingConfig]
    needs_redraw: bool
    needs_transform: bool
    last_visual_state: tuple[bool, bool]
    original_surface: pygame.Surface
    cached_surface: pygame.Surface
    scale: float | int
    rotation: float | int
    offset_x: float | int
    offset_y: float | int
    opacity: int
    is_hovered: bool
    dialog: easypygamewidgets.Dialog | None


class ParticleSprayerConfig(TypedDict, total=False):
    """AttributeHints for ParticleSprayers"""
    screen: easypygamewidgets.Screen
    state: str
    width: int | float
    height: int | float
    active_hover_cursor: pygame.Cursor | int | None
    disabled_hover_cursor: pygame.Cursor | int | None
    active_pressed_cursor: pygame.Cursor | int | None
    cursors: dict[str, pygame.Cursor]
    layer: int
    tooltip: easypygamewidgets.Tooltip
    alpha_based_collision_system: bool
    anchor_x: str
    anchor_y: str
    visible: bool
    spraying: bool
    repeated_spraying: int | bool
    particle_color: Any | Iterable[Any | Iterable[Any]]
    particle_texture: Any | Iterable[Any | Iterable[Any]]
    particle_amount: Any | Iterable[Any | Iterable[Any]]
    particle_speed: Any | Iterable[Any | Iterable[Any]]
    particle_duration: Any | Iterable[Any | Iterable[Any]]
    particle_size: Any | Iterable[Any | Iterable[Any]]
    particle_rotation: Any | Iterable[Any | Iterable[Any]]
    particle_gravity: Any | Iterable[Any | Iterable[Any]]
    particle_direction: Any | Iterable[Any | Iterable[Any]]
    particle_alpha_keyframes: Iterable[tuple]
    particle_avoid_mouse: bool
    particle_mouse_radius: int
    particle_physics: bool
    bounce_restitution: int | float
    bounce_damping: int | float
    particle_split_effect: bool
    particle_split_color: Any | Iterable[Any | Iterable[Any]]
    particle_split_texture: Any | Iterable[Any | Iterable[Any]]
    particle_split_effect_amount: Any | Iterable[Any | Iterable[Any]]
    particle_split_speed: Any | Iterable[Any | Iterable[Any]]
    particle_split_duration: Any | Iterable[Any | Iterable[Any]]
    particle_split_size: Any | Iterable[Any | Iterable[Any]]
    particle_split_rotation: Any | Iterable[Any | Iterable[Any]]
    particle_split_gravity: Any | Iterable[Any | Iterable[Any]]
    particle_split_direction: Any | Iterable[Any | Iterable[Any]]
    particle_split_alpha_keyframes: Iterable[tuple]
    data: Any
    x: int
    y: int
    alive: bool
    pressed: bool
    rect: pygame.Rect
    original_cursor: pygame.Cursor | int
    dialog: easypygamewidgets.Dialog | None


class ScreenConfig(TypedDict, total=False):
    """AttributeHints for Screens"""
    bindings: dict[str, BindingConfig]
    auto_size: bool
    width: int | None
    height: int | None
    row_spacing: int
    column_spacing: int
    min_width: int | None
    max_width: int | None
    min_height: int | None
    max_height: int | None
    fill_width: bool
    fill_height: bool
    active_hover_cursor: pygame.Cursor | int | None
    disabled_hover_cursor: pygame.Cursor | int | None
    active_pressed_cursor: pygame.Cursor | int | None
    cursors: dict[str, pygame.Cursor]
    widgets: list[Widget]
    darken_background_with_alpha: int
    alpha_based_collision_system: bool
    anchor_x: str
    anchor_y: str
    visible: bool
    state: str
    x: int
    y: int
    layer: int
    ignore_empty_cells: bool
    data: Any
    last_pg_size: tuple[int, int] | None
    alive: bool
    pressed: bool
    rect: pygame.Rect
    original_cursor: pygame.Cursor | int
    is_hovered: bool
    scale: float | int
    rotation: float | int
    offset_x: float | int
    offset_y: float | int
    opacity: int


class SliderConfig(TypedDict, total=False):
    """AttributeHints for Sliders"""
    bindings: dict[str, BindingConfig]
    width: int
    height: int
    screen: easypygamewidgets.Screen
    state: str
    auto_size: bool
    text: str
    start: int | float
    end: int | float
    value: int | float
    slider_animation_duration: float | int
    slider_animation_easing: Callable
    top_left_corner_radius: int
    top_right_corner_radius: int
    bottom_left_corner_radius: int
    bottom_right_corner_radius: int
    dot_radius: int
    max_extra_dot_radius: int
    move_text_with_dot_radius: bool
    active_unpressed_text_color: color
    disabled_unpressed_text_color: color
    active_hover_text_color: color
    disabled_hover_text_color: color
    active_pressed_text_color: color
    active_unpressed_used_background_color: color
    disabled_unpressed_used_background_color: color
    active_hover_used_background_color: color
    disabled_hover_used_background_color: color
    active_pressed_used_background_color: color
    active_unpressed_unused_background_color: color
    disabled_unpressed_unused_background_color: color
    active_hover_unused_background_color: color
    disabled_hover_unused_background_color: color
    active_pressed_unused_background_color: color
    active_unpressed_dot_color: color
    disabled_unpressed_dot_color: color
    active_hover_dot_color: color
    disabled_hover_dot_color: color
    active_pressed_dot_color: color
    active_unpressed_border_color: color
    disabled_unpressed_border_color: color
    active_hover_border_color: color
    disabled_hover_border_color: color
    active_pressed_border_color: color
    active_unpressed_display_color: color
    disabled_unpressed_display_color: color
    active_hover_display_color: color
    disabled_hover_display_color: color
    active_pressed_display_color: color
    border_thickness: int
    hide_text: bool
    hide_used_background: bool
    hide_unused_background: bool
    hide_dot: bool
    hide_border: bool
    hide_display: bool
    active_hover_cursor: pygame.Cursor | int | None
    disabled_hover_cursor: pygame.Cursor | int | None
    active_pressed_cursor: pygame.Cursor | int | None
    cursors: dict[str, pygame.Cursor]
    font: pygame.font.Font | pygame.font.SysFont
    alignment: str
    alignment_spacing: int
    show_value_when_pressed: bool
    show_value_when_hovered: bool
    show_value_when_unpressed: bool
    show_value_when_disabled: bool
    round_display_value: int
    show_full_rounding_of_whole_numbers: bool
    trigger_hold_delay: int
    layer: int
    tooltip: easypygamewidgets.Tooltip
    line_spacing: int
    min_width: int
    max_width: int
    min_height: int
    max_height: int
    alpha_based_collision_system: bool
    anchor_x: str
    anchor_y: str
    visible: bool
    data: Any
    x: int
    y: int
    alive: bool
    pressed: bool
    rect: pygame.Rect
    original_cursor: pygame.Cursor | int
    extra_dot_radius: int
    pressed_before: bool
    last_value_update_time: int
    is_hovered: bool
    last_visual_state: tuple[bool, bool]
    needs_redraw: bool
    cached_surface: pygame.Surface
    needs_transform: bool
    original_surface: pygame.Surface
    scale: float | int
    rotation: float | int
    offset_x: float | int
    offset_y: float | int
    opacity: int
    dialog: easypygamewidgets.Dialog | None


class SurfaceConfig(TypedDict, total=False):
    """AttributeHints for Surfaces"""
    bindings: dict[str, BindingConfig]
    frames: pygame.Surface | Iterable[pygame.Surface]
    surface: pygame.Surface
    screen: easypygamewidgets.Screen
    state: str
    visible: bool
    hide_surface: bool
    active_hover_cursor: pygame.Cursor | int | None
    disabled_hover_cursor: pygame.Cursor | int | None
    active_pressed_cursor: pygame.Cursor | int | None
    cursors: dict[str, pygame.Cursor]
    dragable: bool
    layer: int
    tooltip: easypygamewidgets.Tooltip
    alpha_based_collision_system: bool
    anchor_x: str
    anchor_y: str
    playing: bool
    looping: bool
    fps: int
    data: Any
    width: int
    height: int
    x: int
    y: int
    alive: bool
    pressed: bool
    rect: pygame.Rect
    original_cursor: pygame.Cursor | int
    drag_offset: tuple[int, int] | None
    is_dragging: bool
    last_checked_dragging: bool | None
    cached_surface: pygame.Surface
    original_surface: pygame.Surface
    scale: float | int
    rotation: float | int
    offset_x: float | int
    offset_y: float | int
    opacity: int
    dialog: easypygamewidgets.Dialog | None
    current_frame: int
    frame_time_accumulator: float


class TimekeeperConfig(TypedDict, total=False):
    """AttributeHints for Timekeepers"""
    bindings: dict[str, BindingConfig]
    width: int
    height: int
    screen: easypygamewidgets.Screen
    state: str
    auto_size: bool
    start_at: float | int
    end_at: float | int | None
    show_milliseconds: bool
    show_seconds: bool
    show_minutes: bool
    smart_minutes: bool
    show_hours: bool
    smart_hours: bool
    active_unpressed_text_color: color
    disabled_unpressed_text_color: color
    active_hover_text_color: color
    disabled_hover_text_color: color
    active_pressed_text_color: color
    active_unpressed_background_color: color
    disabled_unpressed_background_color: color
    active_hover_background_color: color
    disabled_hover_background_color: color
    active_pressed_background_color: color
    active_unpressed_border_color: color
    disabled_unpressed_border_color: color
    active_hover_border_color: color
    disabled_hover_border_color: color
    active_pressed_border_color: color
    border_thickness: int
    hide_text: bool
    hide_background: bool
    hide_border: bool
    active_hover_cursor: pygame.Cursor | int | None
    disabled_hover_cursor: pygame.Cursor | int | None
    active_pressed_cursor: pygame.Cursor | int | None
    cursors: dict[str, pygame.Cursor]
    font: pygame.font.Font | pygame.font.SysFont
    alignment: str
    alignment_spacing: int
    top_left_corner_radius: int
    top_right_corner_radius: int
    bottom_left_corner_radius: int
    bottom_right_corner_radius: int
    ticking: bool
    type_order: list[str] | tuple[str, ...]
    reversed_ticking: bool
    layer: int
    tooltip: easypygamewidgets.Tooltip
    min_width: int
    max_width: int
    min_height: int
    max_height: int
    alpha_based_collision_system: bool
    anchor_x: str
    anchor_y: str
    visible: bool
    data: Any
    x: int
    y: int
    alive: bool
    pressed: bool
    rect: pygame.Rect
    original_cursor: pygame.Cursor | int
    last_updated: float | None
    is_negative: bool
    milliseconds: float
    seconds: int
    minutes: int
    hours: int
    is_hovered: bool
    last_visual_state: tuple[bool, bool]
    needs_redraw: bool
    cached_surface: pygame.Surface
    needs_transform: bool
    original_surface: pygame.Surface
    scale: float | int
    rotation: float | int
    offset_x: float | int
    offset_y: float | int
    opacity: int
    dialog: easypygamewidgets.Dialog | None


class TooltipConfig(TypedDict, total=False):
    """AttributeHints for Tooltips"""
    widgets: list[easypygamewidgets.Widget | None]
    bindings: dict[str, BindingConfig]
    style: str | None
    state: str
    icon: pygame.Surface | easypygamewidgets.Surface | None
    layer: int
    font: pygame.font.Font | pygame.font.SysFont
    line_spacing: int
    active_unpressed_text_color: color
    disabled_unpressed_text_color: color
    active_hover_text_color: color
    disabled_hover_text_color: color
    active_pressed_text_color: color
    active_unpressed_background_color: color
    disabled_unpressed_background_color: color
    active_hover_background_color: color
    disabled_hover_background_color: color
    active_pressed_background_color: color
    active_unpressed_border_color: color
    disabled_unpressed_border_color: color
    active_hover_border_color: color
    disabled_hover_border_color: color
    active_pressed_border_color: color
    auto_size: bool
    width: int
    height: int
    text: str
    border_thickness: int
    hide_text: bool
    hide_background: bool
    hide_border: bool
    active_hover_cursor: pygame.Cursor | int | None
    disabled_hover_cursor: pygame.Cursor | int | None
    active_pressed_cursor: pygame.Cursor | int | None
    cursors: dict[str, pygame.Cursor]
    alignment: str
    alignment_spacing: int
    top_left_corner_radius: int
    top_right_corner_radius: int
    bottom_left_corner_radius: int
    bottom_right_corner_radius: int
    suppress_icon: bool
    min_width: int | None
    max_width: int | None
    min_height: int | None
    max_height: int | None
    alpha_based_collision_system: bool
    anchor_x: str
    anchor_y: str
    visible: bool
    data: Any
    x: int
    y: int
    pressed: bool
    alive: bool
    is_hovered: bool
    last_visual_state: tuple[bool, bool]
    rect: pygame.Rect
    original_cursor: pygame.Cursor | int
    needs_redraw: bool
    cached_surface: pygame.Surface
    needs_transform: bool
    original_surface: pygame.Surface
    scale: float | int
    rotation: float | int
    offset_x: float | int
    offset_y: float | int
    opacity: int