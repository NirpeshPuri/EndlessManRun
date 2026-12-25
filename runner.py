# ============================================================
#  3D ENDLESS RUNNER — INFINITE WORLD
#  File: C:\Users\dell\Desktop\PythonProjects\EndlessRunnerGame\runner.py
#  Run:  python runner.py
# ============================================================

# from ursina import *
# import random, os, math

# # ---------------- APP ----------------
# app = Ursina(title="3D Endless Runner — Infinite")
# window.color = color.rgb(135, 206, 250)
# window.fps_counter.enabled = False

# scene.fog_color = color.rgb(180, 210, 240)
# scene.fog_density = 0.008          # fog hides tile popping

# # ---------------- PATHS ----------------
# TEX_DIR   = os.path.join("assets", "textures")
# SOUND_DIR = os.path.join("assets", "sounds")

# def tex(name):
#     p = os.path.join(TEX_DIR, name)
#     return p if os.path.exists(p) else None

# def load_sound(name, loop=False, volume=0.5):
#     p = os.path.join(SOUND_DIR, name)
#     if os.path.exists(p):
#         return Audio(p, loop=loop, volume=volume, autoplay=False)
#     return None

# sfx_jump  = load_sound("jump.wav",  volume=0.6)
# sfx_coin  = load_sound("coin.wav",  volume=0.6)
# sfx_hit   = load_sound("hit.wav",   volume=0.8)
# sfx_click = load_sound("click.wav", volume=0.7)
# bg_music  = load_sound("music.wav", loop=True, volume=0.25)

# # ---------------- HIGH SCORE ----------------
# HIGHSCORE_FILE = "highscore.txt"

# def load_high_score():
#     try:
#         with open(HIGHSCORE_FILE) as f:
#             return int(f.read().strip() or 0)
#     except (FileNotFoundError, ValueError):
#         return 0

# def save_high_score(s):
#     try:
#         with open(HIGHSCORE_FILE, "w") as f:
#             f.write(str(int(s)))
#     except OSError:
#         pass

# high_score = load_high_score()

# # ---------------- STATE ----------------
# speed = 12
# lane_x = [-3, 0, 3]
# player_lane = 1
# lane_switch_speed = 10

# is_grounded = True
# jump_velocity = 0
# gravity = 25
# jump_strength = 9

# score = 0
# game_over = False
# state = "MENU"

# obstacles = []
# coins = []
# obstacle_spawn_timer = 0
# coin_spawn_timer = 0
# run_cycle = 0.0
# spawn_cursor_z = 40

# # ============================================================
# #  TEXTURE HELPER
# # ============================================================

# def make_texture(name, tile=True):
#     path = tex(name)
#     if not path:
#         return None
#     t = load_texture(path)
#     t.filtering = 'bilinear'
#     if tile:
#         try:
#             t.repeat = True
#         except Exception:
#             pass
#     return t

# # ============================================================
# #  HUMAN
# # ============================================================

# def build_human():
#     human = Entity(position=(0, 0, 0))

#     shirt_t = make_texture("shirt.png", tile=False)
#     skin_t  = make_texture("skin.png",  tile=False)
#     jeans_t = make_texture("jeans.png", tile=False)

#     human.torso = Entity(parent=human, model='cube',
#                          texture=shirt_t, color=color.white,
#                          scale=(0.9, 1.1, 0.5), position=(0, 1.35, 0))
#     Entity(parent=human, model='cube', color=color.rgb(40, 60, 110),
#            scale=(0.85, 0.25, 0.45), position=(0, 0.75, 0))
#     human.head = Entity(parent=human, model='sphere',
#                         texture=skin_t, color=color.white,
#                         scale=(0.55, 0.6, 0.55), position=(0, 2.15, 0))
#     Entity(parent=human, model='cube', color=color.rgb(240, 190, 150),
#            scale=(0.25, 0.2, 0.25), position=(0, 1.88, 0))
#     # Eyes face +Z
#     Entity(parent=human.head, model='sphere', color=color.white,
#            scale=(0.12, 0.12, 0.06), position=(-0.15, 0.05, 0.25))
#     Entity(parent=human.head, model='sphere', color=color.white,
#            scale=(0.12, 0.12, 0.06), position=( 0.15, 0.05, 0.25))
#     Entity(parent=human.head, model='sphere', color=color.black,
#            scale=(0.06, 0.06, 0.04), position=(-0.15, 0.05, 0.27))
#     Entity(parent=human.head, model='sphere', color=color.black,
#            scale=(0.06, 0.06, 0.04), position=( 0.15, 0.05, 0.27))
#     Entity(parent=human.head, model='sphere', color=color.rgb(60, 40, 20),
#            scale=(0.58, 0.35, 0.58), position=(0, 0.18, -0.05))

#     def make_arm(side):
#         sh = Entity(parent=human, position=(side * 0.62, 1.75, 0))
#         Entity(parent=sh, model='cube', texture=shirt_t, color=color.white,
#                scale=(0.25, 0.5, 0.25), position=(0, -0.25, 0))
#         el = Entity(parent=sh, position=(0, -0.5, 0))
#         Entity(parent=el, model='cube', texture=skin_t, color=color.white,
#                scale=(0.22, 0.5, 0.22), position=(0, -0.25, 0))
#         Entity(parent=el, model='sphere', texture=skin_t, color=color.white,
#                scale=(0.25, 0.25, 0.25), position=(0, -0.55, 0))
#         return sh, el

#     human.arm_l_shoulder, human.arm_l_elbow = make_arm(-1)
#     human.arm_r_shoulder, human.arm_r_elbow = make_arm(+1)

#     def make_leg(side):
#         hip = Entity(parent=human, position=(side * 0.25, 0.75, 0))
#         Entity(parent=hip, model='cube', texture=jeans_t, color=color.white,
#                scale=(0.32, 0.55, 0.32), position=(0, -0.28, 0))
#         knee = Entity(parent=hip, position=(0, -0.55, 0))
#         Entity(parent=knee, model='cube', texture=jeans_t, color=color.white,
#                scale=(0.28, 0.5, 0.28), position=(0, -0.25, 0))
#         Entity(parent=knee, model='cube', color=color.rgb(30, 30, 30),
#                scale=(0.32, 0.18, 0.55), position=(0, -0.55, 0.08))
#         return hip, knee

#     human.leg_l_hip, human.leg_l_knee = make_leg(-1)
#     human.leg_r_hip, human.leg_r_knee = make_leg(+1)

