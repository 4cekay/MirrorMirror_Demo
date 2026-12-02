# Initialization
init python:
    princess_name = "Posh Voice"
    doll_name = "Childish Voice"
    cat_name = "Alley Cat"

    charlie_bad_1 = False
    charlie_bad_2 = False

    # Flash Transition
    flash = Fade(0.1, 0.0, 0.25, color="#fff")
    flash_princess = Fade(0.05, 0.0, 0.25, color="#fffad556")
    flash_teddy = Fade(0.05, 0.0, 0.15, color="#93e8ff56")
    flash_charlie = Fade(0.05, 0.0, 0.15, color="#ff989856")

    # Flashback Fade
    flashback_princess = Fade(0.25, 0.0, 0.5, color="#fffad5ff")
    flashback_charlie = Fade(0.25, 0.0, 0.5, color="#ff9898ff")
    flashback_teddy = Fade(0.25, 0.0, 0.5, color="#93e8ffff")

    # Transition Credits: https://lemmasoft.renai.us/forums/viewtopic.php?t=69087
    eyesopen = ImageDissolve("irismask", 0.25)
    eyesclose = ImageDissolve("irismask", 0.1, reverse=True)

    # Filter Modes
    sepia_mode = False
    princess_mode = False

    # Duplicate Channels for Simultaneous Effects
    renpy.music.register_channel("sound2", mixer="sfx", loop=False)
    renpy.music.register_channel("sound3", mixer="sfx", loop=False)
    renpy.music.register_channel("sound4", mixer="sfx", loop=False)
    renpy.music.register_channel("ambient", mixer="sfx", loop=False)
    renpy.music.register_channel("interface", mixer="sfx", loop=False)

# Narrator Setup
define narrator = Character(None, window_style="narration", what_style="narration_text")

# Player Character Setup
define mc = Character("[player_name]", color="#F3DB61")

# Story Characters Setup
define pr = Character("[princess_name]", color="#EF839E")
define td = Character ("[doll_name]", color="#2EBDFB")
define ch = Character ("[cat_name]", color="#D34444")

# Assets Setup
image shot cat_food = Transform("/beginning_scenes/shot cat_food.png", xsize=1920, ysize=1080)
image shot cat_flashback = Transform("/beginning_scenes/shot cat_flashback.png", xsize=1920, ysize=1080)
image shot cat_chase_flashback = Transform("/beginning_scenes/shot cat_chase_flashback.png", xsize=1920, ysize=1080)
image shot gwen_squeeze_flashback = Transform("/beginning_scenes/shot gwen_squeeze_flashback.png", xsize=1920, ysize=1080)
image shot beginning_transition = Transform("/beginning_scenes/shot beginning_transition.png", xsize=1920, ysize=1080)
image shot beginning_transition_darker = Transform("/beginning_scenes/shot beginning_transition_darker.png", xsize=1920, ysize=1080)
image shot beginning_transition_darkest = Transform("/beginning_scenes/shot beginning_transition_darkest.png", xsize=1920, ysize=1080)
image shot wonderland_transition_flashback = Transform("/beginning_scenes/shot wonderland_transition_flashback.png", xsize=1920, ysize=1080)

image bg street_blurry = Transform("/backgrounds/bg street_blurry.png", xsize=1920, ysize=1080)

image bg blue_wonderland_dark = Transform("/backgrounds/bg blue_wonderland_dark.png", xsize=1920, ysize=1080)
image bg blue_wonderland_twisted_dark = Transform("/backgrounds/bg blue_wonderland_twisted_dark.png", xsize=1920, ysize=1080)
image bg pink_wonderland_dark = Transform("/backgrounds/bg pink_wonderland_dark.png", xsize=1920, ysize=1080)
image bg green_wonderland = Transform("/backgrounds/bg green_wonderland.png", xsize=1920, ysize=1080)
image bg green_wonderland_dark = Transform("/backgrounds/bg green_wonderland_dark.png", xsize=1920, ysize=1080)
image bg green_wonderland_twisted_dark = Transform("/backgrounds/bg green_wonderland_twisted_dark.png", xsize=1920, ysize=1080)

image bg castle_exterior = Transform("/backgrounds/bg castle_exterior.png", xsize=1920, ysize=1080)
image bg castle_exterior_dark = Transform("/backgrounds/bg castle_exterior_dark.png", xsize=1920, ysize=1080)
image bg castle_interior_nomirror = Transform("/backgrounds/bg castle_interior_nomirror.png", xsize=1920, ysize=1080)
image bg castle_interior_nomirror_dark = Transform("/backgrounds/bg castle_interior_nomirror_dark.png", xsize=1920, ysize=1080)
image bg castle_interior_coveredmirror = Transform("/backgrounds/bg castle_interior_coveredmirror.png", xsize=1920, ysize=1080)
image bg castle_interior_coveredmirror_dark = Transform("/backgrounds/bg castle_interior_coveredmirror_dark.png", xsize=1920, ysize=1080)
image bg castle_interior_coveredmirror_darker = Transform("/backgrounds/bg castle_interior_coveredmirror_darker.png", xsize=1920, ysize=1080)
image bg castle_interior_coveredmirror_evendarker = Transform("/backgrounds/bg castle_interior_coveredmirror_evendarker.png", xsize=1920, ysize=1080)
image bg castle_interior_coveredmirror_neardarkest = Transform("/backgrounds/bg castle_interior_coveredmirror_neardarkest.png", xsize=1920, ysize=1080)
image bg castle_interior_coveredmirror_darkest = Transform("/backgrounds/bg castle_interior_coveredmirror_darkest.png", xsize=1920, ysize=1080)

image mc princess_1 = Transform("/princess_route/mc princess_1.png", xsize=802, ysize=1080)
image princess lipstick = Transform("/princess_route/princess lipstick.png", xsize=1920, ysize=1080)
image princess lipstick_smear = Transform("/princess_route/princess lipstick_smear.png", xsize=1920, ysize=1080)

image teddy crying = Transform("/teddy_route/teddy crying.png", xsize=1920, ysize=1080)
image shot teddy_1 = Transform("/teddy_route/shot teddy_1.png", xsize=1920, ysize=1080)
image shot teddy_2 = Transform("/teddy_route/shot teddy_2.png", xsize=1920, ysize=1080)
image shot teddy_3 = Transform("/teddy_route/shot teddy_3.png", xsize=1920, ysize=1080)
image shot teddy_4 = Transform("/teddy_route/shot teddy_4.png", xsize=1920, ysize=1080)

image bg blue_wonderland_broken = Transform("/charlie_route/bg blue_wonderland_broken.png", xsize=1920, ysize=1080)
image bg blue_wonderland_broken_dark = Transform("/charlie_route/bg blue_wonderland_broken_dark.png", xsize=1920, ysize=1080)
image charlie grab = Transform("/charlie_route/charlie grab.png", xsize=1920, ysize=1080)
image shot charlie_fade = Transform("/charlie_route/shot charlie_fade.png", xsize=1920, ysize=1080)
image shot charlie_jumpscare = Transform("/charlie_route/shot charlie_jumpscare.png", xsize=1920, ysize=1080)
image shot ending_transition = Transform("/charlie_route/shot ending_transition.png", xsize=1920, ysize=1080)
image shot gwen_asleep = Transform("/charlie_route/shot gwen_asleep.png", xsize=1920, ysize=1080)
image shot gwen_awake = Transform("/charlie_route/shot gwen_awake.png", xsize=1920, ysize=1080)
image bg ending_bedroom = Transform("/charlie_route/bg ending_bedroom.png", xsize=1920, ysize=1080)
image bg ending_bedroom_dark = Transform("/charlie_route/bg ending_bedroom_dark.png", xsize=1920, ysize=1080)
image mc haircut = Transform("/charlie_route/mc haircut.png", xsize=1920, ysize=1080)
image shot cat_food_empty = Transform("/charlie_route/shot cat_food_empty.png", xsize=1920, ysize=1080)
image shot picture = Transform("/charlie_route/shot picture.png", xsize=1920, ysize=1080)
image shot no_picture = Transform("/charlie_route/shot no_picture.png", xsize=1920, ysize=1080)

image bg end_frame_crack = Transform("bg end_frame_crack.png", xsize=1920, ysize=1080)
image bg end_frame_nocrack = Transform("bg end_frame_nocrack.png", xsize=1920, ysize=1080)
image ending_text = Transform("gui/misc/ending.png", xsize=550, ysize=475)


# Filters / Effects
transform sepia_filter:
    matrixcolor (TintMatrix("#a98869") * SaturationMatrix(0.25) if sepia_mode else IdentityMatrix())

transform princess_filter:
    #matrixcolor (TintMatrix("#e5b4ebd2") * SaturationMatrix(0) if princess_mode else IdentityMatrix())
    xanchor 0.5
    xpos 0.50
    yalign 0.5
    zoom 0.6

# Three-Sprite Positioning
transform split_left:
    xanchor 0.5
    xpos 0.20
    yalign 1.0
    zoom 0.9  

transform split_center:
    xanchor 0.5
    xpos 0.50
    yalign 1.0
    zoom 0.9

transform split_right:
    xanchor 0.5
    xpos 0.80
    yalign 1.0
    zoom 0.9

# Sprite Zooms

transform zoom:
    yalign 2
    zoom 1.5

transform zoom_out:
    xpos 0.25
    ypos 0
    zoom 0.5

# Ending Frame Positioning
transform ending_text_pos:
    xanchor 0.5
    xpos 0.50
    yalign 1.0
    ypos 0.6
    zoom 0.9

transform ending_name_pos:
    xanchor 0.5
    xpos 0.50
    yalign 1.0
    ypos 0.7
    zoom 0.9


# Startup Sequence
label start:
    $ save_name = "???"

    $ player_name = renpy.input("Who are you?", default="Gwen", length=12)
    $ player_name = player_name.strip()

    if not player_name:
        $ player_name = "Gwen"

    "Always a pleasure, [player_name]."
    stop music fadeout 2.0

    "Now…"
    "Rise and shine!"

    window hide Dissolve(.2)

    jump morning_rush_1


    
