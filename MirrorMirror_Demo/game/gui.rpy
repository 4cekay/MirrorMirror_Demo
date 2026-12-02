################################################################################
## Initialization
################################################################################

## The init offset statement causes the initialization statements in this file
## to run before init statements in any other file.
init offset = -2

## Calling gui.init resets the styles to sensible default values, and sets the
## width and height of the game.
init python:
    gui.init(1920, 1080)

## Enable checks for invalid or unstable properties in screens or transforms
define config.check_conflicting_properties = True


################################################################################
## GUI Configuration Variables
################################################################################


## Colors ######################################################################
##
## The colors of text in the interface.

## An accent color used throughout the interface to label and highlight text.
define gui.accent_color = '#f9eeb2'

## The color used for a text button when it is neither selected nor hovered.
define gui.idle_color = '#F8F1CC'

## The small color is used for small text, which needs to be brighter/darker to
## achieve the same effect.
define gui.idle_small_color = '#faf4d8'

## The color that is used for buttons and bars that are hovered.
define gui.hover_color = '#ffffff'

## The color used for a text button when it is selected but not focused. A
## button is selected if it is the current screen or preference value.
define gui.selected_color = '#ffffff'

## The color used for a text button when it cannot be selected.
define gui.insensitive_color = '#8888887f'

## Colors used for the portions of bars that are not filled in. These are not
## used directly, but are used when re-generating bar image files.
define gui.muted_color = '#3d5166'
define gui.hover_muted_color = '#5b7a99'

## The colors used for dialogue and menu choice text.
define gui.text_color = '#ffffff'
define gui.interface_text_color = '#ffffff'


## Fonts and Font Sizes ########################################################

## The font used for in-game text.
define gui.text_font = "/fonts/Alyamama-VariableFont_wght.ttf"

## The font used for character names.
define gui.name_text_font = "/fonts/Alyamama-VariableFont_wght.ttf"

## The font used for out-of-game text.
define gui.interface_text_font = "/fonts/Alyamama-VariableFont_wght.ttf"

## The size of normal dialogue text.
define gui.text_size = 33

## The size of character names.
define gui.name_text_size = 36

## The size of text in the game's user interface.
define gui.interface_text_size = 33

## The size of labels in the game's user interface.
define gui.label_text_size = 36

## The size of text on the notify screen.
define gui.notify_text_size = 24

## The size of the game's title.
define gui.title_text_size = 75


## Main and Game Menus #########################################################

## The images used for the main and game menus.

## Reference: https://www.reddit.com/r/RenPy/comments/1xzpxsp/how_to_add_webm_looped_video_in_game_menu_in/
image menu_screen = Movie(channel="movie_dp", play = "images/maincover.webm", size=(1920, 1080))
define gui.main_menu_background = "menu_screen"

image game_menu_screen = Transform("/images/bg end_frame_nocrack.png", xsize=1920, ysize=1080)
define gui.game_menu_background = "game_menu_screen"

# DROPDOWN MENU TRANSITION FADE
transform dropdown_fade:
    alpha 0.0
    easein 0.15 alpha 1.0

define gui.dropdown_menu_xalign = 0.882
#define gui.dropdown_menu_xpos = 0.85
#define gui.dropdown_menu_yalign = 1.0
define gui.dropdown_menu_ypos = 0.2


## Dialogue ####################################################################
##
## These variables control how dialogue is displayed on the screen one line at a
## time.

# Rescaling textbox image

define gui.textbox_background = "gui/dialogue_box/dialogue_box.png"
define gui.narration_background = "gui/dialogue_box/narratorbox.png"

## The height of the textbox containing dialogue.
define gui.textbox_height = 278
define gui.narration_height = 278

## The placement of the textbox vertically on the screen. 0.0 is the top, 0.5 is
## center, and 1.0 is the bottom.
define gui.textbox_yalign = 0.978
define gui.narration_yalign = 1.0

define gui.textbox_xpos = 0.057

## NAMEPLATE
define gui.nameplate_background = "gui/dialogue_box/nameplate.png"
define gui.nameplate_width = 250
define gui.nameplate_height = 55