#     return human

# player = build_human()

# # ============================================================
# #  RUN ANIMATION
# # ============================================================

# def animate_run(t, intensity=1.0):
#     phase = t * 11.0
#     leg_amp = 55 * intensity
#     arm_amp = 45 * intensity

#     l_hip = math.sin(phase) * leg_amp
#     l_knee = -max(0, math.sin(phase + math.pi/2)) * 75 * intensity
#     player.leg_l_hip.rotation_x = l_hip
#     player.leg_l_knee.rotation_x = l_knee

#     r_hip = math.sin(phase + math.pi) * leg_amp
#     r_knee = -max(0, math.sin(phase + math.pi + math.pi/2)) * 75 * intensity
#     player.leg_r_hip.rotation_x = r_hip
#     player.leg_r_knee.rotation_x = r_knee

#     player.arm_l_shoulder.rotation_x = -math.sin(phase) * arm_amp
#     player.arm_l_elbow.rotation_x = 70 * intensity
#     player.arm_r_shoulder.rotation_x = -math.sin(phase + math.pi) * arm_amp
#     player.arm_r_elbow.rotation_x = 70 * intensity

#     bob = abs(math.sin(phase)) * 0.09 * intensity
#     player.torso.y = 1.35 + bob
#     player.head.y  = 2.15 + bob

#     player.torso.rotation_x = 12 * intensity
#     player.head.rotation_x  = 6  * intensity

# def animate_jump():
#     player.leg_l_hip.rotation_x = -50
#     player.leg_r_hip.rotation_x = -50
#     player.leg_l_knee.rotation_x = -100
#     player.leg_r_knee.rotation_x = -100
#     player.arm_l_shoulder.rotation_x = -130
#     player.arm_r_shoulder.rotation_x = -130
#     player.arm_l_elbow.rotation_x = 60
#     player.arm_r_elbow.rotation_x = 60
#     player.torso.rotation_x = -5

# def reset_pose():
#     for p in (player.arm_l_shoulder, player.arm_r_shoulder,
#               player.arm_l_elbow, player.arm_r_elbow,
#               player.leg_l_hip, player.leg_r_hip,
#               player.leg_l_knee, player.leg_r_knee):
#         p.rotation_x = 0
#     player.torso.rotation_x = 0
#     player.head.rotation_x = 0
#     player.torso.y = 1.35
#     player.head.y = 2.15

# # ============================================================
# #  CAMERA
# # ============================================================

# camera.position = (0, 4.2, -7.5)
# camera.rotation = (15, 0, 0)
# camera.fov = 75

# def update_camera(dt):
#     target_pos = Vec3(player.x * 0.4, 4.2, player.z - 7.5)
#     camera.position = lerp(camera.position, target_pos, min(1, dt * 6))
#     look_target = Vec3(player.x * 0.5, 1.6, player.z + 15)
#     camera.look_at(look_target)

# # ============================================================
# #  INFINITE WORLD — TILE POOL
# # ============================================================

# # A "tile" is a 20-unit-long piece of world.
# # Tiles are stored in a list. When one falls behind the player,
# # it is destroyed and a new one is created ahead.
# TILE_LEN = 20
# TILE_AHEAD = 10        # create tiles up to (player.z + 10 * TILE_LEN) = 200 ahead
# TILE_BEHIND = 2        # destroy tiles that are more than 2*TILE_LEN behind

# world_tiles = []       # list of dicts: {'z_center', 'pieces': [entities]}
# next_tile_z = 0        # z-center of the next tile to create

# def spawn_tile(z_center):
#     """Create one 20-unit-long world tile at z_center."""
#     pieces = []

#     half = TILE_LEN / 2

#     # --- Grass ground segment ---
#     pieces.append(Entity(
#         model='plane',
#         texture=make_texture("grass.png"),
#         texture_scale=(6, 4),                 # 4 tiles across 20 units
#         color=color.rgb(120, 160, 100),
#         scale=(30, 1, TILE_LEN + 1),          # overlap to prevent gaps
#         position=(0, 0, z_center),
#     ))

#     # --- Road segment ---
#     pieces.append(Entity(
#         model='cube',
#         texture=make_texture("road.png"),
#         texture_scale=(3, 4),
#         color=color.white,
#         scale=(10, 0.1, TILE_LEN + 1),
#         position=(0, 0.05, z_center),
#     ))

#     # --- Lane markings for this tile ---
#     z_start = z_center - half
#     z_end = z_center + half
#     z = z_start
#     while z < z_end:
#         pieces.append(Entity(model='cube', color=color.rgb(240, 240, 200),
#                              scale=(0.15, 0.06, 3),
#                              position=(-1.5, 0.12, z)))
#         pieces.append(Entity(model='cube', color=color.rgb(240, 240, 200),
#                              scale=(0.15, 0.06, 3),
#                              position=( 1.5, 0.12, z)))
#         z += 8

#     # --- Trees + rocks on the sides ---
#     n_decor = 4
#     for i in range(n_decor):
#         z = random.uniform(z_start, z_end)
#         side = random.choice([-1, 1])
#         x = side * random.uniform(6.5, 12)
#         if random.random() < 0.75:
#             # tree
#             pieces.append(Entity(model='cube',
#                                  texture=make_texture("bark.png"),
#                                  texture_scale=(1, 3), color=color.white,
#                                  scale=(0.5, 2.5, 0.5),
#                                  position=(x, 1.25, z)))
#             pieces.append(Entity(model='sphere',
#                                  texture=make_texture("leaves.png"),
#                                  texture_scale=(2, 2), color=color.white,
#                                  scale=(2.5, 3.0, 2.5),
#                                  position=(x, 3.8, z)))
#             pieces.append(Entity(model='sphere',
#                                  texture=make_texture("leaves.png"),
#                                  texture_scale=(2, 2), color=color.white,
#                                  scale=(1.8, 2.0, 1.8),
#                                  position=(x, 5.0, z)))
#         else:
#             # rock
#             pieces.append(Entity(model='sphere',
#                                  texture=make_texture("rock.png", tile=False),
#                                  color=color.white,
#                                  scale=(random.uniform(0.8, 1.5),
#                                         random.uniform(0.5, 1.0),
#                                         random.uniform(0.8, 1.5)),
#                                  position=(x, 0.4, z)))