label morning_rush_1:
    # 1: Morning Rush

    $ save_name = "Ch. 1: Morning Rush"

    scene bg bedroom with dissolve 
    
    mc "Ughhh…"

    "Your eyes feel even heavier after a night’s sleep."

    mc "(Psh, if you could even call it that…)"

    "Rays of the early morning sun spill through the blinds, starting the day off with its first pesky chore."


    pause 0.5
    play sound "/morning_rush_1/phone_vibrate.wav" loop volume 0.5
    play sound2 "/morning_rush_1/phone_alarm.wav" loop volume 1.0
    with flash

    mc "(Lord!)"

    play sound3 "/morning_rush_1/blanket_shuffling2.wav"
    
    "Your phone vibrates violently from the edge of the dresser, buzzing without a care as it blares the worst sound on Earth."

    stop sound3 fadeout 3.0

    play sound3 "/morning_rush_1/blanket_shuffling3.wav"

    pause 0.5
    stop sound 
    stop sound2

    mc "What time even is it...?"

    show black
    stop sound3
    play sound "/morning_rush_1/suspense_reaction.wav" volume 0.5
    with flash_charlie
    
    play sound "/morning_rush_1/blanket_shuffling1.wav"

    mc "Dammit, I’m gonna be late! I’ll have to go for a simpler look—"
    pause 0.75

    stop sound
    mc "...!"

    pause 0.75

    show shot bedroom_mirror
    play sound "/morning_rush_1/goofy_suspense_lol.wav" volume 0.25
    with flash

    mc "(I look like a banshee!)"
    
    stop sound fadeout 0.5

    mc "(Why does my face look like it lost a fight?)"
    mc "(Not to mention the bush on my head, ew.)"

    hide shot
    show black 
    with dissolve

    play sound "/morning_rush_1/rushed_hair_brushing.wav" volume 2.0

    mc "{w=0.35}Cooperate for ONCE…!"

    stop sound fadeout 0.5
    
    play sound "/morning_rush_1/rummaging1.wav" fadein 1.0

    mc "(Where did I put my ID?)"

    stop sound fadeout 1.5
    

    play sound "/morning_rush_1/rummaging2.wav" volume 0.75 fadein 1.0

    mc "(I swear I left that report on the desk.)"
    menu:
        "That was not there yesterday.":
            stop sound
            pass

    
    play sound "/morning_rush_1/bag_thud.wav"
    pause 0.5
    play sound2 "/morning_rush_1/bag_zipper.wav"


    menu:
        "That should be everything.": 
            pass

    mc "–Oh!"
    mc "I almost forgot your breakfast, sorry Char–"

    play music "/bgm/sentimental.wav" volume 0.5 fadein 1.0
    show shot cat_food
    with dissolve

    mc "{w=1.0}–lie."
    mc "..."
    mc "Right."

    menu:
        mc "..."
        "One less chore, I guess.": 
            stop music fadeout 1.5
            pass

    play sound "/morning_rush_1/deep_breath.wav" volume 2.0
    mc "(Well.)"

    hide shot
    play sound "/morning_rush_1/door_close2.wav"
    scene black
    with flash
    
    mc "(At least I’ll be on time!)"
    play sound2 "/morning_rush_1/running_inside.wav" 

    jump dead_sprint_2

label dead_sprint_2:
    # 2: Dead Sprint

    $ save_name = "Ch. 2: Dead Sprint"

    "You fling yourself out the front door abd sprint down the back stairwell to get out of the building."
    
    stop sound2 fadeout 0.5
    play sound "/dead_sprint_2/running_stairs.wav" volume 0.4

    pause 1.0

    stop sound fadeout 1.5
    play sound2 "/dead_sprint_2/door_open_close.wav"
    
    pause 1.0

    play ambient "/ambient/morning_traffic.wav" loop volume 0.85 fadein 2.0
    scene bg street_blurry with fade

    mc "(\"Better to be ugly {i}and{/i} employed, than pretty and {i}jobless.{/i}\")"

    pause 0.5
    play sound "/dead_sprint_2/car_honk1.wav" 
    with flash

    menu: 
        mc "(..!)"
        "Flip him off.":
            mc "YEAH, stick it to the pedestrian who's already running, asshole!"

            play sound "/dead_sprint_2/car_honk2.wav" 
            with flash

            mc "I'M GOING, JEEZ."
            pass

        "Cross the street faster.":
            mc "Sorry..."
            mc "(This crosswalk has no right being this long at 6 A.M.)"
            pass
            
        "Take your time crossing the street.":
            play sound "/dead_sprint_2/car_honk2.wav" 
            with flash_charlie

            "You whistle as you reach the other side of the street with a petty spring in your step."
            pass


    play sound "/dead_sprint_2/boots_running.wav"
    "You continue in a dead sprint down to the bus stop."

    pause 1.0
    $ renpy.music.set_volume(0.5, delay=0.5, channel='ambient')

    show black
    stop sound 
    play sound "/dead_sprint_2/animal_dash.wav" volume 2.0
    play sound2 "/dead_sprint_2/running_stop.wav"
    with flash

    mc "GAH–!!"

    "...until a dark little creature zooms past your feet, nearly tripping you over."

    play sound "/dead_sprint_2/meow2.wav" volume 1.5
    mc "Hey! Watch it, little guy…"

    scene shot cat
    with fade

    "You regain your balance, glancing up in the direction of the creature, and your eyes meet a sight that freezes every bone in your body still."
    pause 0.5

    $ renpy.music.set_volume(0.35, delay=0.5, channel='ambient')
    menu:
        "Charlie?": 
            pass
    
    play sound "/dead_sprint_2/meow1.wav" fadein 0.25
    ch "Mrow."

    mc "You've really lost it now, [player_name]..."
    mc "That's impossible."

    menu:
        mc "You're not..."
        "Slowly approach for a closer look.":
            mc "God, you look just like him when he was a baby..."
            
            mc "Is it really you, Charlie..? {w}\nI've missed you so much, bud."

            mc "C'mere...{w}\nLet's get you home."
            pass

        "Get to work!":

            mc "What am I doing?"
            mc "I can't afford to be losing my mind this early on a Wednesday."

            mc "You really are the spitting image of him, though..."
            mc "If it really was you..."

            "Against the better judgement of the past 10 seconds, you step back towards the cat."

            mc "I'd get fired from this crappy job a thousand times. I don't care."
            pass

        "Convince yourself you're just seeing things.":
            mc "I really need to get more sleep, this is insane."

            "You shake your head, running one chilly hand over your face with a defeated chuckle."

            mc "This has gotta be a new low, even for you, [player_name]."
            pass
        
    scene shot cat_chase
    play sound "/dead_sprint_2/meow3.wav" volume 0.4
    with flash
    pause 0.25 

    "Before you can make another move, the cat suddenly perks up and begins to sprint away from you."
    play sound2 "/dead_sprint_2/animal_scurry.wav" volume 1.5

    menu:
        "CHARLIE!":
            scene black
            with dissolve

            mc "WAIT! Come back!"

            play sound2 "/dead_sprint_2/animal_scurry.wav" volume 0.8
            "The cat takes off into the dark alleyway, leaving behind a trail of small pawprints."

            pass
        
    jump alley_chase_3

label alley_chase_3: 
    # 3: Alley Chase

    $ save_name = "Ch. 3: Alley Chase"

    "Without a second thought, {w}\nyou find yourself unable to do anything but–"

    menu:
        "RUN AFTER HIM!":
            
            play sound "/alley_chase_3/running_outside.wav" loop 
            $ renpy.music.set_volume(0.3, delay=0.5, channel='ambient')
            "You take off after the cat, abandoning the path to your bus stop and launching into a clumsy pursuit through the dark corridor."
            pass
    
    mc "Charlie! Stop-"

    stop sound fadeout 0.5
    play sound "/alley_chase_3/stumbling_outside.wav" volume 0.75 loop 

    mc "You know my cardio sucks, Char–!"
    pause 0.65
    stop sound
    play sound "/alley_chase_3/ground_impact.mp3" fadein 0.5
    show shot gwen_fall
    with flash
    mc "WHOA!"

    $ renpy.music.set_volume(0.2, delay=0.5, channel='ambient')
    pause 2.0

    scene shot gwen_dizzy
    with dissolve

    menu:
        "Ouch.":
            mc "Ugh, that really hurt."

            play sound "/alley_chase_3/clothes_wipe.wav" 
            "You get up slowly, hand firm on your now-pounding head."

            pass 
    
    scene black
    with dissolve

    mc "...Charlie?"
    
    play sound "/alley_chase_3/dusting_clothing.wav"

    $ renpy.music.set_volume(0.15, delay=0.3, channel='ambient')
    mc "Damn. A dead en-"

    scene shot tight_alley
    with dissolve

    play sound "/alley_chase_3/chime_glimmer.wav" fadein 0.2

    "As you reach the wall, the dim light of the alley reveals a dangerously tight opening."

    menu:
        mc "Uh..."
        "If there's a will, there's a way?":

            scene black with fade
        
            play sound "/morning_rush_1/deep_breath.wav" volume 0.75 fadein 0.2

            "You steel yourself with a shivering inhale, shedding your coat and letting the extra bulk fall onto the ground."
            play sound2 "/alley_chase_3/take_off_jacket.wav" volume 1.5

            mc "I swear, if my eyes have been playing tricks on me all morning..."
            
            pass
    
    
    "You begin to squeeze your frame through the gap."
    
    scene shot gwen_squeeze
    play sound "/alley_chase_3/alley_squeeze.wav" loop 
    with dissolve

    menu:
        "Charlie!":
            mc "Where are you? {w}Please still be there..."
            pass
    
    menu:
        "Go further.":
            mc "Gah!"

            show shot gwen_squeeze_darker with dissolve 

            pass
    

    mc "You're really giving me a tough time here, huh, Charlie?"
    mc "(At least I'm no stranger to things going sideways...)"

    menu: 
        "Almost!":
            menu:
                "There!":
                    pass
    
    mc "Hold on, Charlie!"

    stop sound fadeout 0.5
    play sound2 "/alley_chase_3/alley_shove.wav"

    pause 0.5

    play sound2 "/alley_chase_3/falling_carpet.wav" volume 0.75 fadein 0.75
    scene black
    with flash

    "Your knees buckle as you reach the end and force yourself out with all your strength, barely catching yourself against the rough brick wall."

    play sound "/alley_chase_3/portal.mp3" volume 0.5 fadein 1.0

    $ renpy.music.set_volume(0.75, delay=0.5, channel='sound')
    "As you stumble up, you feel the world begin to spin."

    play sound2 "/alley_chase_3/whoosh4.mp3"
    show shot beginning_transition_darkest 
    with dissolve

    "As your eyes finish adjusting, you finally notice the sparks and colours beginning to whirl around you."

    show shot beginning_transition_darker with dissolve

    mc "Huh?"

    play sound3 "/alley_chase_3/whoosh1.wav"
    show shot beginning_transition with dissolve
    "Before you can take another step, the colourful vortex ramps up violently, seemingly sucking you in with no effort."

    menu:
        "HOLD ON-!":
            stop sound fadeout 1.0
            scene shot wonderland_transition
            with flash

            pause 0.5
            play sound "/alley_chase_3/whoosh_magic.mp3"
            mc "{w=0.5}AHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHH!"
            pause 0.5
            play sound4 "/alley_chase_3/whoosh3.wav"
            pause 0.25 
            
            pass
    
    jump welcome_to_wonderland_4    
    