## These can be a whole number of pixels from the left or top, or 0.5 to center.
define gui.nameplate_xpos = 0.14
define gui.nameplate_ypos = -19
define gui.nameplate_xalign = 0.5
define gui.nameplate_yalign = 0.5

## This can be 0.0 for left-aligned, 0.5 for centered, and 1.0 for right-aligned.
define gui.name_xalign = 0.5
define gui.name_yalign = 0.7
define gui.name_ypos = 0.73
define gui.name_size = 30



## DIALOGUE
define gui.dialogue_xpos = 0.085
define gui.dialogue_ypos = 0.225

define gui.dialogue_width = 1325
define gui.dialogue_text_xalign = 0.0
define gui.dialogue_text_size = 30

## NARRATION
define gui.narration_ypos = 0.25

define gui.narration_text_width = 1150
define gui.narration_text_xpos = 0.5
define gui.narration_text_xalign = 0.5


## Buttons #####################################################################
##
## These variables, along with the image files in gui/button, control aspects of
## how buttons are displayed.

## The width and height of a button, in pixels. If None, Ren'Py computes a size.
define gui.button_width = None
define gui.button_height = None

## The borders on each side of the button, in left, top, right, bottom order.
define gui.button_borders = Borders(6, 6, 6, 6)

## If True, the background image will be tiled. If False, the background image
## will be linearly scaled.
define gui.button_tile = False

## The font used by the button.
define gui.button_text_font = gui.interface_text_font

## The size of the text used by the button.
define gui.button_text_size = gui.interface_text_size

## The color of button text in various states.
define gui.button_text_idle_color = gui.idle_color
define gui.button_text_hover_color = gui.hover_color
define gui.button_text_selected_color = gui.selected_color
define gui.button_text_insensitive_color = gui.insensitive_color

## The horizontal alignment of the button text. (0.0 is left, 0.5 is center, 1.0
## is right).
define gui.button_text_xalign = 0.0


## These variables override settings for different kinds of buttons. Please see
## the gui documentation for the kinds of buttons available, and what each is
## used for.
##
## These customizations are used by the default interface:

define gui.radio_button_borders = Borders(27, 6, 6, 6)

define gui.check_button_borders = Borders(27, 6, 6, 6)

define gui.confirm_button_text_color ="#140908"
define gui.confirm_button_text_xalign = 0.5
define gui.confirm_prompt_text_size = 28

define gui.page_button_borders = Borders(15, 6, 15, 6)

define gui.quick_button_borders = Borders(15, 6, 15, 0)
define gui.quick_button_text_size = 21
define gui.quick_button_text_idle_color = gui.idle_small_color
define gui.quick_button_text_selected_color = gui.accent_color

## You can also add your own customizations, by adding properly-named variables.
## For example, you can uncomment the following line to set the width of a
## navigation button.

# define gui.navigation_button_width = 250
define gui.navigation_button_text_hover_bold = True


## Choice Buttons ##############################################################
##
## Choice buttons are used in the in-game menus.
define gui.choice_button_width = 1158
define gui.choice_button_height = 114

define gui.choice_button_text_font = gui.text_font
define gui.choice_button_text_size = gui.text_size
define gui.choice_button_text_xalign = 0.5
define gui.choice_button_text_yalign = 0.5
define gui.choice_button_text_insensitive_color = '#8888887f'


## File Slot Buttons ###########################################################
##
## A file slot button is a special kind of button. It contains a thumbnail
## image, and text describing the contents of the save slot. A save slot uses
## image files in gui/button, like the other kinds of buttons.

## The save slot button.
define gui.slot_button_width = 450
define gui.slot_button_height = 250

define gui.slot_button_text_size = 21
define gui.slot_button_text_xalign = 0.5
define gui.slot_button_text_idle_color = gui.idle_small_color
define gui.slot_button_text_selected_idle_color = gui.selected_color
define gui.slot_button_text_selected_hover_color = gui.hover_color

## The number of columns and rows in the grid of save slots.
define gui.file_slot_cols = 3
define gui.file_slot_rows = 2