#     # --- Clouds overhead ---
#     if random.random() < 0.6:
#         cx = random.uniform(-30, 30)
#         cy = random.uniform(12, 22)
#         for _ in range(3):
#             pieces.append(Entity(model='sphere', color=color.white,
#                                  scale=(random.uniform(3, 5),
#                                         random.uniform(1.5, 2.5),
#                                         random.uniform(2, 4)),
#                                  position=(cx + random.uniform(-2, 2), cy,
#                                            z_center + random.uniform(-2, 2))))

#     world_tiles.append({'z_center': z_center, 'pieces': pieces})

# def destroy_tile(tile):
#     for p in tile['pieces']:
#         destroy(p)

# def update_world():
#     """Create tiles ahead, destroy tiles behind — forever."""
#     global next_tile_z

#     # Create tiles up to player.z + TILE_AHEAD * TILE_LEN
#     while next_tile_z < player.z + TILE_AHEAD * TILE_LEN:
#         spawn_tile(next_tile_z)
#         next_tile_z += TILE_LEN

#     # Destroy tiles that are too far behind
#     for tile in world_tiles[:]:
#         if tile['z_center'] < player.z - TILE_BEHIND * TILE_LEN:
#             destroy_tile(tile)
#             world_tiles.remove(tile)

# # Global lights + sky (static, always present)
# sun = DirectionalLight(shadows=True)
# sun.rotation = (50, -30, 0)
# sun.color = color.rgb(255, 240, 200)
# AmbientLight(color=color.rgba(120, 120, 140, 255))
# Sky()

# # ============================================================
# #  OBSTACLES + COINS — SPAWN AHEAD, STATIC
# # ============================================================

# def spawn_obstacle_at(z):
#     lane = random.choice(lane_x)

#     if random.random() < 0.65:
#         height = 0.9
#         ob = Entity(model='cube',
#                     texture=make_texture("crate.png", tile=False),
#                     color=color.rgb(100, 200, 100),
#                     scale=(1.0, height, 1.0),
#                     position=(lane, height / 2, z),
#                     collider='box')
#         Entity(parent=ob, model='cone', color=color.rgb(50, 200, 50),
#                scale=(0.35, 0.35, 0.35), position=(0, 0.9, 0),
#                rotation=(180, 0, 0))
#         obstacles.append({'entity': ob, 'jumpable': True, 'height': height})
#     else:
#         height = 2.2
#         ob = Entity(model='cube',
#                     texture=make_texture("crate.png", tile=False),
#                     color=color.rgb(200, 60, 60),
#                     scale=(1.0, height, 1.0),
#                     position=(lane, height / 2, z),
#                     collider='box')
#         obstacles.append({'entity': ob, 'jumpable': False, 'height': height})

# def spawn_coin_at(z):
#     lane = random.choice(lane_x)
#     c = Entity(model='sphere',
#                texture=make_texture("coin.png", tile=False),
#                color=color.white,
#                scale=0.6,
#                position=(lane, 1.4, z))
#     coins.append(c)

# def clear_entities():
#     for o in obstacles:
#         destroy(o['entity'])
#     for c in coins:
#         destroy(c)
#     obstacles.clear()
#     coins.clear()

# # ============================================================
# #  MAIN MENU
# # ============================================================

# menu_root = Entity(parent=camera.ui)

# Text(parent=menu_root, text="3D ENDLESS RUNNER",
#      origin=(0, 0), position=(0, 0.32), scale=3.5,
#      color=color.rgb(255, 220, 100))
# Text(parent=menu_root, text="Infinite World",
#      origin=(0, 0), position=(0, 0.22), scale=1.3, color=color.white)

# def make_button(label, y_pos, on_click):
#     b = Button(text=label, parent=menu_root,
#                scale=(0.35, 0.09), position=(0, y_pos),
#                color=color.rgb(50, 120, 200),
#                highlight_color=color.rgb(80, 160, 240),
#                pressed_color=color.rgb(30, 90, 160),
#                text_color=color.white)
#     b.on_click = on_click
#     return b

# def on_play():
#     if sfx_click: sfx_click.play()
#     start_game()

# def on_help():
#     if sfx_click: sfx_click.play()
#     show_help()

# def on_quit():
#     if sfx_click: sfx_click.play()
#     application.quit()

# make_button("▶  PLAY",         0.10, on_play)
# make_button("ℹ  HOW TO PLAY",  0.00, on_help)
# make_button("✕  QUIT",        -0.10, on_quit)

# menu_high = Text(parent=menu_root, text=f"High Score: {high_score}",
#                  origin=(0, 0), position=(0, -0.24),
#                  scale=1.2, color=color.yellow)

# help_panel = Entity(parent=menu_root, enabled=False)
# Entity(parent=help_panel, model='quad', color=color.rgba(0, 0, 0, 200),
#        scale=(1.2, 0.75))
# Text(parent=help_panel, text="HOW TO PLAY",
#      origin=(0, 0), position=(0, 0.30), scale=2, color=color.yellow)
# Text(parent=help_panel,
#      text="A / ←  : Move Left\nD / →  : Move Right\nSPACE  : Jump\nR      : Restart (after game over)\nESC    : Back to menu\n\n🟢 Green low box = JUMP over it\n🔴 Red tall wall = DODGE left/right",
#      origin=(0, 0), position=(0, 0.05), scale=1.1, color=color.white,
#      line_height=1.35)
# btn_back = Button(text="BACK", parent=help_panel,
#                   scale=(0.25, 0.07), position=(0, -0.32),
#                   color=color.rgb(50, 120, 200))
# def on_back():
#     if sfx_click: sfx_click.play()
#     help_panel.enabled = False
#     menu_root.enabled = True
# btn_back.on_click = on_back

# def show_help():
#     menu_root.enabled = False
#     help_panel.enabled = True

# # ============================================================
# #  HUD
# # ============================================================

# hud_root = Entity(parent=camera.ui, enabled=False)

# score_text = Text(parent=hud_root, text="Score: 0",
#                   position=(-0.85, 0.45), scale=1.6, color=color.white)
# high_text  = Text(parent=hud_root, text=f"High: {high_score}",
#                   position=(-0.85, 0.40), scale=1.2, color=color.yellow)
# speed_text = Text(parent=hud_root, text="Speed: 12",
#                   position=(-0.85, 0.35), scale=1.0, color=color.cyan)