label welcome_to_wonderland_4:
    # 4: Welcome to Wonderland

    $ save_name = "Ch. 4: Welcome to Wonderland"
    
    scene black 
    with dissolve

    pause 0.5
    stop ambient fadeout 1.0
    play sound "/welcome_to_wonderland_4/fallplop1.wav"
    with flash

    pause 0.75


    "While waiting for the pounding in your head to quell, you realize the world has gone quiet."
    "..."
    "{i}Too quiet.{/i}"

    mc "(There's no way it's this quiet outside at 7 A.M. on a weekday.)"

    "All at once, your senses zone back in, making you very aware of your current face-down, flat-as-a-pancake position on the ground."

    menu:
        "Get UP, loser!":
            play ambient "/ambient/delirium.mp3" fadein 1.0
            scene bg wonderland_dark with eyesopen
            
            play sound "/welcome_to_wonderland_4/standing_up.wav" 
            "You scramble up to your feet, dusting yourself off."
            pass
    
    pause 0.75

    stop ambient 
    play sound2 "/morning_rush_1/suspense_reaction.wav" volume 0.5 fadein 0.25
    show black 
    with eyesclose

    mc "{i}Ohmygosh{/i}, this is so embarrassing."

    hide black
    scene bg wonderland_dark 
    with eyesopen
    
    mc "Where even {i}are{/i} you, Charl-"
    
    play music "/bgm/wonderland_theme.mp3" fadein 4.0
    show bg wonderland with dissolve

    mc "{w=1.0}... {w=0.5}\n...{w=0.5}\n..."
    
    mc "WHERE THE HELL AM I?"

    $ renpy.music.set_volume(0.5, delay=2.0, channel='music')

    mc "{w=1.0}Did I just die?"

    "You continue down the road, left with little options outside of marvelling at the mirage of colours making up the world around you."
    
    mc "Seriously, what {i}is{/i} this place?"

    jump meeting_charlie_5

label meeting_charlie_5:

    $ save_name = "Ch. 5: Meeting Charlie"

    $ cat_name = "???"

    stop music fadeout 1.5
    play sound "/alley_chase_3/chime_glimmer.wav" fadein 0.2
    with flash_charlie

    ch "{i}[player_name!u]{/i}?!"

    play ambient "/ambient/comedy_sneaking.wav" fadein 0.5 loop
    "You whip around in the voice's direction immediately."
    
    mc "Who's there?!"
    
    "A nearby shuffle clues you in, and you squint as a scraggly cat-like person slowly emerges from behind cover."

    mc "What the—"

    
    play sound "/meeting_charlie_5/clothing_rustle.wav" volume 0.6 fadein 1.0
    show charlie shy with dissolve

    $ cat_name = "Cat?"
    ch "What are you doing here, [player_name]?"

    $ cat_name = "Person?"
    ch "How did you even get here?"

    mc "What—"
    mc "How do you know my name?"

    "Sensing fear in the creature instead, you slowly continue towards it for a closer look."

    mc "Are those ears... real?"
    mc "What even are you?"

    "The creature winces and begans to back off."
  
    $ cat_name = "Cat-Person?"
    ch "We don't have time for all these questions, [player_name]. \nYou can't be here!"
    ch "You have to go back from where you came!"

    show charlie neutral with dissolve
    "You back off from the creature and stomp back to the path, searching wildly for a nonexistent exit before hollering back."

    mc "And how do you propose I do that? There aren't exactly any emergency exits!"
    mc "I sorta just...{w=0.75} fell from the sky!"

    "The cat-person groans and leaves its station to join you on the path."

    show charlie angry
    $ cat_name = "Cat Person"
    ch "You've gotta remember {i}something{/i}.\nPeople don't just end up in a place like this!"

    mc "Well, {b}clearly{/b}, I have!"

    play sound "/meeting_charlie_5/grassy_steps.wav" volume 0.75 fadein 0.5
    "You don't even turn around when you hear another pair of footsteps start following after yours."

    mc "All I did was follow my cat into an alley—"

    stop ambient fadeout 1.5
    
    $ eyesclose = ImageDissolve("irismask", 0.5, reverse=True)
    scene black with eyesclose

    mc "I followed my cat.{w}\nMy {i}dead{/i} cat.{w}\nInto a dark, creepy alleyway!"

    "You bury your face in your hands, trying very hard not to have a total meltdown in the most colourful place on earth."

    play sound "/meeting_charlie_5/soft_steps.wav" volume 0.45 fadein 0.2
    "You hear some soft steps around you, and when you open your eyes..."

    $ eyesopen = ImageDissolve("irismask", 0.75)
    scene bg wonderland_dark with eyesopen
    show charlie neutral_one_hand with dissolve

    "The cloaked creature is crouched down with you, one clawed hand outstretched."

    play music "/bgm/charlie_theme.mp3" fadein 1.5
    ch "Come on, [player_name]."

    mc "...{w=0.75}How do you even know my name again?"

    "The creature hesitates, averting its single-eyed gaze away for a second as a thought creeps up on you."

    show shot cat_flashback with flash
    pause 1.5
    show shot cat_chase_flashback with flash
    pause 1.5
    show shot gwen_squeeze_flashback with flash
    pause 1.5
    show shot wonderland_transition_flashback with flash
    pause 1.5 

    scene bg wonderland_dark with dissolve
    show charlie neutral_hood

    menu:
        "Charlie?":
            mc "Could it really be you?"
            pass
    
    $ cat_name = "Charlie?"

    show charlie shy with dissolve
    ch "[player_name]..."

    mc "(That collar...)"

    mc "{w=1.25}Charlie?"
    mc "It's really you, isn't it?"

    $ cat_name = "Charlie"

    show charlie neutral with dissolve

    ch "..."
    ch "[player_name], I know this is a lot to take in."

    mc "Your eye."

    ch "...!"

    mc "You got that scar from a nasty stray, right before we rescued you."

    "A flood of emotions begin to fill you, and your hand trembles in Charlie's clawed, yet soft grip."

    mc "(I can't believe it.)"

    "You finally stand up, not letting go of Charlie's hand."

    mc "How is this even possible? I feel like I'm dreaming..."

    menu:
        "I have Charlie back.":
            mc "I've missed you so much, did you know that?"
            mc "I never thought I'd get to tell you that again."
            
            "Despite the tears now spilling from your eyes, you break into the realest smile you've worn in months."
            pass

    ch "[player_name], I'm so sorry."

    mc "No! Nothing was your fault, buddy, not ever."
    mc "I'm just glad to be here with you again."

    show bg wonderland with dissolve
    "You finally notice the colourful world surrounding you both once more."

    mc "Wherever {i}here{/i} even is, haha."

    "Charlie averts his gaze, looking down at his feet as he gently takes his hand out of your grasp." 
    show charlie neutral_one_hand with dissolve
    "His expression is somber in a way you had yet to see."


    stop music fadeout 0.5
    play sound "/meeting_charlie_5/record_scratch.wav" fadein 0.2
    ch "You can't be here with me, [player_name]."

    pause 0.75
    menu:

        "How could you say that to me?": # pained, grief-absorbed response
            $ charlie_bad_1 = True

            show bg wonderland_dark with dissolve
            
            mc "Don't you know how devastated I was to lose you?"
            mc "I was so lonely, I could barely leave my bed when I woke up and remembered that you were gone!"
            mc "Now that we're together again, I'm not leaving your side if I can help it!"

            pass

        "I'm already here, though.": # copium response, still some hints of pragmatism
            show bg wonderland_dark with dissolve

            mc "I'm literally right here, Charlie."
            mc "For better or for worse, something led me here."
            mc "And I'm pretty sure that \"something\" was you! "

            show charlie shy with dissolve

            ch "No..."
            ch "Even you {i}did{/i} see me, I'd never lead you to a place like this."

            "You scoff incredulously, gesturing to the world of colour around you."
            
            mc "You mean to a literal fairytale land?"
            mc "There are worse places to be on a Wednesday morning, if you ask me!"

            ch "That's not what I mean."

            mc "You have to lighten up, Charlie."
            mc "Let's go see what the rest of this place has to offer!"

            pass

        "Aren't you happy to see me, too?": # sentimental, potentially unhealthy response
            show bg wonderland_dark with dissolve

            "You can't help your voice breaking as you look at Charlie with pleading eyes."

            mc "I've been so lonely without you, y'know that?"
            
            show charlie neutral with dissolve
            
            mc "I have NO ONE to talk to, NOTHING on the foot of my bed when I wake up."

            show charlie shy with dissolve 

            mc "I can't even look at our pictures anymore!"
            
            "You wipe furiously at the tears rolling down your face as you try to get ahold of yourself."

            menu:

                "Maybe I don't belong here, but neither do you!":
                    $ charlie_bad_1 = True

                    show charlie angry with dissolve
                    ch "You're {i}really{/i} not listening, [player_name]!"

                    mc "Listening to what?!"
                    mc "To you telling me to leave after I'd just gotten you back?!"
                    mc "No, y'know what?"

                    show charlie neutral with dissolve

                    mc "I'm done arguing."
                    mc "I'm just gonna show you what a real good time we can have in a place like this instead!"

                    pass

    show charlie neutral_one_hand with dissolve 

    ch "Huh? No, I—"

    play music "/bgm/wonderland_theme.mp3" volume 0.85 fadein 4.0
    
    pause 1.0

    show charlie angry with flash_charlie
    ch "Stop it, [player_name]!"

    ch "You can't stay here!"

    mc "...{w=0.5}Says who?"

    play sound "/meeting_princess_6/dragged_steps.wav" volume 0.75 fadein 0.25 loop

    "You march on forward, taking Charlie in the direction of a rainbow mushroom cluster."
    jump meeting_princess_6

