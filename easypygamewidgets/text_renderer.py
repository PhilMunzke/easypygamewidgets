# text_renderer.py
# by Phil Munzke
# https://github.com/PhilMunzke/easypygamewidgets
"""Text rendering submodule to animate text transitions and generate text surfaces for widgets."""

from __future__ import annotations

import pygame

from .assets.epw_types import color

_TEXT_TRANSITIONS: tuple[str, ...] = ("roll", "slide", "fade")
_ROLL_STAGGER: float | int = 0.1


def _draw_lines(surface: pygame.Surface, lines: list[str], font: pygame.font.Font | pygame.font.SysFont, text_color: color, alignment: str, alignment_spacing: int,
                offset: tuple[int, int]) -> pygame.Rect | None:
    """
    Internally used to draw every line of a text onto a surface, aligned inside the surface.

    Args:
        surface (pygame.Surface): the surface to draw on
        lines (list[str]): the lines of the text
        font (pygame.font.Font | pygame.font.SysFont): the font the text should use
        text_color (color): the RGBA color of the text
        alignment (str): where the text should stick to ('left', 'right', 'center', or 'stretched')
        alignment_spacing (int): the horizontal padding on the left and the right side
        offset (tuple[int, int]): the offset which can be used for shadows

    Returns:
        pygame.Rect: the area covering all drawn text
        None: nothing was drawn
    """
    width, height = surface.get_size()
    line_h = font.render(lines[0] or " ", True, text_color).get_height()
    ascent = font.get_ascent()
    descent = abs(font.get_descent())
    optical_centre_offset = ascent-(ascent-descent)//2
    block_h = line_h*len(lines)
    current_y = height//2-block_h//2+offset[1]+(line_h//2-optical_centre_offset)
    union = None
    for i, line in enumerate(lines):
        cy = current_y+i*line_h+line_h//2
        line_rect = None
        if alignment=="stretched" and len(line) > 1:
            chars = [font.render(char, True, text_color) for char in line]
            total_char_width = sum(char_surf.get_width() for char_surf in chars)
            available_width = width-alignment_spacing*2
            if available_width > total_char_width:
                gap = (available_width-total_char_width)/(len(line)-1)
                x = alignment_spacing+offset[0]
                for char_surf in chars:
                    char_surf.set_alpha(text_color[3])
                    char_rect = char_surf.get_rect(midleft=(x, cy))
                    surface.blit(char_surf, char_rect)
                    x += char_surf.get_width()+gap
                    line_rect = char_rect if line_rect is None else line_rect.union(char_rect)
        if line_rect is None:
            line_surf = font.render(line or " ", True, text_color)
            line_surf.set_alpha(text_color[3])
            line_rect = line_surf.get_rect()
            if alignment=="left": line_rect.midleft = (alignment_spacing+offset[0], cy)
            elif alignment=="right": line_rect.midright = (width-alignment_spacing+offset[0], cy)
            else: line_rect.center = (width//2+offset[0], cy)
            surface.blit(line_surf, line_rect)
        union = line_rect if union is None else union.union(line_rect)
    return union


def _create_text_surface(text: str, font: pygame.font.Font | pygame.font.SysFont, text_color: color, alignment: str = "center", alignment_spacing: int = 0,
                         line_spacing: int | None = None, size: tuple[int, int] | None = None, shadow_color: color | None = None, shadow_offset: tuple[int, int] = (2, 2),
                         underline_color: color | None = None, strikethrough_color: color | None = None) -> pygame.Surface:
    """
    Internally used to create a transparent surface with text rendered on it.

    Args:
        text (str): the text to render
        font (pygame.font.Font | pygame.font.SysFont): the font the text should use
        text_color (color): the RGBA color of the text
        alignment (str, optional): where the text should stick to ('left', 'right', 'center', or 'stretched')
        alignment_spacing (int, optional): the horizontal padding on the left and the right side
        line_spacing (int | None, optional): the line height in pixels for multi-line text. If None, the font's own line height is used
        size (tuple[int, int] | None, optional): the (width, height) of the surface. If None, the surface fits the text
        shadow_color (color | None, optional): the RGBA color of a shadow drawn behind the text
        shadow_offset (tuple[int, int], optional): the offset of the shadow in pixels
        underline_color (color | None, optional): the RGBA color of an underline
        strikethrough_color (color | None, optional): the RGBA color of a strikethrough

    Returns:
        pygame.Surface: the transparent surface with the text on it
    """
    if line_spacing is not None: font.set_linesize(line_spacing)
    lines = str(text).split("\n")
    line_h = font.render(lines[0] or " ", True, text_color).get_height()
    max_w = max(font.size(line)[0] for line in lines)
    block_h = line_h*len(lines)
    width, height = size if size is not None else (max_w+alignment_spacing*2, block_h)
    surface = pygame.Surface((width, height), pygame.SRCALPHA)
    if shadow_color is not None: _draw_lines(surface, lines, font, shadow_color, alignment, alignment_spacing, shadow_offset)
    text_area = _draw_lines(surface, lines, font, text_color, alignment, alignment_spacing, (0, 0))
    if text_area is not None and underline_color is not None:
        shape = pygame.Surface(text_area.size, pygame.SRCALPHA)
        pygame.draw.line(shape, underline_color, (0, shape.get_height()-2), (shape.get_width(), shape.get_height()-2), 2)
        shape.set_alpha(underline_color[3])
        surface.blit(shape, text_area.topleft)
    if text_area is not None and strikethrough_color is not None:
        shape = pygame.Surface(text_area.size, pygame.SRCALPHA)
        pygame.draw.line(shape, strikethrough_color, (0, shape.get_height()//2), (shape.get_width(), shape.get_height()//2), 2)
        shape.set_alpha(strikethrough_color[3])
        surface.blit(shape, text_area.topleft)
    return surface


def _blit_text(surface: pygame.Surface, font: pygame.font.Font, text: str, text_color: color, x: int, y: int, alpha: int = 255) -> None:
    """
    Internally used to render text and blit it with a given opacity.

    Args:
        surface (pygame.Surface): the surface to draw on
        font (pygame.font.Font): the font the text should use
        text (str): the text to render
        text_color (color): the color of the text
        x (int): the x coordinate of the text
        y (int): the y coordinate of the text
        alpha (int, optional): the opacity from 0 to 255
    """
    if not text or alpha <= 0: return
    rendered = font.render(text, True, text_color)
    rendered.set_alpha(alpha)
    surface.blit(rendered, (x, y))


def _pair_characters(old_moving: str, new_moving: str, old_positions: list[int], new_positions: list[int]) -> tuple[list, list]:
    """
    Internally used to pair the characters of two texts from the right so a text that gains or loses characters keeps its last characters paired.

    Args:
        old_moving (str): the leaving text without its static tail
        new_moving (str): the arriving text without its static tail
        old_positions (list[int]): the x coordinate of every character of the full old text
        new_positions (list[int]): the x coordinate of every character of the full new text

    Returns:
        tuple[list, list]: the unchanged characters as (char, x) and the changed characters as (old_char, old_x, new_char, new_x)
    """
    offset = len(new_moving)-len(old_moving)
    unchanged, changes = [], []
    for i, char in enumerate(new_moving):
        j = i-offset
        if j < 0: changes.append((None, 0, char, new_positions[i]))
        elif old_moving[j]==char: unchanged.append((char, new_positions[i]))
        else: changes.append((old_moving[j], old_positions[j], char, new_positions[i]))
    for j, char in enumerate(old_moving):
        if j+offset < 0: changes.append((char, old_positions[j], None, 0))
    return unchanged, changes


def _draw_text_transition(surface: pygame.Surface, font: pygame.font.Font, old_text: str, new_text: str, progress: float | int, style: str, text_color: color, rect: pygame.Rect,
                          alignment: str = "center", spacing: int = 0, static_tail: int = 0) -> None:
    """
    Internally used to draw one frame of a transition from 'old_text' to 'new_text' on top of the given surface.

    Args:
        surface (pygame.Surface): the surface to draw on
        font (pygame.font.Font): the font the text should use
        old_text (str): the leaving text with its static tail
        new_text (str): the arriving text with its static tail
        progress (float | int): the progress from 0 to 1
        style (str): 'roll', 'slide' or 'fade'
        text_color (color): the color the text is drawn in
        rect (pygame.Rect): the bounding box
        alignment (str, optional): 'left', 'right', or 'center'
        spacing (int, optional): the horizontal padding on the left and the right side
        static_tail (int, optional): the amount of characters at the end of 'new_text' that are drawn at once without the animation

    Raises:
        ValueError: If the given style is not in _TEXT_TRANSITIONS.
    """
    if style not in _TEXT_TRANSITIONS: raise ValueError(f"got {style} for 'style'\nexpected one of: {_TEXT_TRANSITIONS}")
    progress = min(max(progress, 0), 1)
    tail = max(0, min(static_tail, len(old_text), len(new_text)))
    old_moving, new_moving = old_text[:len(old_text)-tail], new_text[:len(new_text)-tail]
    ascent = font.get_ascent()
    descent = abs(font.get_descent())
    optical_centre_offset = ascent-(ascent-descent)//2
    top = max(rect.top, min(rect.bottom-font.get_height(), rect.centery-optical_centre_offset))
    if alignment=="left": old_x = rect.left+spacing
    elif alignment=="right": old_x = rect.right-spacing-font.size(old_text)[0]
    else: old_x = rect.centerx-font.size(old_text)[0]//2
    if alignment=="left": new_x = rect.left+spacing
    elif alignment=="right": new_x = rect.right-spacing-font.size(new_text)[0]
    else: new_x = rect.centerx-font.size(new_text)[0]//2
    new_positions = [new_x+font.size(new_text[:i])[0] for i in range(len(new_text))]
    if style=="slide":
        _blit_text(surface, font, old_moving, text_color, old_x-round(progress*rect.width), top)
        _blit_text(surface, font, new_moving, text_color, new_x+round((1-progress)*rect.width), top)
    else:
        old_positions = [old_x+font.size(old_text[:j])[0] for j in range(len(old_text))]
        unchanged, changes = _pair_characters(old_moving, new_moving, old_positions, new_positions)
        if style=="roll":
            travel = font.get_height()
            for char, x in unchanged: _blit_text(surface, font, char, text_color, x, top)
            changes.sort(key=lambda change: change[3] if change[2] is not None else change[1])
            count = len(changes)
            span = min(0.5, _ROLL_STAGGER*(count-1))
            duration = 1-span
            for k, (old_char, old_x, new_char, new_x) in enumerate(changes):
                start = span*k/(count-1) if count > 1 else 0
                local = min(max((progress-start)/duration, 0), 1)
                if old_char is not None: _blit_text(surface, font, old_char, text_color, old_x, top-round(local*travel), round(255*(1-local)))
                if new_char is not None: _blit_text(surface, font, new_char, text_color, new_x, top+round((1-local)*travel), round(255*local))
        else:
            for char, x in unchanged: _blit_text(surface, font, char, text_color, x, top)
            for old_char, old_char_x, new_char, new_char_x in changes:
                if old_char is not None: _blit_text(surface, font, old_char, text_color, old_char_x, top, round(255*(1-progress)))
                if new_char is not None: _blit_text(surface, font, new_char, text_color, new_char_x, top, round(255*progress))
    for i in range(len(new_moving), len(new_text)): _blit_text(surface, font, new_text[i], text_color, new_positions[i], top)