## Positioning and Spacing #####################################################
##
## These variables control the positioning and spacing of various user interface
## elements.

## The position of the left side of the navigation buttons, relative to the left
## side of the screen.
define gui.navigation_xpos = 0.09

## The vertical position of the skip indicator.
define gui.skip_ypos = 15

## The vertical position of the notify screen.
define gui.notify_ypos = 68

## The spacing between menu choices.
define gui.choice_spacing = 33

## Buttons in the navigation section of the main and game menus.
define gui.navigation_spacing = 6

## Controls the amount of spacing between preferences.
define gui.pref_spacing = 15

## Controls the amount of spacing between preference buttons.
define gui.pref_button_spacing = 0

## The spacing between file page buttons.
define gui.page_spacing = 0

## The spacing between file slots.
define gui.slot_spacing = 100

## The position of the main menu text.
define gui.main_menu_text_xalign = 1.0


## Frames ######################################################################
##
## These variables control the look of frames that can contain user interface
## components when an overlay or window is not present.

## Generic frames.
define gui.frame_borders = Borders(6, 6, 6, 6)

## The frame that is used as part of the confirm screen.
define gui.confirm_frame_borders = Borders(60, 60, 60, 60, 50,35,50,35)

## The frame that is used as part of the skip screen.
define gui.skip_frame_borders = Borders(24, 8, 75, 8)

## The frame that is used as part of the notify screen.
define gui.notify_frame_borders = Borders(24, 8, 60, 8)

## Should frame backgrounds be tiled?
define gui.frame_tile = False


## Bars, Scrollbars, and Sliders ###############################################
##
## These control the look and size of bars, scrollbars, and sliders.
##
## The default GUI only uses sliders and vertical scrollbars. All of the other
## bars are only used in creator-written screens.

## The height of horizontal bars, scrollbars, and sliders. The width of vertical
## bars, scrollbars, and sliders.
define gui.bar_size = 38
define gui.scrollbar_size = 18
define gui.slider_size = 32

## True if bar images should be tiled. False if they should be linearly scaled.
define gui.bar_tile = False
define gui.scrollbar_tile = False
define gui.slider_tile = False

## Horizontal borders.
define gui.bar_borders = Borders(6, 6, 6, 6)
define gui.scrollbar_borders = Borders(6, 6, 6, 6)
define gui.slider_borders = Borders(0, 0, 0, 0)

## Vertical borders.
define gui.vbar_borders = Borders(6, 6, 6, 6)
define gui.vscrollbar_borders = Borders(6, 6, 6, 6)
define gui.vslider_borders = Borders(6, 6, 6, 6)

## What to do with unscrollable scrollbars in the game menu. "hide" hides them,
## while None shows them.
define gui.unscrollable = "hide"


## History #####################################################################
##
## The history screen displays dialogue that the player has already dismissed.

## The number of blocks of dialogue history Ren'Py will keep.
define config.history_length = 250
define gui.history_height = 130

## Additional space to add between history screen entries.
define gui.history_spacing = 0

## The position, width, and alignment of the label giving the name of the
## speaking character.
define gui.history_name_xpos = 100
define gui.history_name_ypos = 0
define gui.history_name_width = 233
define gui.history_name_xalign = 1.0
define gui.history_name_size = 32

## The position, width, and alignment of the dialogue text.
define gui.history_text_xpos = 200
define gui.history_text_ypos = 3
define gui.history_text_width = 1110
define gui.history_text_xalign = 0.0
define gui.history_text_size = 24


## NVL-Mode ####################################################################
##
## The NVL-mode screen displays the dialogue spoken by NVL-mode characters.

## The borders of the background of the NVL-mode background window.
define gui.nvl_borders = Borders(0, 15, 0, 30)

## The maximum number of NVL-mode entries Ren'Py will display. When more entries
## than this are to be show, the oldest entry will be removed.
define gui.nvl_list_length = 6

## The height of an NVL-mode entry. Set this to None to have the entries
## dynamically adjust height.
define gui.nvl_height = 173

## The spacing between NVL-mode entries when gui.nvl_height is None, and between
## NVL-mode entries and an NVL-mode menu.
define gui.nvl_spacing = 15