label meeting_princess_6:

    $ save_name = "Ch. 6: Meeting the Princess"

    scene bg blue_wonderland with dissolve
    mc "Look at those things! Are they native to this place?"

    stop sound fadeout 1.5
    
    $ renpy.music.set_volume(0.06, delay=0.85, channel="music")

    "The only reply you hear is a startled gasp before you feel yourself collide with something {i}poofy{/i}," 
    
    play sound "/meeting_princess_6/cloth_impact.wav" volume 1.5
    play sound2 "/meeting_princess_6/princess_gasp.wav" volume 1.5
    show black with flash
    pause 0.5

    play sound "/meeting_princess_6/collide_fall.wav" volume 0.3 fadein 0.25
    "...Sending yourself back to the ground in an inelegant tumble."

    pr "Now, what adorable thing has the cat dragged in this time~?"

    "An almost sing-songy voice rings above you, and before you can even look up, you feel a shadow looming over you."

    scene bg blue_wonderland_dark with eyesopen
    pause 1.0
    play sound "/meeting_princess_6/twinkle1.wav" volume 0.75 fadein 0.5
    show princess surprise_both_hands 
    with dissolve
    pause 1.0

    $ princess_name = "???"

    $ princess_name = "Princess"
    "She laughs at your astonishment, eyes dazzling with an amused curiosity."
    show princess neutral with dissolve

    "You can't help but get lost in the golden-crowned whirlwind of flouncy pink standing above you."

    mc "Me? Uh, I..."
    mc "Oh, wow. You’re really pretty."
    
    pr "Naturally! Anything less than perfection is hardly worth the effort, no?"

    pr "However did you make it here in such a state anyway? You'd never have been permitted past my gates, you poor thing."
    
    show princess neutral
    scene bg castle_exterior_dark with dissolve
    
    play sound "/meeting_charlie_5/clothing_rustle.wav" volume 0.4 fadein 0.25
    "Suddenly feeling even more out of place, you scramble up, dusting yourself off. You eye the massive pink doors looming above you."

    $ renpy.music.set_volume(0.35, delay=1.5, channel="music")
    play sound2 "/meeting_princess_6/twinkle2.wav" volume 0.5 fadein 0.25
    show bg castle_exterior 
    with dissolve

    stop sound2 fadeout 2.0
    pause 1.0
    
    mc "I don’t really know myself, I was just with a friend and—"

    "You finally realize that your hand had slipped from Charlie's and turn back."

    # show bg 

    "He may as well have vanished into thin air."

    mc "I— He was right here, I don't underst—"

    show princess surprise_both_hands with dissolve
    pr "Who might that be? Everyone who resides here is, of course, acquainted with me, so I daresay I'll have met them."
    
    show princess smile_one_hand with dissolve
    "The princess leans down, very close, head tilted as she smiles and waves a graceful hand."

    mc "It's alright. I'm sure they're fine."
    
    show bg castle_exterior_dark with dissolve
    show princess neutral
    pause 0.75
    mc "(Her smile though... From here, it feels almost familiar...)"
    
    show princess smile with dissolve
    pr "If you say so~"

    show bg castle_exterior with dissolve
    show princess smile_both_hands
    pr "Well anyhow, no need to dwell on that insignificant nonsense now that you’ve met the only one you'll ever need around here!"

    show princess surprise_one_hand with dissolve
    pr "Now, first order of business, we must get you out of those rags!"


    show princess neutral_one_hand with dissolve
    mc "(I guess I must seem like a beggar in comparison, huh? Her shoes alone are probably worth more than my entire lifestyle.)"

    show princess smile_one_hand with dissolve 
    pr "No need to worry your poor little self about that, though!."
    pr "You'll be coming to join me in the castle. We'll get you fixed up right away."
    
    show princess neutral with dissolve
    mc "(Is there really time for this? I need to find Charlie.)"
    mc "That's very kind of you, but I really should go check on my friend."

    hide princess with dissolve
    show bg castle_exterior_dark with dissolve
    pause 0.5

    $ renpy.music.set_volume(0.1, delay=1.0, channel="music")
    play sound "/morning_rush_1/suspense_reaction.wav" volume 0.5
    show bg castle_exterior 
    with flash_princess
    
    pr "Oh, there's no need to concern yourself with all that!"

    show princess smile_both_hands with dissolve
    pr "I can handle it all. After all, I do know everyone who knows everyone around here!"

    show bg castle_exterior with dissolve
    mc "That's very kind of you, but maybe after I—"

    show princess angry with dissolve
    "The Princess' face darkens slightly before she huffs and begins to turn away."
    pause 0.75 

    $ renpy.music.set_volume(0.0, delay=0.35, channel="music")
    show bg castle_exterior_dark with dissolve
    pr "Honestly, turning down royalty?"
    pr "How unbecoming."


    play sound "/meeting_princess_6/heels_walking.wav"
    pause 1.0
    stop sound fadeout 0.5
    show princess neutral_one_hand with dissolve
    pr "But because I'm true to my word, as your {i}gracious{/i} host,{w=0.75}\nand only friend in sight, really,{w=1}\nI'll get everything ready for when you get tired of walking around in {i}all that{/i} and come knocking."
    
    show princess surprise with dissolve
    pr "You best make up your mind quickly, though!"

    hide princess with dissolve
    play sound2 "/meeting_princess_6/fabric_whoosh.wav" volume 0.75 fadein 0.25
    show bg castle_exterior 
    with flash_princess

    play sound "/meeting_princess_6/heels_walking.wav" loop
    pr "Just knock once you've come to your senses."
    
    stop sound fadeout 3.0
    pr "Ta ta~!"

    play sound2 "/meeting_princess_6/castle_door.wav" 
    "Next thing you know, she's gone, leaving nothing but the castle doors in your face."

    $ renpy.music.set_volume(0.75, delay=2.0, channel="music")

    jump meeting_teddy_7

label meeting_teddy_7:

    $ save_name = "Ch. 7: Meeting Teddy"

    #scene bg blue_wonderland_dark with fade
    # SFX: FOOSTEPS

    scene bg blue_wonderland with dissolve

    mc "(If I was a magical spirit cat, where would I go to hide from a sparkly princess?)"

    # SFX: FURTHER FOOTSTEPS

    mc "CHAR{w=0.5}-LIEEEEEE!"

    "In your futile attempts at gathering clues from the nearby fauna, you don't notice the next unlucky obstacle until it's too late."

    show black with flash
    mc "Oof!"

    "It sends you stumbling back, though luckily whatever {i}it{/i} was happened to be soft and squishy enough to keep you on your feet this time."
    show bg blue_wonderland_dark
    hide black with dissolve

    mc "(...Wait, what did I just bump into?)"

    show teddy sprite with flash_teddy
    td "Sorry ma'am!"

    $ doll_name = "Floating Doll Kid?!"
    mc "AHHHHH!"

    show teddy frown_tilt with flash_teddy
    td "AHHHHH!"

    "You nearly trip over your own feet backing away from the {i}armed and floating doll{/i}, who in fairness, seems equally frightened by your scream."

    show bg blue_wonderland with dissolve

    mc "Why are you floating?!"

    show teddy frown with dissolve
    td "Hey! It's not nice to ask why someone's floating!"
    td "It's not like I ask why you're {i}walking!{/i}"

    show teddy smile with dissolve
    td "But it's okay! Everyone makes mistakes, and I'd rather make a new friend today!"

    show bg blue_wonderland with dissolve
    td "I'm Teddy! What's your name?"

    $ doll_name = "Teddy"

    show teddy neutral_tilt with dissolve
    "He examines you with two unmistakeably button eyes."

    td "You know, you kinda look like this other lady I see around sometimes."
    td "But she's always wearing these big, poofy clothes so I don't think she even sees me most days."

    mc "...Thanks?{w}\nI'm [player_name]."

    show teddy smile with dissolve

    # SFX: CONTINUE WALKING

    show bg wonderland with dissolve
    td "Wow! I had a friend named [player_name] too!"

    show teddy frown with dissolve
    td "I haven't seen her in so long, though. I wonder if she even remembers me..."

    show bg wonderland_dark with dissolve
    show teddy frown_tilt with dissolve
    mc "It's almost funny, his little frown looks just like..."

    mc "You remind me a lot of a friend I used to have, too."
    mc "His name was Theodore, but everyone also called him Teddy."
    mc "He was my next-door neighbour, and my best friend."

    show bg wonderland with dissolve 
    show teddy smile with dissolve
    td "No way, me too!"
    show teddy frown
    td "But I like \"Teddy\" way better. \"Theodore\" sounds like it's for grown-ups, yuck!"

    "You can't help but giggle at his childish response."
    "It would be too easy to get lost in nostalgia if it wasn't for the floating Teddy beside you."

    show teddy frown_tilt 
    td "Don't laugh at me! You're just like my friend, [player_name]!"

    show teddy neutral with dissolve

    mc "Sorry, sorry."
    mc "It's just been so long... I haven't seen my Teddy since we were 8."
    mc "So you might not recognize me now, hah!"

    show bg wonderland with dissolve
    show teddy smile with dissolve

    td "No way! You're [player_name]?!"

    mc "So you recognize me now?"
    mc "It's really you?"

    show teddy smile_tilt with dissolve
    td "Of course I do, and of course it is!"

    "He begans to float ahead of you in excitement, looking around from side-to-side."

    show teddy neutral_tilt
    td "Do you see any other \"me\"'s around here, huh?"

    show teddy smile with dissolve
    td "I missed you so much!"

    mc "I missed you more!"
    mc "You promised to write me! I never heard from you again!"
    
    show teddy frown with dissolve
    td "I'm sorry, [player_name]. I guess things got in the way, huh..."

    show teddy smile
    td "But not anymore!"

    mc "What do you mean?"

    td "Now that you're here, we can make up for all that lost time!"


    show teddy frown_tilt with dissolve
    td "Remember when you'd come over and play? It would always cheer you up!"
    td "You look so tired now...{w}and I missed you!"
    td "So just one game? {w=0.75}{i}Pleeeeease?{/i}"

    "You take a deep breath, willing yourself not to give in to Teddy's pleading eyes, before a shuffling in your periphery catches your attention."

    jump point_of_no_return
    