# game_over_text = Text(parent=hud_root, text="", origin=(0, 0),
#                       position=(0, 0.15), scale=3, color=color.red)
# final_score_text = Text(parent=hud_root, text="", origin=(0, 0),
#                         position=(0, 0.05), scale=1.5, color=color.white)
# restart_text = Text(parent=hud_root, text="", origin=(0, 0),
#                     position=(0, -0.10), scale=1.3, color=color.white)
# menu_hint = Text(parent=hud_root, text="", origin=(0, 0),
#                  position=(0, -0.18), scale=1.1, color=color.light_gray)

# # ============================================================
# #  STATE TRANSITIONS
# # ============================================================

# def show_menu():
#     global state
#     state = "MENU"
#     menu_root.enabled = True
#     help_panel.enabled = False
#     hud_root.enabled = False
#     clear_entities()
#     reset_pose()
#     player.position = (0, 0, 0)
#     if bg_music and not bg_music.playing:
#         bg_music.play()
#     menu_high.text = f"High Score: {high_score}"

# def start_game():
#     global score, speed, player_lane, game_over, jump_velocity, is_grounded
#     global obstacle_spawn_timer, coin_spawn_timer, state, run_cycle, spawn_cursor_z

#     clear_entities()
#     score = 0
#     speed = 12
#     player_lane = 1
#     player.position = (0, 0, 0)
#     player.rotation = (0, 0, 0)
#     jump_velocity = 0
#     is_grounded = True
#     game_over = False
#     obstacle_spawn_timer = 0
#     coin_spawn_timer = 0
#     run_cycle = 0.0
#     spawn_cursor_z = 40
#     reset_pose()

#     camera.position = (0, 4.2, -7.5)
#     camera.rotation = (15, 0, 0)

#     state = "PLAYING"
#     menu_root.enabled = False
#     help_panel.enabled = False
#     hud_root.enabled = True
#     score_text.text = "Score: 0"
#     high_text.text = f"High: {high_score}"
#     speed_text.text = "Speed: 12"
#     game_over_text.text = ""
#     final_score_text.text = ""
#     restart_text.text = ""
#     menu_hint.text = ""

#     if bg_music and not bg_music.playing:
#         bg_music.play()

# def end_game():
#     global game_over, high_score, state
#     game_over = True
#     state = "GAME_OVER"
#     if sfx_hit: sfx_hit.play()

#     new_best = False
#     if score > high_score:
#         high_score = int(score)
#         save_high_score(high_score)
#         new_best = True

#     game_over_text.text = "GAME OVER"
#     final_score_text.text = f"Score: {int(score)}   |   High: {high_score}"
#     if new_best:
#         final_score_text.text += "   🏆 NEW RECORD!"
#     restart_text.text = "Press R to play again"
#     menu_hint.text = "Press ESC for main menu"

# # ============================================================
# #  INPUT
# # ============================================================

# def input(key):
#     global player_lane, jump_velocity, is_grounded

#     if key == 'escape':
#         if state in ("PLAYING", "GAME_OVER"):
#             if sfx_click: sfx_click.play()
#             show_menu()
#         elif help_panel.enabled:
#             on_back()
#         return

#     if state == "MENU":
#         if key == 'enter' and not help_panel.enabled:
#             start_game()
#         return

#     if state == "GAME_OVER":
#         if key == 'r':
#             start_game()
#         return

#     if state == "PLAYING":
#         if key in ('a', 'left arrow'):
#             if player_lane > 0: player_lane -= 1
#         if key in ('d', 'right arrow'):
#             if player_lane < 2: player_lane += 1
#         if key == 'space' and is_grounded:
#             jump_velocity = jump_strength
#             is_grounded = False
#             if sfx_jump: sfx_jump.play()

# # ============================================================
# #  UPDATE
# # ============================================================

# def update():
#     global score, speed, is_grounded, jump_velocity
#     global obstacle_spawn_timer, coin_spawn_timer, run_cycle, spawn_cursor_z

#     dt = time.dt

#     # --- world always updates around the player (even in menu) ---
#     update_world()

#     if state in ("PLAYING", "GAME_OVER"):
#         update_camera(dt)

#     if state == "MENU":
#         run_cycle += dt
#         player.torso.y = 1.35 + math.sin(run_cycle * 2) * 0.015
#         player.head.y  = 2.15 + math.sin(run_cycle * 2) * 0.015
#         return

#     if state == "GAME_OVER":
#         for c in coins:
#             c.rotation_y += 90 * dt
#         return

#     # ---- Player moves forward ----
#     player.z += speed * dt

#     # ---- Lane movement ----
#     target_x = lane_x[player_lane]
#     player.x = lerp(player.x, target_x, min(1, dt * lane_switch_speed * 2))

#     # ---- Jump physics ----
#     if not is_grounded:
#         player.y += jump_velocity * dt
#         jump_velocity -= gravity * dt
#         if player.y <= 0:
#             player.y = 0
#             is_grounded = True
#             jump_velocity = 0

#     # ---- Run animation ----
#     if is_grounded:
#         run_cycle += dt * (speed / 12.0)
#         intensity = 0.75 + (speed - 12) / 40
#         animate_run(run_cycle, intensity=intensity)
#     else:
#         animate_jump()

#     # ---- Lane tilt ----
#     if abs(player.x - target_x) > 0.05:
#         player.rotation_z = (target_x - player.x) * 15
#     else:
#         player.rotation_z = lerp(player.rotation_z, 0, dt * 8)

#     # ---- Obstacles ----
#     for ob in obstacles[:]:
#         e = ob['entity']

#         if (abs(e.x - player.x) < 0.7 and
#             abs(e.z - player.z) < 0.7):
#             if ob['jumpable']:
#                 if player.y < ob['height']:
#                     end_game()
#                     return
#             else:
#                 end_game()
#                 return

#         if e.z < player.z - 20:
#             obstacles.remove(ob)
#             destroy(e)

#     # ---- Coins ----
#     for c in coins[:]:
#         c.rotation_y += 200 * dt
#         if (abs(c.x - player.x) < 1.0 and
#             abs(c.z - player.z) < 1.0 and
#             abs(c.y - (player.y + 1.3)) < 1.6):
#             score += 10
#             if sfx_coin: sfx_coin.play()
#             coins.remove(c)
#             destroy(c)
#             continue
#         if c.z < player.z - 20:
#             coins.remove(c)
#             destroy(c)