## The position, width, and alignment of the label giving the name of the
## speaking character.
define gui.nvl_name_xpos = 645
define gui.nvl_name_ypos = 0
define gui.nvl_name_width = 225
define gui.nvl_name_xalign = 1.0

## The position, width, and alignment of the dialogue text.
define gui.nvl_text_xpos = 675
define gui.nvl_text_ypos = 12
define gui.nvl_text_width = 885
define gui.nvl_text_xalign = 0.0

## The position, width, and alignment of nvl_thought text (the text said by the
## nvl_narrator character.)
define gui.nvl_thought_xpos = 360
define gui.nvl_thought_ypos = 0
define gui.nvl_thought_width = 1170
define gui.nvl_thought_xalign = 0.0

## The position of nvl menu_buttons.
define gui.nvl_button_xpos = 675
define gui.nvl_button_xalign = 0.0


## Localization ################################################################

## This controls where a line break is permitted. The default is suitable
## for most languages. A list of available values can be found at https://
## www.renpy.org/doc/html/style_properties.html#style-property-language

define gui.language = "unicode"

## Glass Stuff #################################################################

init offset = 0

init python:
    import math

    renpy.register_shader("glass.multi", variables="""
        uniform vec4 u_skew;
        uniform vec4 u_freq;
        uniform float u_only;
        uniform float u_distort;
        uniform float u_disp;
        uniform float u_dim;
        uniform float u_zoom;
        uniform vec4 u_panel0;
        uniform vec4 u_panel1;
        uniform vec4 u_panel2;
        uniform vec4 u_panel3;
        uniform vec4 u_panel4;
        uniform vec4 u_panel5;
        uniform vec4 u_panel6;
        uniform vec4 u_panel7;
        uniform vec4 u_panel8;
        uniform vec4 u_panel9;
        uniform sampler2D tex0;
        attribute vec2 a_tex_coord;
        varying vec2 v_tex_coord;
    """, vertex_200="""
        v_tex_coord = a_tex_coord;
    """, fragment_functions="""
        // fx = (zoom, distort, disp, dim)
        // returns rgb = glass color, a = how much of this panel covers the pixel
        // a panel with zero size (z <= x) is switched off
        vec4 glass_panel(sampler2D tex, vec2 uv, vec4 panel, float skew, float freq, vec4 fx) {
            float panel_on = step(0.0001, panel.z - panel.x);
            vec2 size = max(panel.zw - panel.xy, vec2(0.0001));
            vec2 p = (uv - panel.xy) / size;
            float sx = p.x + (p.y - 0.5) * skew;
            float inside = step(0.0, sx) * step(sx, 1.0) * step(0.0, p.y) * step(p.y, 1.0) * panel_on;
            vec2 center = (panel.xy + panel.zw) * 0.5;
            vec2 zuv = center + (uv - center) / fx.x;
            float w = sin(p.x * freq) + 0.5 * sin(p.x * freq * 2.3 + 1.7);
            float off = w * fx.y;
            vec3 col = vec3(
                texture2D(tex, zuv + vec2(off * (1.0 - fx.z), 0.0)).r,
                texture2D(tex, zuv + vec2(off,                0.0)).g,
                texture2D(tex, zuv + vec2(off * (1.0 + fx.z), 0.0)).b
            ) * fx.w;
            return vec4(col, inside);
        }
    """, fragment_300="""
        vec2 uv = v_tex_coord;
        vec4 base = texture2D(tex0, uv);
        vec4 fx = vec4(u_zoom, u_distort, u_disp, u_dim);

        // u_only = 1: draw only the glass panels, transparent everywhere else
        vec4 result = base * (1.0 - u_only);
        vec4 g;

        // panel 0 = dialogue (skew.x / freq.x)
        g = glass_panel(tex0, uv, u_panel0, u_skew.x, u_freq.x, fx);
        result = mix(result, vec4(g.rgb, base.a), g.a);

        // panels 1-3 = choices (skew.y / freq.y)
        g = glass_panel(tex0, uv, u_panel1, u_skew.y, u_freq.y, fx);
        result = mix(result, vec4(g.rgb, base.a), g.a);
        g = glass_panel(tex0, uv, u_panel2, u_skew.y, u_freq.y, fx);
        result = mix(result, vec4(g.rgb, base.a), g.a);
        g = glass_panel(tex0, uv, u_panel3, u_skew.y, u_freq.y, fx);
        result = mix(result, vec4(g.rgb, base.a), g.a);

        // panels 4-9 = save slots (skew.z / freq.z)
        g = glass_panel(tex0, uv, u_panel4, u_skew.z, u_freq.z, fx);
        result = mix(result, vec4(g.rgb, base.a), g.a);
        g = glass_panel(tex0, uv, u_panel5, u_skew.z, u_freq.z, fx);
        result = mix(result, vec4(g.rgb, base.a), g.a);
        g = glass_panel(tex0, uv, u_panel6, u_skew.z, u_freq.z, fx);
        result = mix(result, vec4(g.rgb, base.a), g.a);
        g = glass_panel(tex0, uv, u_panel7, u_skew.z, u_freq.z, fx);
        result = mix(result, vec4(g.rgb, base.a), g.a);
        g = glass_panel(tex0, uv, u_panel8, u_skew.z, u_freq.z, fx);
        result = mix(result, vec4(g.rgb, base.a), g.a);
        g = glass_panel(tex0, uv, u_panel9, u_skew.z, u_freq.z, fx);
        result = mix(result, vec4(g.rgb, base.a), g.a);

        gl_FragColor = result;
    """)

    GLASS_OFF = (0.0, 0.0, 0.0, 0.0)

    ## dialogue + choice layout
    GLASS_DIALOGUE = (142, 784, 1636, 248)   # x, y, w, h of the dialogue glass
    GLASS_CHOICE_W = 1113                    # glass width on each choice bar
    GLASS_CHOICE_H = 114                     # glass height on each choice bar
    GLASS_BUTTON_H = 114                     # choice_button ysize
    GLASS_CHOICE_CENTER_Y = 405              # choice_vbox ypos (it's centered on this)

    ## save slots: where the top-left corner of the "fixed" in file_slots sits
    GLASS_SAVE_ORIGIN = (0, 0)

    ## side slant in degrees from vertical (0 = straight sides) from figma
    GLASS_SKEW_DIALOGUE_DEG = 15.0           # dialogue box
    GLASS_SKEW_CHOICE_DEG = 22.0             # choice bars
    GLASS_SKEW_SAVE_DEG = 15.0               # save slots

    def glass_rect(x, y, w, h):
        sw = float(config.screen_width)
        sh = float(config.screen_height)
        return (x / sw, y / sh, (x + w) / sw, (y + h) / sh)

    def glass_skew(deg, w, h):
        ## converts a slant angle into the shader's skew value for a panel of size w x h
        return math.tan(math.radians(deg)) * h / float(w)

    def glass_choice_rects(n):
        ## Where each choice bar sits for n buttons in the centered vbox
        if n <= 0:
            return [GLASS_OFF, GLASS_OFF, GLASS_OFF]
        spacing = gui.choice_spacing
        total = n * GLASS_BUTTON_H + (n - 1) * spacing
        top = GLASS_CHOICE_CENTER_Y - total / 2.0
        x = (config.screen_width - GLASS_CHOICE_W) / 2.0
        rects = []
        for i in range(3):
            if i < n:
                y = top + i * (GLASS_BUTTON_H + spacing) + (GLASS_BUTTON_H - GLASS_CHOICE_H) / 2.0
                rects.append(glass_rect(x, y, GLASS_CHOICE_W, GLASS_CHOICE_H))
            else:
                rects.append(GLASS_OFF)
        return rects

    def glass_save_offset():
        ## how far the slant pushes the top/bottom edges sideways, in pixels
        return math.tan(math.radians(GLASS_SKEW_SAVE_DEG)) * gui.slot_button_height

    def glass_save_rect(i):
        ## grid for save slot i (0-5), left to right, top to bottom
        w = gui.slot_button_width
        h = gui.slot_button_height
        col = i % gui.file_slot_cols
        row = i // gui.file_slot_cols
        off = glass_save_offset()
        x = GLASS_SAVE_ORIGIN[0] + col * (w + gui.slot_spacing) + off / 2.0
        y = GLASS_SAVE_ORIGIN[1] + row * (h + gui.slot_spacing)
        return glass_rect(x, y, w - off, h)

    def glass_save_skew():
        w = gui.slot_button_width - glass_save_offset()
        return (0.0, 0.0, glass_skew(GLASS_SKEW_SAVE_DEG, w, gui.slot_button_height), 0.0)

    def glass_set(dialogue=None, choices=None):
        ## update what should be showing, and touch the layer only if something changed
        if dialogue is not None:
            store.glass_dialogue = dialogue
        if choices is not None:
            store.glass_choices = min(choices, 3)

        key = (store.glass_dialogue, store.glass_choices)
        if key == store.glass_applied:
            return
        store.glass_applied = key

        d, n = key
        if not d and n == 0:
            renpy.show_layer_at([], layer="master")
            return

        dialogue_rect = glass_rect(*GLASS_DIALOGUE) if d else GLASS_OFF
        c = glass_choice_rects(n)

        dialogue_skew = glass_skew(GLASS_SKEW_DIALOGUE_DEG, GLASS_DIALOGUE[2], GLASS_DIALOGUE[3])
        choice_skew = glass_skew(GLASS_SKEW_CHOICE_DEG, GLASS_CHOICE_W, GLASS_CHOICE_H)
        skew = (dialogue_skew, choice_skew, 0.0, 0.0)

        renpy.show_layer_at(
            glass_multi(dialogue_rect, c[0], c[1], c[2], skew),
            layer="master")

    def glass_watch():
        ## turn glass off once their screen is really gone
        if store.glass_dialogue and renpy.get_screen("say") is None:
            glass_set(dialogue=False)
        if store.glass_choices and renpy.get_screen("choice") is None:
            glass_set(choices=0)

    config.overlay_screens.append("glass_watch")