label point_of_no_return:

    $ save_name = "Interlude"
    
    scene bg blue_wonderland_dark with fade

    show charlie neutral_hood with flash_charlie
    ch "...!"

    pause 0.75
    show charlie shy with dissolve
    pause 0.5
    hide charlie with flash_charlie

    mc "(Charlie!)"

    show bg blue_wonderland with dissolve
    "Before you can bolt after him, Charlie disappears into a small forest of candied flora in the distance."

    show bg green_wonderland_dark with dissolve
    show teddy frown with dissolve
    "You turn to Teddy, suppressing a few obscenities in the face of the little boy, and force out what you hope is a cheeky grin."

    mc "Why don't you warm up, Teddy?"
    mc "I'll catch up with ya later, after I go check on something!"

    show teddy frown_tilt
    td "You promise?"

    "He holds out stitched-up pinky."
    "You link your littlest finger with his..."

    mc "Promise."

    "...then take off in Charlie's direction."

    scene bg wonderland with fade

    mc "CHARLIE!"
    "You hear no reply, leaving you alone with your thoughts and the most surreal view."

    show bg wonderland_dark with dissolve 

    "Emotions well up in your chest as you look upon the horizon and recall the unforgettable encounters you've had in this peculiar land."

    show bg wonderland_dark with dissolve
    
    show charlie smile with dissolve
    "A lost companion, found once more..."
    hide charlie with dissolve

    show princess smile with dissolve
    "Wildest dreams made reality..."
    hide princess with dissolve

    show teddy smile with dissolve
    "The gateway to better times living only in memory..."
    hide teddy with dissolve

    jump final_choice

label final_choice: 

    $ save_name = "Final Choice"

    show charlie neutral at split_left
    show princess neutral at split_center
    show teddy neutral at split_right
    with dissolve

    "The inexplicable draw in your heart has become impossible to ignore."
    "For the first time, you are certain of where the road before you leads."

    menu: 
        "To the forest, reuniting with Charlie at last.":
            hide princess
            hide teddy
            with dissolve

            show charlie neutral_hood at center with dissolve
            pause 1.5

            menu:
                "Are you sure?"
                "Yes.":
                    "Your ending has been written."
                    jump charlie_route_8

                "NO WAIT GO BACK!":
                    "PLEASE click carefully, we don't have all day."
                    jump final_choice


        "To the castle, where the Princess awaits your presence.":
            hide charlie
            hide teddy
            with dissolve

            show princess smile_both_hands at center with dissolve
            pause 1.5

            menu:
                "Are you sure?"
                "Yes.":
                    "Your ending has been written."
                    jump princess_route_8

                "NO WAIT GO BACK!":
                    "PLEASE click carefully, we don't have all day."
                    jump final_choice
            

        "To the greener grass, for sunnier days with Teddy.":
            hide charlie
            hide princess
            with dissolve

            show teddy candy_hands at center with dissolve
            pause 1.5

            menu:
                "Are you sure?"
                "Yes.":
                    "Your ending has been written."
                    jump teddy_route_8

                "NO WAIT GO BACK!":
                    "PLEASE click carefully, we don't have all day."
                    jump final_choice        

label princess_route_8:

    $ save_name = "Epilogue: Fairest of Them All"

    scene bg castle_exterior with fade

    "You arrive at the castle entrance. Even looking up at the tall doors fills you with a strong sense of inadequacy."

    show bg castle_exterior_dark with dissolve
    "You're ushered inside not even a moment after the doors open."

    scene bg castle_interior_coveredmirror with fade

    mc "(Funny, I almost miss the colourful eyesore of the world outside.)"
    pause 1.0

    show bg castle_interior_coveredmirror_dark with dissolve
    # SFX: HEELS CLICK-CLACK DOWN THE HALLWAY
    show text "SFX: HEELS CLICK-CLACK DOWN THE HALLWAY" with dissolve
    pause 0.75

    # SFX: DOOR SLAMS OPEN
    show text "SFX: DOOR SLAMS OPEN" with flash

    mc "...!"

    show princess neutral_both_hands with dissolve
    pr "Welcome [player_name]!"
    pr "I knew you had some smarts up in that head of yours!"

    mc "Thanks again for the invite." 
    mc "This room is very... {w}pink!"
    
    show bg castle_interior_coveredmirror with dissolve
    show princess surprise_both_hands
    pr "I know, isn't it lovely?"
    pr "And you will have your very own room here! How exciting."
    
    "You blink in confusion."

    mc "Oh, I’m just visiting for the day."

    show princess smile with dissolve
    "The princess laughs, stepping into a closet and rummaging around."
    pause 0.75
    hide princess with dissolve

    pr "Don’t be silly." 
    pr "How could you leave? Anything you could ever want is right here."

    show bg castle_interior_coveredmirror_dark with dissolve
    mc "..."

    show princess surprise_both_hands with dissolve
    "The princess emerges from the closet moments later, shoving a pink dress into your hands with a dazzling grin."

    show bg castle_interior_coveredmirror with dissolve

    pr "Well? Go on and change!"

    mc  "Wait, for me? No no, I couldn't—"

    show princess smile with dissolve
    pr "Of course it's for you, silly."

    show princess smile at zoom with dissolve  
    "The Princess leans in closer, her gaze unsettling."
    show princess neutral at zoom with dissolve

    show bg castle_interior_coveredmirror_dark with dissolve
    pr "All of it is for you."
    pr "Anything, and everything, {w}\nthat you could ever possibly want..."
    pr "{w=0.75}...[player_name]."

    hide princess with dissolve

    show bg castle_interior_coveredmirror with dissolve
    "With a flick of her wrist, the princess whisks the sheet away from the mirror."
    pause 0.35
    show bg castle_interior_nomirror with dissolve
    pause 0.25
    show mirror sprite at zoom_out with flash_princess
    pause 0.75
    
    "There you stand beside her, the two of you framed in gilded glass."

    hide mirror with dissolve
    "She holds the dress over your body, sizing you up in the mirror."
    pause 0.75

    show princess neutral at left with dissolve

    pr "It's perfect, isn't it?"

    "The princess smiles at your reflection, her lips tilting up in a familiar way."
    "For the first time, you notice how similar some of your features are."

    show mc princess_1 at right with dissolve
    "Studying her expression, you try to mimic her smile."
    
    pause 1.0
    hide mc
    show princess smile_both_hands 
    with dissolve

    pr "Well, put it on then!"

    "She leaves the dress in your hands, strolling over to the door."

    hide princess with dissolve

    pr "Don’t keep me waiting too long~"

    "With a rustle of silk, the door closes with a gentle click—"
    "and she's gone."

    show bg castle_interior_nomirror_dark with dissolve
    "Alone at last, you can't help but stare at all the ways you fall short in comparison."

    mc "(Can I really wear something so pink and eye-catching?)"
    mc "(Even if I put it on, it won’t look as good on me.)"

    "You glance over at the closed door, knowing the Princess waits behind it."
    
    mc "Just hurry up, [player_name]. Stop overthinking."

    pause 1.5
    # SFX: GETTING DRESSED FABRIC 

    "A dainty knock sounds on the other side of the door."

    pr "Are you finished? I’m coming in!"

    show bg castle_interior_nomirror with dissolve
    show princess neutral with dissolve
    "Stepping back inside, the Princess looks you over, before humming with half-hearted satisfaction."

    show princess neutral_one_hand with dissolve
    pr "Well... {w=1}it’s certainly a {i}start!{/i}" 

    show princess surprise_both_hands with dissolve
    pr "But don’t you just feel so much better already?"

    show bg castle_interior_nomirror_dark with dissolve
    hide princess with dissolve
    "She steps in front of you, blocking your view of the mirror while throwing the cover back on."

    show bg castle_interior_coveredmirror_dark with dissolve
    pause 0.75

    show princess smile_both_hands with dissolve
    pr "No need for that thing anymore!"
    show princess smile_one_hand with dissolve
    pr "At least not while I'm here to give your lucky little self allll the tips you could possibly need!"

    show princess neutral_one_hand
    mc "I’m just not sure if stuff like this really suits me."

    show princess surprise_both_hands with dissolve
    pr "Not {i}yet{/i}, it doesn't!"
    pr "But just you wait, the makeover has yet to be completed."
    
    show bg castle_interior_coveredmirror_darker with dissolve
    hide princess with dissolve

    pause 1.5
    #SFX: MAKEUP BRUSHING AND STUFF

    pr "We’ll just have to give you a little makeup, {w=0.85}fill in those gaunt cheeks."

    $ princess_mode =  True
    show mc princess_filtered_1 at princess_filter with dissolve

    pr "Isn’t this just so. {w=0.5}Much. {w=0.5}Better!"

    mc "Really? Do I look pretty now?"

    hide mc with dissolve

    show princess smile_both_hands with dissolve
    "The Princess laughs, a hand flying up to cover her mouth."
    "Your eyes catch on her nails: perfectly groomed and lacquered."

    pr "Are you seriously doubting me?"

    show princess surprise_one_hand with dissolve
    pr "Why, we could almost be twins!"

    show princess smile_one_hand
    pr "We’ll have your nails done of course—there’s absolutely no room for sloppiness."

    show bg castle_interior_coveredmirror_evendarker with dissolve
    hide princess with dissolve

    pause 2.0
    #SFX: INCREASINGLY CONCERNING TINKERING NOISE
    
    show mc princess_2 at princess_filter with dissolve

    "You admire your nails, freshly painted with a coat of bubblegum pink."

    mc "(I wonder why I was so hesitant before.)"
    mc "(I look so much better~!)"

    hide mc with dissolve

    show princess smile_one_hand with dissolve
    pr "That’s more like it!" 

    show princess surprise_one_hand
    pr "Now, for a finishing touch:"

    show bg castle_interior_coveredmirror_neardarkest with dissolve
    hide princess with dissolve

    pause 2.0
    #SFX: LIPSTICK CAP, FOOTSTEPS GETTING CLOSER
    
    pr "Every princess needs a signature look, and it’s never complete without lipstick!"
    pr "Lucky for you, I’ve got just the thing!"

    pause 0.85
    show princess lipstick with dissolve

    mc "Isn’t this {i}your{/i} colour? Are you sure it matches me?"

    "The Princess' lips twist into a wicked smile."

    pr "{i}Ours{/i} now."

    pause 0.85
    show princess lipstick_smear with dissolve

    #SFX: PUTTING ON LIPSTICK

    pr "Perfect." 
    pr "Aren’t you glad you decided to stay~?"

    hide princess
    show mc princess_3 at princess_filter 
    with dissolve

    mc "You’re so right!"
    mc "I don't know what I was thinking before!"

    hide mc
    show princess smile_both_hands with dissolve

    mc "Thank you so much, your Highness. I really appreciate everything!"
    mc "I hope my time here will let me grow to be just like you."

    show bg castle_interior_coveredmirror_darkest with dissolve
    hide princess with dissolve

    pr "Oh, we still have much left to do!"

    #SFX: VERY CONCERNING SOUND EFFECTS LIKE GO CRAZY PUT CONSTRUCTION SOUNDS FOR ALL I CARE PUT A BUZZSAW
    show text "SFX: VERY CONCERNING SOUND EFFECTS LIKE GO CRAZY PUT CONSTRUCTION SOUNDS FOR ALL I CARE PUT A BUZZSAW" with flash_princess

    pause 2.0
    show princess surprise_one_hand with dissolve
    pr "Anything less than perfection is not acceptable!"
    pause 1.0
    show princess neutral with dissolve
    pause 1.5

    show mc princess_4 at princess_filter with dissolve

    mc "Whatever you say!" 
    mc "We have all the time in the world here now."

    pause 2.5
    
    scene bg end_frame_nocrack with fade
    pause 0.85
    show bg end_frame_crack with flash_princess
    show text "\"THE FAIREST OF THEM ALL\""

    "The End{w=1.5}...?"

    return