#     # ---- Spawn obstacles/coins ahead ----
#     while spawn_cursor_z < player.z + 80:
#         obstacle_spawn_timer += 1
#         if obstacle_spawn_timer >= 3:
#             spawn_obstacle_at(spawn_cursor_z)
#             obstacle_spawn_timer = 0
#         coin_spawn_timer += 1
#         if coin_spawn_timer >= 2:
#             spawn_coin_at(spawn_cursor_z)
#             coin_spawn_timer = 0
#         spawn_cursor_z += 8

#     speed = min(12 + score / 50, 40)
#     score += dt * 2
#     score_text.text = f"Score: {int(score)}"
#     speed_text.text = f"Speed: {int(speed)}"

# # ============================================================
# #  START
# # ============================================================

# show_menu()
# app.run()


# ============================================================
#  3D ENDLESS RUNNER — FULL FIXED VERSION (MENU BUTTONS VISIBLE)
#  File: C:\Users\dell\Desktop\PythonProjects\EndlessRunnerGame\runner.py
#  Run:  python runner.py
# ============================================================

from ursina import *
import random, os, math

# ---------------- APP ----------------
app = Ursina(title="3D Endless Runner — Infinite")
window.color = color.rgb(135, 206, 250)
window.fps_counter.enabled = False

scene.fog_color = color.rgb(180, 210, 240)
scene.fog_density = 0.008

# ---------------- PATHS ----------------
TEX_DIR   = os.path.join("assets", "textures")
SOUND_DIR = os.path.join("assets", "sounds")

def tex(name):
    p = os.path.join(TEX_DIR, name)
    return p if os.path.exists(p) else None

def load_sound(name, loop=False, volume=0.5):
    p = os.path.join(SOUND_DIR, name)
    if os.path.exists(p):
        return Audio(p, loop=loop, volume=volume, autoplay=False)
    return None

sfx_jump  = load_sound("jump.wav",  volume=0.6)
sfx_coin  = load_sound("coin.wav",  volume=0.6)
sfx_hit   = load_sound("hit.wav",   volume=0.8)
sfx_click = load_sound("click.wav", volume=0.7)
bg_music  = load_sound("music.wav", loop=True, volume=0.25)

# ---------------- HIGH SCORE ----------------
HIGHSCORE_FILE = "highscore.txt"

def load_high_score():
    try:
        with open(HIGHSCORE_FILE) as f:
            return int(f.read().strip() or 0)
    except (FileNotFoundError, ValueError):
        return 0

def save_high_score(s):
    try:
        with open(HIGHSCORE_FILE, "w") as f:
            f.write(str(int(s)))
    except OSError:
        pass

high_score = load_high_score()

# ---------------- STATE ----------------
speed = 12
lane_x = [-3, 0, 3]
player_lane = 1
lane_switch_speed = 10

is_grounded = True
jump_velocity = 0
gravity = 25
jump_strength = 9

score = 0
game_over = False
state = "MENU"

obstacles = []
coins = []
obstacle_spawn_timer = 0
coin_spawn_timer = 0
run_cycle = 0.0
spawn_cursor_z = 40

# ============================================================
#  TEXTURE HELPER
# ============================================================

def make_texture(name, tile=True):
    path = tex(name)
    if not path:
        return None
    t = load_texture(path)
    t.filtering = 'bilinear'
    if tile:
        try:
            t.repeat = True
        except Exception:
            pass
    return t

# ============================================================
#  HUMAN
# ============================================================

def build_human():
    human = Entity(position=(0, 0, 0))

    shirt_t = make_texture("shirt.png", tile=False)
    skin_t  = make_texture("skin.png",  tile=False)
    jeans_t = make_texture("jeans.png", tile=False)

    human.torso = Entity(parent=human, model='cube',
                         texture=shirt_t, color=color.white,
                         scale=(0.9, 1.1, 0.5), position=(0, 1.35, 0))
    Entity(parent=human, model='cube', color=color.rgb(40, 60, 110),
           scale=(0.85, 0.25, 0.45), position=(0, 0.75, 0))
    human.head = Entity(parent=human, model='sphere',
                        texture=skin_t, color=color.white,
                        scale=(0.55, 0.6, 0.55), position=(0, 2.15, 0))
    Entity(parent=human, model='cube', color=color.rgb(240, 190, 150),
           scale=(0.25, 0.2, 0.25), position=(0, 1.88, 0))
    Entity(parent=human.head, model='sphere', color=color.white,
           scale=(0.12, 0.12, 0.06), position=(-0.15, 0.05, 0.25))
    Entity(parent=human.head, model='sphere', color=color.white,
           scale=(0.12, 0.12, 0.06), position=( 0.15, 0.05, 0.25))
    Entity(parent=human.head, model='sphere', color=color.black,
           scale=(0.06, 0.06, 0.04), position=(-0.15, 0.05, 0.27))
    Entity(parent=human.head, model='sphere', color=color.black,
           scale=(0.06, 0.06, 0.04), position=( 0.15, 0.05, 0.27))
    Entity(parent=human.head, model='sphere', color=color.rgb(60, 40, 20),
           scale=(0.58, 0.35, 0.58), position=(0, 0.18, -0.05))

    def make_arm(side):
        sh = Entity(parent=human, position=(side * 0.62, 1.75, 0))
        Entity(parent=sh, model='cube', texture=shirt_t, color=color.white,
               scale=(0.25, 0.5, 0.25), position=(0, -0.25, 0))
        el = Entity(parent=sh, position=(0, -0.5, 0))
        Entity(parent=el, model='cube', texture=skin_t, color=color.white,
               scale=(0.22, 0.5, 0.22), position=(0, -0.25, 0))
        Entity(parent=el, model='sphere', texture=skin_t, color=color.white,
               scale=(0.25, 0.25, 0.25), position=(0, -0.55, 0))
        return sh, el

    human.arm_l_shoulder, human.arm_l_elbow = make_arm(-1)
    human.arm_r_shoulder, human.arm_r_elbow = make_arm(+1)

    def make_leg(side):
        hip = Entity(parent=human, position=(side * 0.25, 0.75, 0))
        Entity(parent=hip, model='cube', texture=jeans_t, color=color.white,
               scale=(0.32, 0.55, 0.32), position=(0, -0.28, 0))
        knee = Entity(parent=hip, position=(0, -0.55, 0))
        Entity(parent=knee, model='cube', texture=jeans_t, color=color.white,
               scale=(0.28, 0.5, 0.28), position=(0, -0.25, 0))
        Entity(parent=knee, model='cube', color=color.rgb(30, 30, 30),
               scale=(0.32, 0.18, 0.55), position=(0, -0.55, 0.08))
        return hip, knee

    human.leg_l_hip, human.leg_l_knee = make_leg(-1)
    human.leg_r_hip, human.leg_r_knee = make_leg(+1)

    return human