default glass_dialogue = False
default glass_choices = 0
default glass_applied = (False, 0)

## dialogue + choices, applied to the master layer
transform glass_multi(p0, p1, p2, p3, skew):
    mesh True
    shader "glass.multi"
    u_only    0.0
    u_skew    skew
    u_freq    (60.0, 42.0, 42.0, 0.0)
    u_panel0  p0
    u_panel1  p1
    u_panel2  p2
    u_panel3  p3
    u_panel4  (0.0, 0.0, 0.0, 0.0)
    u_panel5  (0.0, 0.0, 0.0, 0.0)
    u_panel6  (0.0, 0.0, 0.0, 0.0)
    u_panel7  (0.0, 0.0, 0.0, 0.0)
    u_panel8  (0.0, 0.0, 0.0, 0.0)
    u_panel9  (0.0, 0.0, 0.0, 0.0)
    u_distort 0.01
    u_disp    0.25
    u_dim     0.9
    u_zoom    1.2

## 6 save / load slots, drawn from inside file_slots
transform glass_save:
    mesh True
    shader "glass.multi"
    u_only    1.0
    u_skew    glass_save_skew()
    u_freq    (60.0, 42.0, 42.0, 0.0)
    u_panel0  (0.0, 0.0, 0.0, 0.0)
    u_panel1  (0.0, 0.0, 0.0, 0.0)
    u_panel2  (0.0, 0.0, 0.0, 0.0)
    u_panel3  (0.0, 0.0, 0.0, 0.0)
    u_panel4  glass_save_rect(0)
    u_panel5  glass_save_rect(1)
    u_panel6  glass_save_rect(2)
    u_panel7  glass_save_rect(3)
    u_panel8  glass_save_rect(4)
    u_panel9  glass_save_rect(5)
    u_distort 0.01
    u_disp    0.25
    u_dim     0.9
    u_zoom    1.2

screen glass_watch():
    timer 0.02 repeat True action Function(glass_watch)

## re-applies the glass after loading a save
label after_load:
    $ glass_applied = None
    $ glass_set()
    return