label teddy_route_8:

    $ save_name = "Epilogue: Forever in Everland"

    scene bg green_wonderland with fade

    mc "Teddy! I'm back, let's play!"

    "You spot him at the bottom of one of the hills, slumped down on the grass."
    show bg green_wonderland_dark with dissolve
    mc "Huh? Is he... {w=0.5}crying?"

    show bg green_wonderland_twisted_dark
    show teddy crying
    with dissolve

    td "WAAAA! Where are youuuu, [player_name]?!?"
    td "Did you leave me again?"

    "He lets out a loud sniffle, batting at the grass with his lollipop."

    td "You can have anything here! Why won’t you stay with me?!"
    td "Look—!"
    td "Even my tears turn into candy when I'm sad, \nso nothing stays forever bad!"

    "Teddy’s high-pitched cries cut through the air, accompanied by the soft clinks of candy falling to the ground."
    
    hide teddy with dissolve
    show bg green_wonderland_dark with dissolve
    mc "Teddy..."
    
    show bg green_wonderland with dissolve

    mc "Hey! Teddy!"
    "You wave wildly in the air as you jog over to his side."

    "Teddy immediately perks up, his frown turning upside-down as he floats up from his spot on the grass."

    show teddy smile_tilt with dissolve
    td "[player_name]?!"

    "Both memories of your old friend and Teddy's infectious excitement in this moment tug at your heartstrings."
    
    td "Yippee!"
    td "You finally came back! I knew you would!"

    mc "Of course I did! I pinky-promised, didn't I?"

    show teddy smile with dissolve
    td "Now we can play together forever and ever!!!"

    "You laugh, patting him on his soft, plush head."
    mc "Forever's a pretty long time, Teddy, but I suppose I can stay a bit longer."

    show teddy neutral
    td "Yeah, yeah, but you've gotta stick around for a long while."
    td "You can have anything here! It's always so bright and beautiful!"
    td "Plus, you'll never grow old with all this—"

    show teddy candy_hands with flash_teddy
    pause 0.5
    td "CANDY!"
    
    hide teddy
    show bg green_wonderland_dark 
    with dissolve

    mc "That's... {w=0.75}real candy...!"

    show teddy neutral with dissolve
    mc "...!"

    "The taste of citrus and sugar greet your tastebuds, and you turn to Teddy with wide eyes."

    show bg green_wonderland
    mc "This is the best orange candy I've ever had!"

    show teddy smile with dissolve
    td "I know right?!"
    td "And the best part is: {w}I never run out, it's an endless supply!"
    td "You don't have to worry about any boring adult stuff like groceries when you're here with me."
    show teddy smile_tilt with dissolve
    td "So just come play with me for a bit longer!"

    show teddy neutral_tilt
    show bg green_wonderland_dark with dissolve 
    "You feel the grin forming on your lips as you watch Teddy's expectant expression."

    show bg green_wonderland with dissolve
    mc "Oh, alright, fine! I'll play hooky with you today."
    mc "They probably won't even miss me at work today. I mean, I sure aren't!"
    
    show teddy smile with dissolve
    "You can't help but simply laugh along with him, letting the wind carry your worries away in the sweet, sweet air."
  
    scene shot teddy_1 with fade
    "Time flies when you're with Teddy, lively days blending into beautiful nights."

    td "Even the sky changes whenever you want!"
    td "With some practice, I'm sure you'll be able to float just like me and reach for the stars."
    td "That's the magic of this place!"

    "He whirls around in the air, stopping to pose and point at the night sky."

    td "There's no real sun to tell you you're late, or make you feel tomorrow creeping up."
    td "Time never has to move forward again, if you don't want it to!"


    "You let him whisk you off, laughing as you run alongside him."
    mc "(The way he speaks and the words he says...)"
    mc "(It's straight out of a storybook.)"

    "You allow yourself one last wistful breath before you let the moment sweep you light off your feet."

    scene shot teddy_2 with fade 

    # SFX:  CHILD LAUGHING SUBTLE
    show text "SFX: CHILD LAUGHING SUBTLE"

    td "Aren't they pretty, [player_name]?"
    td "All these flowers are ours too!"
    td "We can make flower crowns just like we used to, and eat candy until our bellies ache without a care in the world."
    
    mc "That sounds awesome, Teddy!"

    td "Yeah it does! Every day of the week, all the time!"

    mc "Yeah..."
    mc "Every day..."

    "And true to your promises, you do so."
    "Day after day."
    "After day."
    "{w=2}After... {w}\nday."

    #Boredom begins to seep into the crevices of your mind.

    scene shot teddy_3 with fade
    # SFX: CHILD LAUGHING MORE
    show text "SFX: CHILD LAUGHING MORE"

    td "What are you waiting for, [player_name]?!"
    td "Let's go to more places! The further we go, the more fun we have!" 
    td "You wouldn't wanna go back to all that stuff from outside, right? Like before?"
    td "Blegh!" 

    mc "Sorry, Teddy. I must've zoned out for a second there."

    "You follow him through the land as per usual, but find that your mind is elsewhere today."

    mc "(...When {i}is{/i} today?)"

    "You wonder how much time has passed as Teddy takes you across the peaks and valleys you've now grown used to."

    td "Hey, why'd you stop smiling, [player_name]?"
    
    mc "I'm sorry, Teddy. Head in the clouds today, I guess."

    td "You're zoning out a lot today, [player_name]!"
    td "We're supposed to be playing together!"

    mc "I know, I'm so—"

    td "Who else is gonna play with you, huh?!"
    td "Your dead cat?!"

    "You're taken aback by his outburst, but its those words specifically that hit way too close for comfort, even with Teddy."

    mc "Hey! Don't you talk about Charlie like that!"

    td "Charlie this, Charlie that!"
    td "I'm so sick of that stupid cat, he's not even here!"
    
    mc "Teddy, that's ENOU—"

    td "No! You've been like this every day!"
    
    "He takes your hand and begins dragging you along the trail before you can react."

    td "I'll find you a new Charlie."
    td "TEN new Charlies, if you want!"
    td "Then we can finally go back to playing together!"
    td "{w=1.5}Just like you promised."

    scene shot teddy_4 with fade

    "Nowadays, it's impossible to tell if even the sunrise or sunset is real."
    "It's only the same games, in the same places, every single minute of every hour of every would-be day."

    td "Why don't you want to play with me anymore?!"
    td "I thought you wanted to forget all that stupid adult stuff and have fun all day long."

    mc "(...)"

    "You stare at Teddy, lips parted but unable to croak out a sound."
    "Talking to him has gotten harder and harder."
    
    td "I gave you everything so you wouldn't have to go back to your miserable, boring life, and you're still acting like a baby!"

    "Yet, all you can feel right now is {i}stuck{/i}."
    "In place.{w}\nIn time.{w}\nIn this world."

    td "Look around you, [player_name]!"
    td "Nobody wants a washed-up grownup who can't keep up with life anymore just because you had no other friends but your cat."
    
    "Forever,"

    td "You're ruining everything just like you always do!"

    "and ever,"

    td "No wonder you have nobody."
    td "If I wasn't here with you, you'd be all alone again."

    "and ever."

    pause 2.5
    
    scene bg end_frame_nocrack with fade
    pause 0.85
    show bg end_frame_crack with flash_teddy
    show text "\"FOREVER IN EVERLAND\""

    "The End{w=1.5}...?"

    return