player = build_human()

# ============================================================
#  RUN ANIMATION
# ============================================================

def animate_run(t, intensity=1.0):
    phase = t * 11.0
    leg_amp = 55 * intensity
    arm_amp = 45 * intensity

    l_hip = math.sin(phase) * leg_amp
    l_knee = -max(0, math.sin(phase + math.pi/2)) * 75 * intensity
    player.leg_l_hip.rotation_x = l_hip
    player.leg_l_knee.rotation_x = l_knee

    r_hip = math.sin(phase + math.pi) * leg_amp
    r_knee = -max(0, math.sin(phase + math.pi + math.pi/2)) * 75 * intensity
    player.leg_r_hip.rotation_x = r_hip
    player.leg_r_knee.rotation_x = r_knee

    player.arm_l_shoulder.rotation_x = -math.sin(phase) * arm_amp
    player.arm_l_elbow.rotation_x = 70 * intensity
    player.arm_r_shoulder.rotation_x = -math.sin(phase + math.pi) * arm_amp
    player.arm_r_elbow.rotation_x = 70 * intensity

    bob = abs(math.sin(phase)) * 0.09 * intensity
    player.torso.y = 1.35 + bob
    player.head.y  = 2.15 + bob

    player.torso.rotation_x = 12 * intensity
    player.head.rotation_x  = 6  * intensity

def animate_jump():
    player.leg_l_hip.rotation_x = -50
    player.leg_r_hip.rotation_x = -50
    player.leg_l_knee.rotation_x = -100
    player.leg_r_knee.rotation_x = -100
    player.arm_l_shoulder.rotation_x = -130
    player.arm_r_shoulder.rotation_x = -130
    player.arm_l_elbow.rotation_x = 60
    player.arm_r_elbow.rotation_x = 60
    player.torso.rotation_x = -5

def reset_pose():
    for p in (player.arm_l_shoulder, player.arm_r_shoulder,
              player.arm_l_elbow, player.arm_r_elbow,
              player.leg_l_hip, player.leg_r_hip,
              player.leg_l_knee, player.leg_r_knee):
        p.rotation_x = 0
    player.torso.rotation_x = 0
    player.head.rotation_x = 0
    player.torso.y = 1.35
    player.head.y = 2.15

# ============================================================
#  CAMERA
# ============================================================

MENU_CAM_POS = Vec3(0, 6, -10)
MENU_CAM_ROT = Vec3(20, 0, 0)

camera.position = MENU_CAM_POS
camera.rotation = MENU_CAM_ROT
camera.fov = 75

def update_camera(dt):
    target_pos = Vec3(player.x * 0.4, 4.2, player.z - 7.5)
    camera.position = lerp(camera.position, target_pos, min(1, dt * 6))
    look_target = Vec3(player.x * 0.5, 1.6, player.z + 15)
    camera.look_at(look_target)

def reset_camera_to_menu():
    camera.position = MENU_CAM_POS
    camera.rotation = MENU_CAM_ROT

# ============================================================
#  INFINITE WORLD
# ============================================================

TILE_LEN = 20
TILE_AHEAD = 10
TILE_BEHIND = 2

world_tiles = []
next_tile_z = 0

def spawn_tile(z_center):
    pieces = []
    half = TILE_LEN / 2

    pieces.append(Entity(
        model='plane',
        texture=make_texture("grass.png"),
        texture_scale=(6, 4),
        color=color.rgb(120, 160, 100),
        scale=(30, 1, TILE_LEN + 1),
        position=(0, 0, z_center),
    ))
    pieces.append(Entity(
        model='cube',
        texture=make_texture("road.png"),
        texture_scale=(3, 4),
        color=color.white,
        scale=(10, 0.1, TILE_LEN + 1),
        position=(0, 0.05, z_center),
    ))

    z_start = z_center - half
    z_end = z_center + half
    z = z_start
    while z < z_end:
        pieces.append(Entity(model='cube', color=color.rgb(240, 240, 200),
                             scale=(0.15, 0.06, 3),
                             position=(-1.5, 0.12, z)))
        pieces.append(Entity(model='cube', color=color.rgb(240, 240, 200),
                             scale=(0.15, 0.06, 3),
                             position=( 1.5, 0.12, z)))
        z += 8

    for i in range(4):
        z = random.uniform(z_start, z_end)
        side = random.choice([-1, 1])
        x = side * random.uniform(6.5, 12)
        if random.random() < 0.75:
            pieces.append(Entity(model='cube',
                                 texture=make_texture("bark.png"),
                                 texture_scale=(1, 3), color=color.white,
                                 scale=(0.5, 2.5, 0.5),
                                 position=(x, 1.25, z)))
            pieces.append(Entity(model='sphere',
                                 texture=make_texture("leaves.png"),
                                 texture_scale=(2, 2), color=color.white,
                                 scale=(2.5, 3.0, 2.5),
                                 position=(x, 3.8, z)))
            pieces.append(Entity(model='sphere',
                                 texture=make_texture("leaves.png"),
                                 texture_scale=(2, 2), color=color.white,
                                 scale=(1.8, 2.0, 1.8),
                                 position=(x, 5.0, z)))
        else:
            pieces.append(Entity(model='sphere',
                                 texture=make_texture("rock.png", tile=False),
                                 color=color.white,
                                 scale=(random.uniform(0.8, 1.5),
                                        random.uniform(0.5, 1.0),
                                        random.uniform(0.8, 1.5)),
                                 position=(x, 0.4, z)))

    if random.random() < 0.6:
        cx = random.uniform(-30, 30)
        cy = random.uniform(12, 22)
        for _ in range(3):
            pieces.append(Entity(model='sphere', color=color.white,
                                 scale=(random.uniform(3, 5),
                                        random.uniform(1.5, 2.5),
                                        random.uniform(2, 4)),
                                 position=(cx + random.uniform(-2, 2), cy,
                                           z_center + random.uniform(-2, 2))))

    world_tiles.append({'z_center': z_center, 'pieces': pieces})

def destroy_tile(tile):
    for p in tile['pieces']:
        destroy(p)

def update_world():
    global next_tile_z
    while next_tile_z < player.z + TILE_AHEAD * TILE_LEN:
        spawn_tile(next_tile_z)
        next_tile_z += TILE_LEN
    for tile in world_tiles[:]:
        if tile['z_center'] < player.z - TILE_BEHIND * TILE_LEN:
            destroy_tile(tile)
            world_tiles.remove(tile)