label charlie_route_8:

    $ save_name = "Ch. 8: Final Farewell"
    
    scene bg blue_wonderland with fade

    "You proceed in the direction you saw Charlie retreat to, treading carefully to avoid stirring up a ruckus and alerting him."

    "After some sneaking about, you catch a vague glimpse of a familiar pointy-eared hood sticking out from behind a fluorescent bush."

    show bg blue_wonderland_dark
    show charlie neutral_hood
    with dissolve

    mc "(Charlie...!)"

    hide charlie with dissolve 
   
    ch "!!!"
    show charlie angry with flash_charlie
        
    "The figure behind the bush screeches in surprise, springing out from behind to land behind you with a hiss."
    hide charlie with dissolve
    
    mc "Sorry!"

    "Charlie's face softens upon recognizing you, retracting his defensive stance to curl up within himself."
    
    show charlie shy with dissolve

    ch "[player_name], I thought I told you to leave this place..."

    menu:
        "I couldn't just leave you here.": # sentimental, still trying to cope and reason
            show charlie neutral_one_hand with dissolve 

            mc "I don't even know where I am or how I got here!"
            mc "You're the only thing I know here, the only thing that makes sense."
            
            show charlie neutral with dissolve

            "Charlie is silent for a moment, his eyes betraying a flash of conflict."
            pause 1.0

            show charlie shy with dissolve
            ch "I'm okay, [player_name], see?"
           
            mc "I don't get it."
            mc "You're here."
            mc "Against all odds, we're together again."

            "You muster up a smile for him, hoping it's enough to convey some confidence over the tremble in your voice."

            pass

        "Do you really hate me that much?": # desperate, heartbroken, goes over the edge emotionally
            $ charlie_bad_2 = True

            show charlie neutral_one_hand with flash_charlie

            mc "Dammit, Charlie!"
            mc "I'd been miserable for {i}months{/i} since that day!"
            mc "Can't you at least {i}pretend{/i} to be happy to see me?!\nLike you missed me even half as much as I missed you?"

            ch "I—"

            show charlie shy with dissolve
            ch "[player_name], of course I did..."
            ch "I just don't know what I can say to—"

            mc "Just {i}be{/i} here with me!"
            mc "Let me take care of you again!"
            mc "Let me be your [player_name] again..."
            
            mc "I promise I can still take good care of you, Charlie."
            mc "I can't leave you behind."

            pass

        "You totally disappeared on me earlier!": # inquiring more info, opening other doors that could potentially be detrimental.
            mc "Where did you go, anyway?"
            mc "I don't remember you being very scared of princesses, but I guess I never had anything {i}poofy{/i} in my wardrobe."

            show charlie angry with dissolve
            "Charlie's face contorts with displeasure at the mention of the Princess, hissing vehemently."

            ch "You have to stay away from her, and anyone else like here in this place, [player_name]."

            mc "What— Why?"
           
            ch "Don't fall for it!{w}\nAny of it!"
            ch "This is why I told you to get out as soon as I saw you!"

            menu:
                "I can take care of myself.": # insisting that you can handle yourself, potentially detrimental
                    show charlie neutral with dissolve 
                    mc "It's been duly noted, I promise, but I can look out for myself."
                    mc "I like to think I'm still capable of judging who I can and can't trust, y'know."
                    

                    "Charlie shakes his head, his simmering frustration clearly getting close to boiling over."
                    show charlie angry with dissolve
                    ch "They'll have you believing all of it is fine and dandy so you'll let your guard down!"

                    menu:
                        "You're being paranoid.": # dismissing Charlie's warnings about Wonderland
                            $ charlie_bad_2 = True

                            show charlie angry with dissolve 
                            ch "This isn't a joke, [player_name]!"

                            mc "It isn't a joke to me!"
                            mc "Having you back is NOT a joke to me!"

                            show charlie neutral_one_hand with dissolve 
                            pause 1.0

                            show charlie neutral with dissolve 
                            mc "If anything, it's a blessing."
                            mc "This place allowed me to see you again."
                            mc "As long as I've got you with me, I know everything will be alright."

                            ch "..."

                            pass
                        
                        "That's why I have to stick with you!": # acknowledging Charlie's deeper knowledge
                            mc "Clearly you know more about this place, right?"
                            mc "All the more reason for me to stay by you, then!"
                           
                            show charlie neutral_one_hand with dissolve
                            mc "Just like you've always done."
                            mc "So {i}please{/i}, Charlie. Stay by my side here."
                            mc "Look out for me, and let me look out for you."
                            
                            pass

                        
                "But I'm supposed to trust {i}you?{/i}": # aggressive option, doubting Charlie now too
                    $ charlie_bad_2 = True

                    show charlie neutral_one_hand
                    "You shake your head in disbelief, chuckling at his hypocrisy."

                    mc "Y'know, since you've been telling me what to do since we got here."
                    mc "Which, by the way, is also on YOU for leading me here!"

                    show charlie angry
                    ch "I {i}didn't{/i} lead you here!"
                    ch "How many times do I have to tell you—"

                    show charlie neutral with dissolve
                    mc "How many times do I have to tell {i}you{/i} that I'm not leaving without you!"

                    pass

    show charlie neutral_one_hand with dissolve 

    ch "[player_name]..."
    ch "You don't need to worry about me, I promise."

    mc "We {i}just{/i} met again. Can't we just explore this place a little more?"
    mc "It’s so much better than back home, don't you think?"
    
    show charlie neutral with dissolve 
    "Charlie shakes his head, clearly growing tired of arguing."

    "You frown, unsure of what you could possibly say to get through to him."

    mc "(Does he want me to go away that badly?)"

    mc "Come on, Charlie... I just got here."
    mc "It’s the first time the world has felt so bright in ages!"

    show charlie angry with dissolve 
    ch "Snap out of it, [player_name]."
    ch "You’re not supposed to be here, this isn’t a place for you."

    show charlie neutral with flash_charlie
    mc "STOP SAYING THAT!"
    "You finally lose your cool, snapping at Charlie as your heart breaks in two."

    mc "I don't know how I got here, but YOU'RE here, and that's all I really care about!"

    mc "I’ve been so lonely without you, Charlie. So lonely, it feels like I could drown in it some days."
    mc "Then I get this miracle of an opportunity to have you back, and all you have to say is \"leave\"?"


    show charlie neutral_one_hand with dissolve 
    "Charlie reaches out and puts one clawed hand on your shoulder."
    "You look up at him and see your own heartbreak reflected in his eye."

    ch "I’m sorry [player_name], I truly am."
    ch "I miss you every day. But..."
    
    "He averts his gaze for a moment, as if looking into your eyes would hold back the words he must say."

    ch "We can’t be together anymore, I think you know that."
    ch "...{w=1.5}It's time to let me go."
    
    mc "How could I let go just like that? Everything reminds me of you!" 
    mc "I can't stop thinking about whether there was {i}anything{/i} I could've done differently to buy us some more time!"

    show bg blue_wonderland_twisted_dark with dissolve 
    ch "You’re meant to be in the real world, living a real life.{w}\nThis place can't give you that."

    "You don't want to agree with him, but find yourself growing too exhausted to think up a rebuttal."

    mc "I still don't know I even got here, let alone how to get out."
    mc "Can I really not just stay with you?"
    mc "I don’t know how to live life without you— without my only friend."
    mc "I don't have anyone, or anything to go back to there, Charlie."
    mc "Can't we just build a new life here, together?"


    show charlie neutral with dissolve 
    ch "It’s okay to be sad and grieve, [player_name]."

    show charlie smile_one_hand with dissolve 
    ch "As long as eventually... you allow yourself to move forward, and take me with you in {i}here{/i}."

    mc "I just want more time with you... {w}It feels like we never got to say goodbye."

    show charlie smile with dissolve 
    ch "Oh, [player_name]."
    ch "You were the light in my life. {w}\nYou gave me a whole new life full of love, and I'll never, ever forget that."
    ch "I only hope that one day, you can allow your own life the same love you brought into mine."

    show charlie neutral with dissolve 
    mc "Living is so hard, Charlie."
    mc "Look at me, I'm pathetic."

    hide charlie with dissolve 
    "Charlie shakes his head, bringing his forehead to yours and his voice down to a mere whisper."

    ch "Don’t say that about yourself."
    ch "You were my world, [player_name]..."
    ch "...but {i}your{/i} world doesn’t end with me."

    show bg blue_wonderland with dissolve
    "You take in the warmth for another moment, trying to memorize the way it fills the cold emptiness you've felt every day since Charlie's passing."
    
    show charlie smile with dissolve 

    "The corners of his eyes crinkle as he lets out one last shaky breath."

    ch "Don't worry about me, [player_name]."
    ch "I'll be alright here, as long as you keep me with you in your heart."
    ch "You've done an amazing job taking care of me, so now it's time to take care of yourself, too."

    show bg blue_wonderland_twisted_dark with dissolve 
    "You feel a crackle in the air,{w}\nthen another,{w}\nand another."
    
    hide charlie with dissolve 
    "Charlie slowly begins to pull away from you as your senses begin to tingle with sparks."

    show bg blue_wonderland_broken with flash_charlie
    mc "W-WAIT!"
    
    "You grab hold onto Charlie, holding him back as if he'd disappear the moment you let go."
    show charlie grab with dissolve

    if charlie_bad_1 and charlie_bad_2:
        menu:
            "Don't let go.":
                jump charlie_bad_9

    elif charlie_bad_1 or charlie_bad_2:
        menu:
            "Say one last goodbye.":
                jump charlie_good_9

            "Don't let go.":
                jump charlie_bad_9
        
    else:
        menu:
            "Say one last goodbye":
                jump charlie_good_9

label charlie_good_9:

    $ save_name = "Epilogue: Don't Forget Me Come Daybreak"

    ch "Huh?"

    show charlie neutral with dissolve
    
    "Charlie turns around to face you once more, wearing an expression of equal parts concerned and confused."

    "You force yourself to meet his gaze through your tear-blurred eyes, steeling yourself one last time with a shaky inhale."

    menu: 
        "Goodbye, Charlie.":
            pass
    
    mc "{w=1.5}I'll never, ever forget you."

    show charlie smile with dissolve
    ch "...Heh."
    ch "You better not."

    # SFX: SHIMMERING
    "He turns to face you as colourful sparks shimmer and sizzle around you, dimming the bright lights of this once-vibrant world."

    scene shot charlie_fade with fade
    ch "Goodbye, [player_name]."

    "You feel a force pulling the two of you apart."
    "You take in the sight of Charlie's reassuring grin one last time as he begins to disintegrate into sparkles."
    "You look down to your hands, which have begun to do the same as the world around you dims completely."

    "Until..."
    #SFX: GLASS SHATTERING
    show black with flash

    "It shatters into complete darkness."
    pause 0.5

    "You are left with nothing but a stunning, weightless silence—"
    hide black
    show shot ending_transition
    with dissolve
    "—until a bright light calls out to you from a distance, sending colourful stars soaring around you."

    # add flicker transition if possible    
    scene black with eyesclose

    # SFX: ALARM RINGING

    "You feel a wamrth on one side of your face as you're greeted by an unwelcome ringing in your ears."

    show shot gwen_asleep with dissolve 
    "You open your eyes just to immediately close them upon taking in the sunlight."
    "You simply lay there for some time while your alarm continues its assault on your ears."
    pause 1.0
    
    show shot gwen_awake with dissolve
    "It isn't until you open them back up to stare at the ceiling that you realize the tears rolling down your face, dampening your pillow."

    show shot gwen_asleep with dissolve
    "You attribute it to lingering traces of a bad dream, or perhaps a sleepy hallucination."
    "Either way, you heave yourself up with a sigh."

    show bg ending_bedroom with dissolve
    "You finally turn to the side, silencing the phone vibrating frantically on your nightstand."

    show bg ending_bedroom_dark with dissolve
    mc "Oh, Charlie..."
    mc "(You'd be so disappointed to see our place like this, huh...?)"
    mc "(I'm sorry for letting you down, buddy.)"

    show bg ending_bedroom with dissolve
    "Ready to face the music, you turn to the rest of your room and grimace at the sight of it."
    mc "(Well, it's not as if I can leave it like this forever.)"

    mc "(Ugh, something must've fallen off the shelf and hit it while I was asleep.)"

    "You stare blankly at the sight, catching a glimpse of yourself in the remaining shards."

    mc "(I {i}have{/i} been meaning to cut my hair for a while...)"
    
    "You pick up one of the mirror's shards off of the ground,"
    #SFX: CUTTING HAIR

    show mc haircut with flash_princess
    "and slice off the blonde ends of your hair."

    pause 1.0
    hide mc with dissolve

    hide bg
    hide shot
    show black
    with dissolve 

    # SFX: footsteps
    "You retreat to the kitchen to grab a bin for the rest of the shards and hair on the floor."

    show shot cat_food with dissolve 
    
    mc "(Oh.)"

    "You crouch down by the bowl, taking a deep breath at the sight of Charlie's name before picking it up for the first time this year."

    show shot cat_food_empty with dissolve
    pause 1.5

    show shot no_picture with dissolve
    "After putting the bowl away, your eyes land on the empty spot by the windowsill."
    "You've wiped away the tears by now, but it still feels wrong to see that spot unoccupied."

    #SFX: FOOSTEPS

    show bg ending_bedroom with fade 


    #SFX: HASTILY PICKING SOMETHING UP
    pause 1.0

    mc "(C'mere, Charles...)"

    #SFX: FOOTSTEPS
    #SFX: PUTTING SOMETHING DOWN

    pause 0.85
    hide bg
    show shot picture 
    with fade
    pause 0.85

    mc "There ya go, buddy."
    mc "...Your favourite spot."

    "You stare at the sunlit picture for a moment, a bittersweet ache washing over you."
    pause 2.5
    
    scene bg end_frame_nocrack with fade
    pause 0.25
    show ending_text at ending_text_pos with dissolve 
    pause 0.85
    show text "\"DON'T FORGET ME COME DAYBREAK\"" at ending_name_pos with dissolve 

    "{w}Thank you for playing."

    return

label charlie_bad_9:

    $ save_name = "Epilogue: Trapped in Tomorrow"

    show bg blue_wonderland_twisted_dark with dissolve

    ch "[player_name], what are you doing?"

    "You bite your lip, heart aching at the sudden fear in Charlie's voice."
    "But the longer you look at him... the harder it becomes to let go."

    hide bg 
    hide charlie
    show black
    with dissolve

    mc "I'm not letting go of you!"
    mc "Not again!"

    pause 0.5
    show charlie angry
    with flash_charlie
    ch "Are you serious?!"

    scene bg blue_wonderland_twisted_dark
    show charlie angry
    with dissolve
    ch "We're running out of time, [player_name]!"
    ch "You'll get stuck here!"
    
    mc "I don't {i}care{/i} if I get stuck here!"

    ch "You don't know what you're talking about, [player_name]!"
    ch "The longer you stay here, the more it'll hurt."

    show charlie neutral with flash_charlie
    "You laugh wryly in response, shaking your head."

    mc "You really don't see it, do you, Charlie?" 
    mc "I'm MISERABLE."
    mc "I hate my life!"
    mc "I hate myself!"
    mc "I hate waking up,{w}\nand going to my dead-end job,{w}\nand coming home to {i}nothing{/i} and {i}nobody{/i}!"
    mc "{w=0.85}I have nothing left, Charlie."

    show bg blue_wonderland_broken with flash

    mc "I don't wanna go back, Charlie!"
    mc "I don't care where this place is, it's better than whatever's waiting for me back home!"

    show charlie shy with dissolve
    ch "I'm sorry—"

    mc "No, you're not!"

    pause 0.5
    show charlie neutral with dissolve 
    ch "{w=0.75}[player_name]..."

    show bg blue_wonderland_broken_dark
    show charlie neutral_one_hand 
    with flash_charlie
    mc "If you really were sorry, you wouldn't LEAVE ME AGAIN!"
    ch "...!"

    "You can only feel desperation, and sheer anguish, as Charlie looks back at you with one big, shiny, heartbroken eye."

    mc "We can be best friends again, and start a new life here!"

    "You can feel your teeth chattering and your hands shaking as you stare at him expectantly."

    show charlie neutral with dissolve
    pause 1.5

    scene black
    hide bg
    show charlie neutral
    with dissolve

    mc "...Charlie?"
    pause 2.0
    #SFX: DEEP BREATH

    show shot charlie_jumpscare with flash_charlie
    mc "...!"

    "Charlie whips around, catching you off-guard and grabbing your shoulders."

    mc "Charlie..."

    ch "I keep telling you to go because I {i}DON'T WANT YOU HERE{/i}."

    "You're rendered utterly speechless."

    ch "It's YOUR fault that I died!"
    ch "Why couldn't you have taken better care of me, [player_name]?"
  
    mc "Ch-Charlie, {w=0.5}I did everything I could!"
    
    ch "Well {i}clearly{/i} it wasn't good enough, was it?"

    "He hisses in your face, tears beginning to flow down his face."

    ch "I still wound up here, didn't I?"

    "You feel your heart shatter with his every word."

    ch "You just can't listen to anyone else, can you?"

    pause 0.75
    "You let out one shuddering breath as your tears continue to fall silently."

    ch "LEAVE.{w=0.75} ME.{w=0.75} ALONE."

    pause 2.0
    hide shot
    hide charlie
    show black
    with dissolve
    "You start to feel dizzy under his grip and the weight of his words."

    # SFX: THUD
    "Luckily, Charlie lets go off you, letting you fall and turning his back on you without a second glance."

    show charlie shy with dissolve

    ch "{w=1.5}(I'm so, so sorry, [player_name].)"
    ch "(I hope you'll find it in your heart to forgive me, someday.)"

    hide charlie with dissolve
    ch "{w=1.0}(...In the real world.)"
    pause 1.0

    show bg blue_wonderland_broken with dissolve
    pause 0.75
    show bg blue_wonderland_broken_dark with dissolve
    pause 0.5
    "You feel colour around you begin to drain, fading out into a vast nothing as the cracks grow and expand."
    
    show shot ending_transition with dissolve
    pause 1.0
    "Until you lose even that."
    hide shot 
    hide bg
    with dissolve

    "Leaving you with nothing, and nobody, but—"

    #SFX: ALARM
    scene bg ending_bedroom_dark with flash
    
    mc "GAH!"

    show bg ending_bedroom with dissolve
    mc "(God, that had to have been the worst sleep I've had in ages.)"

    show shot gwen_asleep with dissolve 
    "One glance at your room was all it took to decide that the bed was the better option."

    scene black
    hide shot
    hide bg
    with dissolve
    "So you simply lay there for a while longer."

    # SFX: ALARM fading out
    "With nobody but your restless thought and feelings."
    "The loneliness,{w}\nthe disappointment, {w}\nthe crippling devastation of waking up to another day."
    pause 1.0
    "Just like yesterday."
    "And the day before that."

    pause 2.0
    
    scene bg end_frame_nocrack with fade
    pause 0.85
    show bg end_frame_crack with flash
    show text "\"TRAPPED IN TOMORROW\""

    "The End{w=1.5}...?"
    
    return