sun = DirectionalLight(shadows=True)
sun.rotation = (50, -30, 0)
sun.color = color.rgb(255, 240, 200)
AmbientLight(color=color.rgba(120, 120, 140, 255))
Sky()

# ============================================================
#  OBSTACLES + COINS
# ============================================================

def spawn_obstacle_at(z):
    lane = random.choice(lane_x)
    if random.random() < 0.65:
        height = 0.9
        ob = Entity(model='cube',
                    texture=make_texture("crate.png", tile=False),
                    color=color.rgb(100, 200, 100),
                    scale=(1.0, height, 1.0),
                    position=(lane, height / 2, z),
                    collider='box')
        Entity(parent=ob, model='cone', color=color.rgb(50, 200, 50),
               scale=(0.35, 0.35, 0.35), position=(0, 0.9, 0),
               rotation=(180, 0, 0))
        obstacles.append({'entity': ob, 'jumpable': True, 'height': height})
    else:
        height = 2.2
        ob = Entity(model='cube',
                    texture=make_texture("crate.png", tile=False),
                    color=color.rgb(200, 60, 60),
                    scale=(1.0, height, 1.0),
                    position=(lane, height / 2, z),
                    collider='box')
        obstacles.append({'entity': ob, 'jumpable': False, 'height': height})

def spawn_coin_at(z):
    lane = random.choice(lane_x)
    c = Entity(model='sphere',
               texture=make_texture("coin.png", tile=False),
               color=color.white,
               scale=0.6,
               position=(lane, 1.4, z))
    coins.append(c)

def clear_entities():
    for o in obstacles:
        destroy(o['entity'])
    for c in coins:
        destroy(c)
    obstacles.clear()
    coins.clear()

# ============================================================
#  MAIN MENU — buttons built from Text (ALWAYS VISIBLE)
# ============================================================

menu_root = Entity(parent=camera.ui, enabled=True)

menu_title = Text(
    parent=menu_root,
    text="3D ENDLESS RUNNER",
    origin=(0, 0),
    position=(0, 0.35),
    scale=3.5,
    color=color.rgb(255, 230, 100)
)

menu_sub = Text(
    parent=menu_root,
    text="Infinite World Edition",
    origin=(0, 0),
    position=(0, 0.22),
    scale=1.3,
    color=color.white
)

# --- Text-based buttons ---
# Each "button" is a Text entity + an invisible clickable Entity.
# This is more reliable than Ursina's Button class on some versions.

def make_text_button(label, y_pos, on_click, text_color=color.white):
    """Create a clickable text button — guaranteed visible."""
    t = Text(
        parent=menu_root,
        text=label,
        origin=(0, 0),
        position=(0, y_pos),
        scale=1.8,
        color=text_color
    )

    # Invisible hit-box slightly larger than the text
    hit = Entity(
        parent=menu_root,
        model='quad',
        color=color.rgba32(50, 120, 200, 180),   # visible blue plate
        scale=(0.40, 0.09),
        position=(0, y_pos, 0.01),               # behind the text (positive z)
        collider='box'
    )

    # Attach click handler
    def click():
        if sfx_click:
            sfx_click.play()
        on_click()
    hit.on_click = click

    # Hover highlight
    def on_mouse_enter():
        hit.color = color.rgba32(80, 160, 240, 220)
    def on_mouse_exit():
        hit.color = color.rgba32(50, 120, 200, 180)

    hit.on_mouse_enter = on_mouse_enter
    hit.on_mouse_exit  = on_mouse_exit

    return t, hit

# --- Menu callbacks ---
def on_play():
    start_game()

def on_help():
    show_help()

def on_quit():
    application.quit()

# --- Build the 3 buttons ---
btn_play_text, btn_play_hit = make_text_button(
    "▶  PLAY", 0.10, on_play, text_color=color.white)

btn_help_text, btn_help_hit = make_text_button(
    "ℹ  HOW TO PLAY", 0.00, on_help, text_color=color.white)

btn_quit_text, btn_quit_hit = make_text_button(
    "✕  QUIT", -0.10, on_quit, text_color=color.white)

menu_high = Text(
    parent=menu_root,
    text=f"High Score: {high_score}",
    origin=(0, 0),
    position=(0, -0.24),
    scale=1.2,
    color=color.rgb(255, 220, 0)
)

# --- Help panel ---
help_panel = Entity(parent=menu_root, enabled=False)
Text(parent=help_panel, text="HOW TO PLAY",
     origin=(0, 0), position=(0, 0.30), scale=2,
     color=color.yellow)
Text(parent=help_panel,
     text="A / ←  : Move Left\nD / →  : Move Right\nSPACE  : Jump\nR      : Restart (after game over)\nESC    : Back to menu\n\n🟢 Green low box = JUMP over it\n🔴 Red tall wall = DODGE left/right",
     origin=(0, 0), position=(0, 0.05), scale=1.1,
     color=color.white, line_height=1.35)

btn_back_text, btn_back_hit = None, None
def build_back_button():
    global btn_back_text, btn_back_hit
    btn_back_text = Text(parent=help_panel, text="BACK",
                        origin=(0, 0), position=(0, -0.32),
                        scale=1.8, color=color.white)
    btn_back_hit = Entity(parent=help_panel, model='quad',
                         color=color.rgba32(50, 120, 200, 180),
                         scale=(0.25, 0.08),
                         position=(0, -0.32, 0.01),
                         collider='box')
    def click():
        if sfx_click: sfx_click.play()
        help_panel.enabled = False
        menu_root.enabled = True
    btn_back_hit.on_click = click

build_back_button()

def show_help():
    menu_root.enabled = False
    help_panel.enabled = True

# ============================================================
#  HUD
# ============================================================

hud_root = Entity(parent=camera.ui, enabled=False)

score_text = Text(parent=hud_root, text="Score: 0",
                  position=(-0.85, 0.45), scale=1.6, color=color.white)
high_text  = Text(parent=hud_root, text=f"High: {high_score}",
                  position=(-0.85, 0.40), scale=1.2, color=color.yellow)
speed_text = Text(parent=hud_root, text="Speed: 12",
                  position=(-0.85, 0.35), scale=1.0, color=color.cyan)

game_over_text = Text(parent=hud_root, text="", origin=(0, 0),
                      position=(0, 0.15), scale=3, color=color.red)
final_score_text = Text(parent=hud_root, text="", origin=(0, 0),
                        position=(0, 0.05), scale=1.5, color=color.white)
restart_text = Text(parent=hud_root, text="", origin=(0, 0),
                    position=(0, -0.10), scale=1.3, color=color.white)
menu_hint = Text(parent=hud_root, text="", origin=(0, 0),
                 position=(0, -0.18), scale=1.1, color=color.light_gray)

# ============================================================
#  STATE TRANSITIONS
# ============================================================

def show_menu():
    global state
    state = "MENU"
    menu_root.enabled = True
    help_panel.enabled = False
    hud_root.enabled = False
    clear_entities()
    reset_pose()
    player.position = (0, 0, 0)
    reset_camera_to_menu()
    if bg_music and not bg_music.playing:
        bg_music.play()
    menu_high.text = f"High Score: {high_score}"

def start_game():
    global score, speed, player_lane, game_over, jump_velocity, is_grounded
    global obstacle_spawn_timer, coin_spawn_timer, state, run_cycle, spawn_cursor_z

    clear_entities()
    score = 0
    speed = 12
    player_lane = 1
    player.position = (0, 0, 0)
    player.rotation = (0, 0, 0)
    jump_velocity = 0
    is_grounded = True
    game_over = False
    obstacle_spawn_timer = 0
    coin_spawn_timer = 0
    run_cycle = 0.0
    spawn_cursor_z = 40
    reset_pose()

    camera.position = (0, 4.2, -7.5)
    camera.rotation = (15, 0, 0)

    state = "PLAYING"
    menu_root.enabled = False
    help_panel.enabled = False
    hud_root.enabled = True
    score_text.text = "Score: 0"
    high_text.text = f"High: {high_score}"
    speed_text.text = "Speed: 12"
    game_over_text.text = ""
    final_score_text.text = ""
    restart_text.text = ""
    menu_hint.text = ""

    if bg_music and not bg_music.playing:
        bg_music.play()

def end_game():
    global game_over, high_score, state
    game_over = True
    state = "GAME_OVER"
    if sfx_hit: sfx_hit.play()

    new_best = False
    if score > high_score:
        high_score = int(score)
        save_high_score(high_score)
        new_best = True

    game_over_text.text = "GAME OVER"
    final_score_text.text = f"Score: {int(score)}   |   High: {high_score}"
    if new_best:
        final_score_text.text += "   🏆 NEW RECORD!"
    restart_text.text = "Press R to play again"
    menu_hint.text = "Press ESC for main menu"

# ============================================================
#  INPUT
# ============================================================

def input(key):
    global player_lane, jump_velocity, is_grounded

    if key == 'escape':
        if state in ("PLAYING", "GAME_OVER"):
            if sfx_click: sfx_click.play()
            show_menu()
        elif help_panel.enabled:
            if sfx_click: sfx_click.play()
            help_panel.enabled = False
            menu_root.enabled = True
        return

    if state == "MENU":
        if key == 'enter' and not help_panel.enabled:
            start_game()
        return

    if state == "GAME_OVER":
        if key == 'r':
            start_game()
        return

    if state == "PLAYING":
        if key in ('a', 'left arrow'):
            if player_lane > 0: player_lane -= 1
        if key in ('d', 'right arrow'):
            if player_lane < 2: player_lane += 1
        if key == 'space' and is_grounded:
            jump_velocity = jump_strength
            is_grounded = False
            if sfx_jump: sfx_jump.play()

# ============================================================
#  UPDATE
# ============================================================

def update():
    global score, speed, is_grounded, jump_velocity
    global obstacle_spawn_timer, coin_spawn_timer, run_cycle, spawn_cursor_z

    dt = time.dt

    update_world()

    if state in ("PLAYING", "GAME_OVER"):
        update_camera(dt)

    if state == "MENU":
        run_cycle += dt
        player.torso.y = 1.35 + math.sin(run_cycle * 2) * 0.015
        player.head.y  = 2.15 + math.sin(run_cycle * 2) * 0.015
        return

    if state == "GAME_OVER":
        for c in coins:
            c.rotation_y += 90 * dt
        return

    player.z += speed * dt

    target_x = lane_x[player_lane]
    player.x = lerp(player.x, target_x, min(1, dt * lane_switch_speed * 2))

    if not is_grounded:
        player.y += jump_velocity * dt
        jump_velocity -= gravity * dt
        if player.y <= 0:
            player.y = 0
            is_grounded = True
            jump_velocity = 0

    if is_grounded:
        run_cycle += dt * (speed / 12.0)
        intensity = 0.75 + (speed - 12) / 40
        animate_run(run_cycle, intensity=intensity)
    else:
        animate_jump()

    if abs(player.x - target_x) > 0.05:
        player.rotation_z = (target_x - player.x) * 15
    else:
        player.rotation_z = lerp(player.rotation_z, 0, dt * 8)

    for ob in obstacles[:]:
        e = ob['entity']
        if (abs(e.x - player.x) < 0.7 and
            abs(e.z - player.z) < 0.7):
            if ob['jumpable']:
                if player.y < ob['height']:
                    end_game()
                    return
            else:
                end_game()
                return
        if e.z < player.z - 20:
            obstacles.remove(ob)
            destroy(e)

    for c in coins[:]:
        c.rotation_y += 200 * dt
        if (abs(c.x - player.x) < 1.0 and
            abs(c.z - player.z) < 1.0 and
            abs(c.y - (player.y + 1.3)) < 1.6):
            score += 10
            if sfx_coin: sfx_coin.play()
            coins.remove(c)
            destroy(c)
            continue
        if c.z < player.z - 20:
            coins.remove(c)
            destroy(c)

    while spawn_cursor_z < player.z + 80:
        obstacle_spawn_timer += 1
        if obstacle_spawn_timer >= 3:
            spawn_obstacle_at(spawn_cursor_z)
            obstacle_spawn_timer = 0
        coin_spawn_timer += 1
        if coin_spawn_timer >= 2:
            spawn_coin_at(spawn_cursor_z)
            coin_spawn_timer = 0
        spawn_cursor_z += 8

    speed = min(12 + score / 50, 40)
    score += dt * 2
    score_text.text = f"Score: {int(score)}"
    speed_text.text = f"Speed: {int(speed)}"

# ============================================================
#  START
# ============================================================

if bg_music and not bg_music.playing:
    bg_music.play()

app.run()