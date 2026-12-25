import os
import pygame
import sys
import numpy as np
import cv2 
import threading
import queue

from moviepy import VideoFileClip
from multiprocessing.util import info
from os import name

# INITIALIZATION
pygame.init()
WIDTH = 1280
HEIGHT = 720
DEBUG_SCENE = "MENU"
screen = pygame.display.set_mode((WIDTH, HEIGHT),pygame.NOFRAME)
pygame.display.set_caption("Fanganronpa: Tetro Red")
clock = pygame.time.Clock()

# COLORS
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
DARK_RED = (105, 17, 25)
BRIGHT_RED = (210, 45, 60)
BLUE = (80, 170, 255)
YELLOW = (255, 224, 102)

# SOUNDS
pygame.mixer.init()
pygame.mixer.set_num_channels(16)
hover_sound = pygame.mixer.Sound("assets/sounds/hover.mp3")
click_sound = pygame.mixer.Sound("assets/sounds/click.mp3")
hover_sound.set_volume(1.0)
click_sound.set_volume(1.0)
footsteps_sound = pygame.mixer.Sound("assets/sounds/effect/footsteps.mp3")
footsteps_sound.set_volume(1.0)
fire_alarm = pygame.mixer.Sound("assets/sounds/effect/fire_alarm.mp3")
fire_alarm.set_volume(0.1)
fire_alarm_channel = pygame.mixer.Channel(2)
flash_sound = pygame.mixer.Sound("assets/sounds/Effect/realize.mp3")
flash_sound.set_volume(0.7)
pygame.mixer.music.load("assets/sounds/main_menu.mp3")
pygame.mixer.music.set_volume(0.5)

# DIALOGUE SOUNDS
monomoko_v1 = pygame.mixer.Sound("assets/sounds/monomoko/monomoko_d1.mp3")
monomoko_v2 = pygame.mixer.Sound("assets/sounds/monomoko/monomoko_d2.mp3")
monomoko_v3 = pygame.mixer.Sound("assets/sounds/monomoko/monomoko_d3.mp3")
monomoko_v4 = pygame.mixer.Sound("assets/sounds/monomoko/monomoko_d4.mp3")
monomoko_v5 = pygame.mixer.Sound("assets/sounds/monomoko/monomoko_d5.mp3")
monomoko_v6 = pygame.mixer.Sound("assets/sounds/monomoko/monomoko_d6.mp3")
monomoko_v1.set_volume(1.0)
monomoko_v2.set_volume(1.0)
monomoko_v3.set_volume(1.0)
monomoko_v4.set_volume(1.0)
monomoko_v5.set_volume(1.0)
monomoko_v6.set_volume(1.0)
monomoko_a1 = pygame.mixer.Sound("assets/sounds/monomoko/monomoko_a1.mp3")
monomoko_a2 = pygame.mixer.Sound("assets/sounds/monomoko/monomoko_a2.mp3")
monomoko_a3 = pygame.mixer.Sound("assets/sounds/monomoko/monomoko_a3.mp3")
monomoko_a1.set_volume(1.0)
monomoko_a2.set_volume(1.0)
monomoko_a3.set_volume(1.0)
tei_p1 = None
tei_p2 = None
tei_p3 = None
tei_p4 = None
tei_p5 = None
tei_p6 = None
tei_p7 = None
tei_p8 = None
tei_p9 = None
yokoi_p1 = None
yokoi_p2 = None
yokoi_p3 = None
yokoi_p4 = None
yokoi_p5 = None
yokoi_p6 = None
yokoi_p7 = None
yokoi_p8 = None
yokoi_p9 = None
yokoi_d1 = None
yokoi_d2 = None

# FONTS
button_font = pygame.font.SysFont("consolas", 30)
small_font = pygame.font.SysFont("impact", 22)

# BACKGROUND
background = pygame.image.load("assets/backgrounds/main_menu.png").convert()
background = pygame.transform.smoothscale(background, (WIDTH, HEIGHT))
trial_menu_background = pygame.image.load("assets/backgrounds/trial_menu.png").convert()
trial_menu_background = pygame.transform.smoothscale(trial_menu_background, (WIDTH, HEIGHT))

# ADDITIONAL EMBLEM UI
spinning_image = pygame.image.load("assets/images/spinning_emblem.png").convert_alpha()
spinning_image = pygame.transform.smoothscale(spinning_image,(1280, 720))
spinning_angle = 0
spinning_speed = 45  
spinning_center = (1280, 0)

# ALL ASSETS
rabbit_image = pygame.image.load("assets/characters/monomoko_mascot.webp").convert_alpha()
tei_sprite = pygame.image.load("assets/characters/tei/sprite_01.png").convert_alpha()
tei_distressed_sprite = pygame.image.load("assets/characters/tei/sprite_02.png").convert_alpha()
tei_stressed_sprite = pygame.image.load("assets/characters/tei/sprite_03.png").convert_alpha()
yokoi_sprite = pygame.image.load("assets/characters/yokoi/sprite_01.png").convert_alpha()
yokoi_explain_sprite = pygame.image.load("assets/characters/yokoi/sprite_02.png").convert_alpha()
yokoi_agree_sprite = pygame.image.load("assets/characters/yokoi/sprite_03.png").convert_alpha()

bedroom_background = pygame.image.load("assets/backgrounds/main_character_room.png").convert()
bedroom_background = pygame.transform.smoothscale(bedroom_background, (WIDTH, HEIGHT))
hallway_background = pygame.image.load("assets/backgrounds/hallway.png").convert()
hallway_background = pygame.transform.smoothscale(hallway_background, (WIDTH, HEIGHT))
elevator_background = pygame.image.load("assets/backgrounds/elevator.png").convert()
elevator_background = pygame.transform.smoothscale(elevator_background, (WIDTH, HEIGHT))
location_map_image = pygame.image.load("assets/images/location_map.png").convert()
location_map_image = pygame.transform.smoothscale(location_map_image, (WIDTH, HEIGHT))
death_image = pygame.image.load("assets/images/death_image.png").convert()
death_image = pygame.transform.smoothscale(death_image, (WIDTH, HEIGHT))

dialogue_background = pygame.image.load("assets/ui/dialogue_background.png").convert_alpha()
dialogue_background = pygame.transform.smoothscale(dialogue_background, (WIDTH, HEIGHT))
name_panel = pygame.image.load("assets/ui/name_panel.png").convert_alpha()
name_panel = pygame.transform.smoothscale(name_panel, (WIDTH, HEIGHT))
yokoi_name_image = pygame.image.load("assets/images/yokoi_name.png").convert_alpha()
yokoi_name_image = pygame.transform.smoothscale(yokoi_name_image, (WIDTH, HEIGHT))
monomoko_name_image = pygame.image.load("assets/images/monomoko_name.png").convert_alpha()
monomoko_name_image = pygame.transform.smoothscale(monomoko_name_image, (WIDTH, HEIGHT))
tei_name_image = pygame.image.load("assets/images/tei_name.png").convert_alpha()
tei_name_image = pygame.transform.smoothscale(tei_name_image, (WIDTH, HEIGHT))
dialogue_panel = pygame.image.load("assets/ui/dialogue_panel.png").convert_alpha()
dialogue_panel = pygame.transform.smoothscale(dialogue_panel, (WIDTH, HEIGHT))
nonstop_debate_1_shoot_evidence = pygame.image.load("assets/images/evidence.png").convert_alpha()
nonstop_debate_1_shoot_evidence = pygame.transform.smoothscale(nonstop_debate_1_shoot_evidence,(WIDTH, HEIGHT))

bda_video_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "video", "BDA.mp4")
bda_clip = VideoFileClip(bda_video_path, target_resolution=(720, 1280))
bda_video_timer = 0
bda_audio = None
bda_audio_channel = pygame.mixer.Channel(3)
bda_clip = VideoFileClip(bda_video_path)
if bda_clip.audio is not None:
    audio_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "video", "BDA_audio.wav")
    bda_clip.audio.write_audiofile(audio_path, fps=44100, codec="pcm_s16le", logger=None)
    bda_audio = pygame.mixer.Sound(audio_path)
    bda_audio.set_volume(1.0)
# OPENING TRIAL VIDEOS
opening_trial_paths = [os.path.join("assets", "video", "opening_trial_1.mp4"), os.path.join("assets", "video", "opening_trial_2.mp4"), os.path.join("assets", "video", "opening_trial_3.mp4")]
opening_trial_clips = []
opening_trial_audios = []
for path in opening_trial_paths:
    clip = VideoFileClip(path)
    opening_trial_clips.append(clip)
    if clip.audio is not None:
        audio_path = os.path.splitext(path)[0] + "_audio.wav"
        clip.audio.write_audiofile(audio_path, fps=44100, codec="pcm_s16le", logger=None)
        video_audio = pygame.mixer.Sound(audio_path)
        video_audio.set_volume(1.0)
        opening_trial_audios.append(video_audio)
    else:
        opening_trial_audios.append(None)
opening_trial_audio_channel = pygame.mixer.Channel(5)
# CLASS TRIAL OPEN VIDEO
class_trial_open_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "video", "class_trial_open.mp4")
class_trial_open_clip = VideoFileClip(class_trial_open_path, target_resolution=None)
class_trial_open_timer = 0
# CLASS TRIAL OPEN AUDIO
class_trial_open_audio = None
class_trial_open_audio_channel = pygame.mixer.Channel(6)
if class_trial_open_clip.audio is not None:
    class_trial_open_audio_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "sounds", "class_trial_open_audio.wav")
    class_trial_open_clip.audio.write_audiofile(class_trial_open_audio_path, fps=44100, codec="pcm_s16le", logger=None)
    class_trial_open_audio = pygame.mixer.Sound(class_trial_open_audio_path)
    class_trial_open_audio.set_volume(1.0)
    print("CLASS TRIAL AUDIO EXTRACTED!")
else:
    print("ERROR: CLASS TRIAL VIDEO HAS NO AUDIO!")

class NonstopVideoReader:
    def __init__(self, video_path):
        self.video_path = video_path
        self.frame_queue = queue.Queue(maxsize=4)
        self.stop_event = threading.Event()
        self.thread = None

    def start(self, start_seconds=0):
        # STOP PREVIOUS THREAD IF STILL RUNNING
        if self.thread is not None and self.thread.is_alive():
            self.stop()
        # CLEAR OLD FRAMES
        while not self.frame_queue.empty():
            try:
                self.frame_queue.get_nowait()
            except queue.Empty:
                break
        self.stop_event.clear()
        self.thread = threading.Thread(target=self._read_video,args=(start_seconds,), daemon=True)
        self.thread.start()

    def _read_video(self, start_seconds=0):
        capture = cv2.VideoCapture(self.video_path)
        if not capture.isOpened():
            print("ERROR: Cannot open Nonstop Debate video!")
            return
        # SKIP TO REQUESTED TIMESTAMP
        if start_seconds > 0:
            capture.set(cv2.CAP_PROP_POS_MSEC, start_seconds * 1000)
        while not self.stop_event.is_set():
            success, frame = capture.read()
            if not success:
                break
            frame = cv2.resize(
                frame,
                (WIDTH, HEIGHT),
                interpolation=cv2.INTER_LINEAR)
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            while not self.stop_event.is_set():
                try:
                    self.frame_queue.put(frame, timeout=0.1)
                    break
                except queue.Full:
                    continue
        capture.release()

    def get_frame(self):
        try:
            return self.frame_queue.get_nowait()
        except queue.Empty:
            return None
    def stop(self):
        self.stop_event.set()
        if self.thread is not None:
            self.thread.join(timeout=0.5)
            self.thread = None

# NONSTOP DEBATE 1 OPENING VIDEO
nonstop_debate_opening_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),"assets", "video", "nonstop_debate_opening.mp4")
# MOVIEPY TETAP DIGUNAKAN UNTUK DURASI DAN AUDIO
nonstop_debate_1_opening_clip = VideoFileClip(nonstop_debate_opening_path)
nonstop_debate_1_opening_timer = 0
nonstop_debate_1_opening_last_frame = None
# BACKGROUND VIDEO READER
nonstop_debate_1_video_reader = NonstopVideoReader(nonstop_debate_opening_path)
# VIDEO FPS
nonstop_debate_1_fps = 30.0
nonstop_debate_1_frame_interval = 1 / nonstop_debate_1_fps
nonstop_debate_1_frame_accumulator = 0
nonstop_debate_1_audio_started = False
nonstop_debate_1_replay_mode = False
# NONSTOP DEBATE 1 OPENING AUDIO
nonstop_debate_1_opening_audio = None
nonstop_debate_1_opening_audio_channel = pygame.mixer.Channel(7)
if nonstop_debate_1_opening_clip.audio is not None:
    nonstop_debate_1_opening_audio_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),"assets", "sounds", "nonstop_debate_1_opening_audio.wav")
    nonstop_debate_1_opening_clip.audio.write_audiofile(nonstop_debate_1_opening_audio_path, fps=44100, codec="pcm_s16le", logger=None)
    nonstop_debate_1_opening_audio = pygame.mixer.Sound(nonstop_debate_1_opening_audio_path)
    nonstop_debate_1_opening_audio.set_volume(1.0)
    # NONSTOP DEBATE AUDIO - START FROM SECOND 6
    nonstop_debate_1_replay_audio = None
    if nonstop_debate_1_opening_clip.audio is not None:
        nonstop_debate_1_replay_audio_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "sounds", "nonstop_debate_1_replay_audio.wav")
        replay_audio_clip = nonstop_debate_1_opening_clip.audio.subclipped(6, nonstop_debate_1_opening_clip.duration)
        replay_audio_clip.write_audiofile(nonstop_debate_1_replay_audio_path, fps=44100, codec="pcm_s16le", logger=None)
        nonstop_debate_1_replay_audio = pygame.mixer.Sound(nonstop_debate_1_replay_audio_path)
        nonstop_debate_1_replay_audio.set_volume(1.0)

# ==================================
# NONSTOP DEBATE 2 VIDEO
# ==================================
nonstop_debate_2_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),"assets", "video", "nonstop_debate_2.mp4")
nonstop_debate_2_clip = VideoFileClip(nonstop_debate_2_path)
nonstop_debate_2_reader = NonstopVideoReader(nonstop_debate_2_path)
nonstop_debate_2_timer = 0
nonstop_debate_2_last_frame = None
nonstop_debate_2_frame_accumulator = 0
nonstop_debate_2_audio = None
nonstop_debate_2_audio_channel = pygame.mixer.Channel(10)
nonstop_debate_2_audio_started = False
nonstop_debate_2_replay_audio = None
nonstop_debate_2_replay_mode = False

if nonstop_debate_2_clip.audio is not None:
    nonstop_debate_2_audio_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "sounds", "nonstop_debate_2_audio.wav")
    nonstop_debate_2_clip.audio.write_audiofile(nonstop_debate_2_audio_path, fps=44100, codec="pcm_s16le", logger=None)
    nonstop_debate_2_audio = pygame.mixer.Sound(nonstop_debate_2_audio_path)
    nonstop_debate_2_audio.set_volume(1.0)
    # REPLAY AUDIO FROM SECOND 6
    nonstop_debate_2_replay_audio_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "sounds", "nonstop_debate_2_replay_audio.wav")
    replay_audio_clip = nonstop_debate_2_clip.audio.subclipped(6, nonstop_debate_2_clip.duration)
    replay_audio_clip.write_audiofile(nonstop_debate_2_replay_audio_path, fps=44100, codec="pcm_s16le", logger=None)
    nonstop_debate_2_replay_audio = pygame.mixer.Sound(nonstop_debate_2_replay_audio_path)
    nonstop_debate_2_replay_audio.set_volume(1.0)
        
countering_video_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),"assets","video","countering.mp4")
countering_clip = VideoFileClip(countering_video_path)
countering_video_reader = NonstopVideoReader(countering_video_path)
countering_video_timer = 0
countering_frame_accumulator = 0
countering_last_frame = None
# COUNTERING AUDIO
countering_audio = None
pygame.mixer.set_num_channels(16)
countering_audio_channel = pygame.mixer.Channel(8)
if countering_clip.audio is not None:
    countering_audio_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "sounds", "countering_audio.wav")
    countering_clip.audio.write_audiofile(countering_audio_path, fps=44100, codec="pcm_s16le", logger=None)
    countering_audio = pygame.mixer.Sound(countering_audio_path)
    countering_audio.set_volume(1.0)

# PICK THE EVIDENCE VIDEO
aigedit_video_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "video", "aigedit.mp4")
aigedit_clip = VideoFileClip(aigedit_video_path)
aigedit_video_reader = NonstopVideoReader(aigedit_video_path)
aigedit_video_timer = 0
aigedit_frame_accumulator = 0
aigedit_last_frame = None
# AIGEDIT AUDIO
aigedit_audio = None
aigedit_audio_channel = pygame.mixer.Channel(9)
if aigedit_clip.audio is not None:
    aigedit_audio_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "sounds", "aigedit_audio.wav")
    aigedit_clip.audio.write_audiofile(aigedit_audio_path, fps=44100, codec="pcm_s16le", logger=None)
    aigedit_audio = pygame.mixer.Sound(aigedit_audio_path)
    aigedit_audio.set_volume(1.0)

#TRIAL ASSETS
# CLASS TRIAL INTRO ASSETS
trial_background_1 = pygame.image.load("assets/backgrounds/trial_background_1.png").convert()
trial_background_2 = pygame.image.load("assets/backgrounds/trial_background_2.png").convert()
trial_background_3 = pygame.image.load("assets/backgrounds/trial_background_3.png").convert()
trial_background_4 = pygame.image.load("assets/backgrounds/trial_background_4.png").convert()
trial_background_5 = pygame.image.load("assets/backgrounds/trial_background_5.png").convert()
trial_background_6 = pygame.image.load("assets/backgrounds/trial_background_6.png").convert()
trial_background_7 = pygame.image.load("assets/backgrounds/trial_background_7.png").convert()
trial_background_8 = pygame.image.load("assets/backgrounds/trial_background_8.png").convert()
trial_background_9 = pygame.image.load("assets/backgrounds/trial_background_9.png").convert()
trial_background_10 = pygame.image.load("assets/backgrounds/trial_background_10.png").convert()
trial_background_11 = pygame.image.load("assets/backgrounds/trial_background_11.png").convert()
trial_background_12 = pygame.image.load("assets/backgrounds/trial_background_12.png").convert()
trial_background_13 = pygame.image.load("assets/backgrounds/trial_background_13.png").convert()
trial_background_14 = pygame.image.load("assets/backgrounds/trial_background_14.png").convert()
trial_background_15 = pygame.image.load("assets/backgrounds/trial_background_15.png").convert()
trial_background_16 = pygame.image.load("assets/backgrounds/trial_background_16.png").convert()
trial_background_17 = pygame.image.load("assets/backgrounds/trial_background_17.png").convert()
trial_background_18 = pygame.image.load("assets/backgrounds/trial_background_18.png").convert()
trial_background_19 = pygame.image.load("assets/backgrounds/trial_background_19.png").convert()
trial_background_20 = pygame.image.load("assets/backgrounds/trial_background_20.png").convert()
trial_background_21 = pygame.image.load("assets/backgrounds/trial_background_21.png").convert()
trial_background_22 = pygame.image.load("assets/backgrounds/trial_background_22.png").convert()
trial_background_23 = pygame.image.load("assets/backgrounds/trial_background_23.png").convert()
trial_background_24 = pygame.image.load("assets/backgrounds/trial_background_24.png").convert()
trial_background_25 = pygame.image.load("assets/backgrounds/trial_background_25.png").convert()
trial_background_26 = pygame.image.load("assets/backgrounds/trial_background_26.png").convert()
trial_background_27 = pygame.image.load("assets/backgrounds/trial_background_27.png").convert()
trial_background_28 = pygame.image.load("assets/backgrounds/trial_background_28.png").convert()
trial_background_29 = pygame.image.load("assets/backgrounds/trial_background_29.png").convert()
trial_background_39 = pygame.image.load("assets/backgrounds/trial_background_39.png").convert()
trial_background_40 = pygame.image.load("assets/backgrounds/trial_background_40.png").convert()
trial_background_41 = pygame.image.load("assets/backgrounds/trial_background_41.png").convert()
trial_background_42 = pygame.image.load("assets/backgrounds/trial_background_42.png").convert()
trial_background_44 = pygame.image.load("assets/backgrounds/trial_background_44.png").convert()
trial_background_45 = pygame.image.load("assets/backgrounds/trial_background_45.png").convert()
trial_background_46 = pygame.image.load("assets/backgrounds/trial_background_46.png").convert()
trial_background_47 = pygame.image.load("assets/backgrounds/trial_background_47.png").convert()
trial_background_48 = pygame.image.load("assets/backgrounds/trial_background_48.png").convert()
trial_background_49 = pygame.image.load("assets/backgrounds/trial_background_49.png").convert()
trial_dialogue_panel = pygame.image.load("assets/images/trial_ui.png").convert_alpha()
trial_monomoko = pygame.image.load("assets/characters/monomoko_trial.png").convert_alpha()
# SCALE UI ASSETS TO GAME RESOLUTION
trial_background_1 = pygame.transform.smoothscale(trial_background_1, (WIDTH, HEIGHT))
trial_background_2 = pygame.transform.smoothscale(trial_background_2, (WIDTH, HEIGHT))
trial_background_3 = pygame.transform.smoothscale(trial_background_3, (WIDTH, HEIGHT))
trial_background_4 = pygame.transform.smoothscale(trial_background_4, (WIDTH, HEIGHT))
trial_background_5 = pygame.transform.smoothscale(trial_background_5, (WIDTH, HEIGHT))
trial_background_6 = pygame.transform.smoothscale(trial_background_6, (WIDTH, HEIGHT))
trial_background_7 = pygame.transform.smoothscale(trial_background_7, (WIDTH, HEIGHT))
trial_background_8 = pygame.transform.smoothscale(trial_background_8, (WIDTH, HEIGHT))
trial_background_9 = pygame.transform.smoothscale(trial_background_9, (WIDTH, HEIGHT))
trial_background_10 = pygame.transform.smoothscale(trial_background_10, (WIDTH, HEIGHT))
trial_background_11 = pygame.transform.smoothscale(trial_background_11, (WIDTH, HEIGHT))
trial_background_12 = pygame.transform.smoothscale(trial_background_12, (WIDTH, HEIGHT))
trial_background_13 = pygame.transform.smoothscale(trial_background_13, (WIDTH, HEIGHT))
trial_background_14 = pygame.transform.smoothscale(trial_background_14, (WIDTH, HEIGHT))
trial_background_15 = pygame.transform.smoothscale(trial_background_15, (WIDTH, HEIGHT))
trial_background_16 = pygame.transform.smoothscale(trial_background_16, (WIDTH, HEIGHT))
trial_background_17 = pygame.transform.smoothscale(trial_background_17, (WIDTH, HEIGHT))
trial_background_18 = pygame.transform.smoothscale(trial_background_18, (WIDTH, HEIGHT))
trial_background_19 = pygame.transform.smoothscale(trial_background_19, (WIDTH, HEIGHT))
trial_background_20 = pygame.transform.smoothscale(trial_background_20, (WIDTH, HEIGHT))
trial_background_21 = pygame.transform.smoothscale(trial_background_21, (WIDTH, HEIGHT))
trial_background_22 = pygame.transform.smoothscale(trial_background_22, (WIDTH, HEIGHT))
trial_background_23 = pygame.transform.smoothscale(trial_background_23, (WIDTH, HEIGHT))
trial_background_24 = pygame.transform.smoothscale(trial_background_24, (WIDTH, HEIGHT))
trial_background_25 = pygame.transform.smoothscale(trial_background_25, (WIDTH, HEIGHT))
trial_background_26 = pygame.transform.smoothscale(trial_background_26, (WIDTH, HEIGHT))
trial_background_27 = pygame.transform.smoothscale(trial_background_27, (WIDTH, HEIGHT))
trial_background_28 = pygame.transform.smoothscale(trial_background_28, (WIDTH, HEIGHT))
trial_background_29 = pygame.transform.smoothscale(trial_background_29, (WIDTH, HEIGHT))
trial_background_39 = pygame.transform.smoothscale(trial_background_39, (WIDTH, HEIGHT))
trial_background_40 = pygame.transform.smoothscale(trial_background_40, (WIDTH, HEIGHT))
trial_background_41 = pygame.transform.smoothscale(trial_background_41, (WIDTH, HEIGHT))
trial_background_42 = pygame.transform.smoothscale(trial_background_42, (WIDTH, HEIGHT))
trial_background_44 = pygame.transform.smoothscale(trial_background_44, (WIDTH, HEIGHT))
trial_background_45 = pygame.transform.smoothscale(trial_background_45, (WIDTH, HEIGHT))
trial_background_46 = pygame.transform.smoothscale(trial_background_46, (WIDTH, HEIGHT))
trial_background_47 = pygame.transform.smoothscale(trial_background_47, (WIDTH, HEIGHT))
trial_background_48 = pygame.transform.smoothscale(trial_background_48, (WIDTH, HEIGHT))
trial_background_49 = pygame.transform.smoothscale(trial_background_49, (WIDTH, HEIGHT))
trial_dialogue_panel = pygame.transform.smoothscale(trial_dialogue_panel, (WIDTH, HEIGHT))
trial_monomoko = pygame.transform.smoothscale(trial_monomoko, (WIDTH, HEIGHT))
# CLASS TRIAL INTRO ANIMATION
class_trial_intro_timer = 0
class_trial_intro_duration = 3.0
class_trial_zoom_start = 1.4
class_trial_zoom_end = 1.0
class_trial_background_fade_duration = 1.0

#Trial Participants
sou_trial = pygame.image.load("assets/characters/sou_trial.png").convert_alpha()
sou_trial = pygame.transform.smoothscale(sou_trial, (WIDTH, HEIGHT))
atsushi_trial = pygame.image.load("assets/characters/atsushi_trial.png").convert_alpha()
atsushi_trial = pygame.transform.smoothscale(atsushi_trial, (WIDTH, HEIGHT))
misao_trial = pygame.image.load("assets/characters/misao_trial.png").convert_alpha()
misao_trial = pygame.transform.smoothscale(misao_trial, (WIDTH, HEIGHT))
shingo_trial = pygame.image.load("assets/characters/shingo_trial.png").convert_alpha()
shingo_trial = pygame.transform.smoothscale(shingo_trial, (WIDTH, HEIGHT))
youhei_trial = pygame.image.load("assets/characters/youhei_trial.png").convert_alpha()
youhei_trial = pygame.transform.smoothscale(youhei_trial, (WIDTH, HEIGHT))
azusa_trial = pygame.image.load("assets/characters/azusa_trial.png").convert_alpha()
azusa_trial = pygame.transform.smoothscale(azusa_trial, (WIDTH, HEIGHT))
osamu_trial = pygame.image.load("assets/characters/osamu_trial.png").convert_alpha()
osamu_trial = pygame.transform.smoothscale(osamu_trial, (WIDTH, HEIGHT))
ruka_trial = pygame.image.load("assets/characters/ruka_trial.png").convert_alpha()
ruka_trial = pygame.transform.smoothscale(ruka_trial, (WIDTH, HEIGHT))
mion_trial = pygame.image.load("assets/characters/isoda_trial.png").convert_alpha()
mion_trial = pygame.transform.smoothscale(mion_trial, (WIDTH, HEIGHT))
matthias_trial = pygame.image.load("assets/characters/matthias_trial.png").convert_alpha()
matthias_trial = pygame.transform.smoothscale(matthias_trial, (WIDTH, HEIGHT))

nonstop_debate_1_cards = [
    pygame.image.load("assets/ui/truth_cards_nsd_1.png").convert_alpha(),
    pygame.image.load("assets/ui/truth_cards_nsd_1(2).png").convert_alpha(),
    pygame.image.load("assets/ui/truth_cards_nsd_1(3).png").convert_alpha()]
for i, card in enumerate(nonstop_debate_1_cards):
    print(f"Card {i}: {card.get_size()}")
# PRE-SCALE NONSTOP DEBATE CARDS
nonstop_debate_1_cards_scaled = [
    pygame.transform.smoothscale(card, (WIDTH, HEIGHT))
    for card in nonstop_debate_1_cards]

nonstop_debate_2_cards = [
    pygame.image.load("assets/ui/truth_cards_nsd_2.png").convert_alpha(),
    pygame.image.load("assets/ui/truth_cards_nsd_2(1).png").convert_alpha(),
    pygame.image.load("assets/ui/truth_cards_nsd_2(2).png").convert_alpha(),
    pygame.image.load("assets/ui/truth_cards_nsd_2(3).png").convert_alpha()]
nonstop_debate_2_cards_scaled = [pygame.transform.smoothscale(card, (WIDTH, HEIGHT)) for card in nonstop_debate_2_cards]
nonstop_debate_2_card_index = 0

# SHOOTING SYSTEM (NSD 1)
nonstop_debate_1_shoot_stage = None
nonstop_debate_1_shoot_timer = 0
nonstop_debate_1_shoot_duration = 0.5
nonstop_debate_1_shoot_card = None
nonstop_debate_1_shoot_card_index = 0
nonstop_debate_1_shoot_timestamp = 0
# CORRECT ANSWER
nonstop_debate_1_correct_card_index = 0
# CORRECT SHOOTING TIME
nonstop_debate_1_correct_time_start = 29.0
nonstop_debate_1_correct_time_end = 33.5
# WRONG ANSWER FLASH
nonstop_debate_1_red_alpha = 0
nonstop_debate_1_red_fade_speed = 900
nonstop_debate_1_red_surface = pygame.Surface((WIDTH, HEIGHT))
nonstop_debate_1_red_surface.fill((255, 0, 0))

# SHOOTING SYSTEM (NSD 2)
nonstop_debate_2_shoot_stage = None
nonstop_debate_2_shoot_timer = 0
nonstop_debate_2_shoot_duration = 0.5
nonstop_debate_2_shoot_card_index = 0
nonstop_debate_2_shoot_timestamp = 0
# CORRECT ANSWER: MIDAZOLAM
nonstop_debate_2_correct_card_index = 2
# CORRECT TIMESTAMP
nonstop_debate_2_correct_time_start = 44.0
nonstop_debate_2_correct_time_end = 49.0
# WRONG ANSWER FLASH
nonstop_debate_2_red_alpha = 0
nonstop_debate_2_red_fade_speed = 900
nonstop_debate_2_red_surface = pygame.Surface((WIDTH, HEIGHT))
nonstop_debate_2_red_surface.fill((255, 0, 0))
# VIDEO FADE
nonstop_debate_2_fade_alpha = 0
nonstop_debate_2_fade_speed = 500

# PROLOG DIALOGUES
black_dialogues = [
    ("Yokoi Ruka", [("(Hey... I'm... ", BLUE), ("Yokoi Ruka", YELLOW), (".)", BLUE)]),
    ("Yokoi Ruka", "(It's been... seven days since we got trapped here, and we still haven't found a way out.)"),
    ("Yokoi Ruka", "(Some of us here are... starting to consider what the rabbit told us on our first day here.)")]
rabbit_dialogues = [
    ("Monomoko", "Welcome to the Kanagawa Futurist Technologies Institute."),
    ("Monomoko", "Please allow me to explain the circumstances of your residence here."),
    ("Monomoko", [("The only way to escape this building alive is ", WHITE), ("to kill someone.", YELLOW)]),
    ("Monomoko", "To win, you must either kill one of your peers without being caught, or you must survive through five trials and reach the game's ending state."),
    ("Monomoko", "If a student is found guilty of murder during a class trial, they too will meet the fate of death."),
    ("Monomoko", "We're very happy to have you joining us here for our game. Please, enjoy your stay and explore the floor at your leisure.")]
# DIALOGUE VOICE MAPPING
monomoko_prolog_voicemap = {
    ("RABBIT_DIALOGUE", 0): monomoko_v1,
    ("RABBIT_DIALOGUE", 1): monomoko_v2,
    ("RABBIT_DIALOGUE", 2): monomoko_v3,
    ("RABBIT_DIALOGUE", 3): monomoko_v4,
    ("RABBIT_DIALOGUE", 4): monomoko_v5,
    ("RABBIT_DIALOGUE", 5): monomoko_v6}
room_dialogues = [
    ("Yokoi Ruka", "(...)"),
    ("Yokoi Ruka", "(Not gonna lie, I think I might have considered taking that chance...)")]
fire_alarm_dialogues = [
    ("Yokoi Ruka", "(H-Huh...? What's that sound?)"),
    ("Yokoi Ruka", "(Is it... an alarm?)"),
    ("Yokoi Ruka", "(But where are we supposed to go?)"),
    ("Yokoi Ruka", "(There's no point just standing here.)"),
    ("Yokoi Ruka", "(Guess I'll have to go out there myself.)")]
hallway_dialogues = [
    ("Yokoi", [("(How do I turn the alarm off? I don't see a switch...)", BLUE)]),
    ("Tei", "God, shut the hell up! Why's it so damn loud?!"),
    ("Yokoi", [("(Huh?)", BLUE)]),
    ("Tei", "Ah, Yokoi."),
    ("Yokoi", "Y-Yeah..."),
    ("Tei", "..."),
    ("Tei", "Why the hell are you the only one awake!? Isn't this alarm bothering anyone else?!"),
    ("Yokoi", "Maybe we should just turning it off instead of waking everyone else up."),
    ("Tei", "Fine. Let's just head to the kitchen then."),
    ("Tei", "I think it's the most likely place to find an alarm switch, right?"),
    ("Yokoi", "Good idea."),
    ("Yokoi", [("(Tei and I hurried toward the kitchen, but then... something caught my eye.)", BLUE)])]
elevator_dialogues = [
    ("Yokoi", [("(The elevator in the lobby... I stopped Tei for a bit.)", BLUE)]),
    ("Yokoi", "T-Tei..."),
    ("Tei", "Hm? Yeah?"),
    ("Yokoi", "Everyone's supposed to be asleep in their rooms, right?"),
    ("Tei", "I think so. It's nighttime, after all. Why?"),
    ("Yokoi", "Well... T-then why is the elevator..."),
    ("Yokoi", "..."),
    ("Yokoi", "T-there's someone on the first floor! We have to get them before they... do anything stupid!"),
    ("Tei", "W-wait, Yokoi. Don't just go running off on your own like that... Breathe."),
    ("Tei", "I'll go turn off the fire alarm in the kitchen. You... stay here in case anyone gets out of the elevator, O-kay?"),
    ("Yokoi", "O-Okay...")]
tei_voice_map = {
    ("HALLWAY", 1): tei_p1,
    ("HALLWAY", 3): tei_p2,
    ("HALLWAY", 6): tei_p3,
    ("HALLWAY", 8): tei_p4,
    ("HALLWAY", 9): tei_p5,
    ("ELEVATOR", 2): tei_p6,
    ("ELEVATOR", 4): tei_p7,
    ("ELEVATOR", 8): tei_p8,
    ("ELEVATOR", 9): tei_p9}
yokoi_voice_map = {
    ("HALLWAY", 4): yokoi_p1,
    ("HALLWAY", 7): yokoi_p2,
    ("HALLWAY", 10): yokoi_p3,
    ("ELEVATOR", 1): yokoi_p4,
    ("ELEVATOR", 3): yokoi_p5,
    ("ELEVATOR", 5): yokoi_p6,
    ("ELEVATOR", 7): yokoi_p7,
    ("ELEVATOR", 10): yokoi_p8}
black_monologue_dialogues = [
    ("Yokoi", [("(Tei fled to the kitchen... and I just guard the elevator like a guard dog.)", BLUE)]),
    ("Yokoi", [("(I couldn't shake the uneasy feeling inside me.)", BLUE)]),
    ("Yokoi", [("(After Tei turned off the alarm, we get inside the the elevator together)", BLUE)]),
    ("Yokoi", [("(As the elevator doors closed, I can feel the chills beneath my skin.)", BLUE)]),
    ("Yokoi", [("(We wait, wait and wait until we eventually reached to the first floor.)", BLUE)]),
    ("Yokoi", [("(We get out from the elevator as soon as possible and checked the entire floor together... making sure no one was there.)", BLUE)]),
    ("Yokoi", [("(Finally, the last room we haven't checked. ", BLUE), ("The operating room.", YELLOW), (")", BLUE)]),
    ("Yokoi", [("(There's no one there.)", BLUE)]),
    ("Yokoi", [("(No one alive.)", YELLOW)])]
bda_monologue_dialogues = [
    ("Yokoi", "No..."),
    ("Yokoi", "Nonononono!... Not Nishiguchi! She was our group leader!"),
    ("????", "*Ding... Ding... Ding.. Ding... Dong...*"),
    ("Monomoko", "Attention students.")]
bda_monologue_index = 0
monomoko_announcement_voice_map = {
    ("BDA_MONOLOGUE", 2): monomoko_a1,
    ("BDA_MONOLOGUE", 3): monomoko_a2}
death_dialogues = [
    ("Yokoi", [("(I can't believe someone among us could kill someone like Nishiguchi.)", BLUE)]),
    ("Yokoi", [("(She was murdered... by some horrible, lowlife scumbag...)", BLUE)]),
    ("Yokoi", [("(I'll never forgive the killer. I need to bring them to justice.)", BLUE)])]
opening_trial_dialogues = [
    ("Yokoi", [("(...Her killer is in this room with us.)", BLUE)]),
    ("Yokoi", [("(Believing one of us killed her is unwholesome...)", BLUE)])]
opening_trial_dialogues_2 = [
    ("Yokoi", [("(I don't think i'll ever be fully prepared to find out who that person is...)", BLUE)]),
    ("Yokoi", [("(But we have to find out who it is either way, so we can lift our suspicions of each other...)", BLUE)])]
opening_trial_dialogues_3 = [
    ("Yokoi", [("(So we can...bring justice to her.)", BLUE)]),
    ("Yokoi", [("(I must fight till the bitter end.)", BLUE)])]
class_trial_dialogues = [
    ("Monomoko", "Hello students. Welcome to the Trial Grounds."),
    ("Monomoko", "Please make your way to your podium This is where you stand for the duration of the trial."),
    ("Yaitabashi Sou", "Looks like we're sticking together again! Isn't that cute?~"),
    ("Tei Atsushi", "I- Nghhh, can we just die?..."),
    ("Denden", "Doctor! We're next to each other!"),
    ("Hirose", "Yeah, Denden."),
    ("Ninomiya Youhei", "Okay, cool, everyone loves their spots, awesome. How do we do a trial though?"),
    ("Monomoko", "Please allow me to explain the process. You may use the time provided to discuss anything you'd like."),
    ("Monomoko", "But at the end of your discussion, you must select the student you believe is guilty of committing the murder."),
    ("Maekawa", "And if we get it wrong?"),
    ("Monomoko", "Then the entire student body will be executed instead, and the killer will be set free."),
    ("Azusa", "Cool, so we should probably get it right then."),
    ("Osamu", "Where do we even start though?"),
    ("Ruka", "I think it would probably be wise to start with discussing the actual crime scene first."),
    ("Ruka", "That way, we'll be on the same page."),
    ("Misao", "But wouldn't be smart to start with our testimonies? We'll know if someone's testimony doesn't match the scene!"),
    ("Azusa", "Are you freaking stupid? Are you gonna remember all ten testimonies for the entire trial?"),
    ("Misao", "Ooh, maybe! It'd be really impressive if i did!"),
    ("Azusa", "You're not gonna tho!"),
    ("Atsushi", "[sighs] despite the phrasing, she's right. Nobody's going to remember all ten alibis for the entire trial."),
    ("Atsushi", "I think we should focus on everything going on in the operating room. For that, i need everyone to be following along for this."),
    ("Sou", "Why wouldn't they? They love when you talk."),

    ("Ruka", "The murder weapon is not a knife."),
    ("Mion", "It's not?"),
    ("Ruka", "If you checked at her body, you wouldn't found any blood on her. She was mostly unharmed by the look of it."),
    ("Ruka", "It's unlikely to kill someone with a knife without drawing any blood on them."),
    ("Hirose", " I do think so too. But, if that's the case, what could the murder weapon be?"),
    ("Ruka", "I think we should-"),
    ("Yaitabashi", "Pfft.. there's no way you're making it to the next trial."),
    ("Ruka", " I-.. excuse me?"),
    ("Yaitabashi", "Seriously? Do you hear yourself? You just blew up the killer's murder weapon trick in a couple minutes."),
    ("Yaitabashi", "If i wanted to kill someone, I think i'd probably try to take out the person who runs the trial without a single mistake."),
    ("Ruka", "..."),
    ("Yaitabashi", "Just saying~"),
    ("Azusa", "How about just shut up you forking dweeb?!"),
    ("Atsushi", "Can we focus on the case at hand, please?"),
    ("Ruka", "..."),
    ("Ruka", "Anyway.. I think we should figure out the murder weapon by her injuries."),
    ("Ruka", [("(The fatal injury on Nishiguchi's body.. I think i remember that..)", BLUE)]),
    ("Ruka", "How about we talk about her neck?"),
    ("Misao", "Hm?... what happened to her neck?"),
    ("Atsushi", "There's a puncture mark on her neck when Shishikura and I investigate her body."),
    ("Osamu", "H-he's right. There's also something in the operating room trash can."),
    ("Osamu", "There's a cloth with red stain and a broken glass. Not… too much broken glass."),
    ("Osamu", "But enough for me to cut my finger a bit when i wasn't paying enough attention."),
    ("Azusa", "You what?! I'll beat the fork out of that glass."),
    ("Osamu", "Wh- don't!"),
    ("Sou", "Hmm.. i mean.. it's must be Hirose then, right?"),
    ("Shingo", "Wh- excuse me?!"),
    ("Ruka", "This is the end of our game! Hope you enjoy!")]

class_trial_dialogue_index = 0
nonstop_debate_1_neutral_dialogues = [
    ("Hirose's right, it doesn't sound right. Someone is contradicting the truth."),
    ("I have to focus, shoot that logic off.")]
nonstop_debate_1_neutral_dialogue_index = 0
# NONSTOP DEBATE 2 NEUTRAL DIALOGUES
nonstop_debate_2_neutral_dialogues = [
    ("I must seek for the truth."),
    ("They're all blaming Hirose, but whether is him or not, it wouldn't matter because...")]
nonstop_debate_2_neutral_dialogue_index = 0
# NONSTOP DEBATE 2 NEUTRAL FADE
nonstop_debate_2_neutral_fade_alpha = 0
nonstop_debate_2_neutral_fade_speed = 500
# NEUTRAL TRANSITION
nonstop_debate_1_neutral_fade_alpha = 0
nonstop_debate_1_neutral_fade_speed = 500
# BLACK OVERLAY
nonstop_debate_1_black_overlay = pygame.Surface((WIDTH, HEIGHT))
nonstop_debate_1_black_overlay.fill(BLACK)


nonstop_debate_1_cards_names = ["VICTIM'S BODY STATE", "STOVE VALVE", "CHAIR"]
# NONSTOP DEBATE CARD INDEX
nonstop_debate_1_card_index = 0


class Button:
    def __init__(self, text, x, y, width, height):
        self.text = text
        self.rect = pygame.Rect(x, y, width, height)
        self.hover_amount = 0.0
        self.was_hovering = False

    def draw(self, surface, dt):
        mouse_pos = pygame.mouse.get_pos()
        hovering = self.rect.collidepoint(mouse_pos)
        # HOVER SOUND
        if hovering and not self.was_hovering:
            hover_sound.play()
        self.was_hovering = hovering
        # SMOOTH HOVER ANIMATION
        target = 1.0 if hovering else 0.0
        speed = 10 * dt
        if self.hover_amount < target:
            self.hover_amount = min(self.hover_amount + speed, target)
        elif self.hover_amount > target:
            self.hover_amount = max(self.hover_amount - speed, target)
        # BUTTON COLORS
        normal_color = (0, 0, 0)
        hover_color = (245, 240, 240)
        text_normal = WHITE
        text_hover = (0, 0, 0)
        # COLOR TRANSITION
        button_color = tuple(int(normal_color[i] + (hover_color[i] - normal_color[i]) * self.hover_amount)for i in range(3))
        text_color = tuple(int(text_normal[i] + (text_hover[i] - text_normal[i]) * self.hover_amount) for i in range(3))
        # FADE SIDES BUTTON
        gradient_surface = pygame.Surface((self.rect.width, self.rect.height), pygame.SRCALPHA)
        fade_width = int(self.rect.width * 0.25)
        max_alpha = int(150 + (105 * self.hover_amount))
        for x in range(self.rect.width):
            # Calculate horizontal fade
            fade = min(1.0, x / fade_width, (self.rect.width - 1 - x) / fade_width)
            fade = max(0.0, fade)
            alpha = int(max_alpha * fade)
            pygame.draw.line(gradient_surface, (*button_color, alpha), (x, 0), (x, self.rect.height))
        surface.blit(gradient_surface, self.rect.topleft)
        # BUTTON TEXT
        text_surface = button_font.render(self.text, True, text_color)
        text_rect = text_surface.get_rect()
        text_offset_x = 0
        text_offset_y = 5
        text_rect.center = (self.rect.centerx + text_offset_x, self.rect.centery + text_offset_y)
        surface.blit(text_surface, text_rect)

    def is_clicked(self, event):
        if (event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.rect.collidepoint(event.pos)):
            click_sound.play()
            return True
        return False
    
fade_alpha = 255
fade_speed = 300
button_width = 400
button_height = 45
button_x = 80
next_button = Button("NEW GAME", button_x, 300, button_width, button_height)
load_button = Button("LOAD GAME", button_x, 375, button_width, button_height)
option_button = Button("OPTIONS", button_x, 450, button_width, button_height)
exit_button = Button("EXIT", button_x, 525, button_width, button_height)
game_state = "MENU"
pygame.mixer.music.play(-1)  # Loop the music

def draw_menu(dt):
    # Draw background
    screen.blit(background, (0, 0))
    # Draw spinning symbol
    draw_spinning_symbol(dt)
    # Draw buttons
    next_button.draw(screen, dt)
    load_button.draw(screen, dt)
    option_button.draw(screen, dt)
    exit_button.draw(screen, dt)

def draw_placeholder(title_text):
    screen.fill(BLACK)
    title = button_font.render(title_text, True,WHITE)
    screen.blit(title, title.get_rect(center=(WIDTH // 2, 300)))
    info = small_font.render("Press ESC to return to menu",True, WHITE)
    screen.blit(info, info.get_rect(center=(WIDTH // 2, 400)))

def draw_spinning_symbol(dt):
    global spinning_angle
    # ROTATION
    spinning_angle = (spinning_angle + spinning_speed * dt) % 360
    # Rotate image
    rotated_image = pygame.transform.rotate(spinning_image, spinning_angle)
    # Keep rotation centered
    rotated_rect = rotated_image.get_rect(center=spinning_center)
    # Draw image
    screen.blit(rotated_image, rotated_rect)

def wrap_text(text, font, max_width):
    words = text.split(" ")
    lines = []
    current_line = ""
    for word in words:
        test_line = current_line + word + " "
        if font.size(test_line)[0] <= max_width:
            current_line = test_line
        else:
            lines.append(current_line.strip())
            current_line = word + " "
    if current_line:
        lines.append(current_line.strip())
    return lines

# Rabbit size
rabbit_width = 400
rabbit_height = int(rabbit_image.get_height() * rabbit_width / rabbit_image.get_width())
rabbit_image = pygame.transform.smoothscale(rabbit_image, (rabbit_width, rabbit_height))
# Rabbit position: center screen
rabbit_rect = rabbit_image.get_rect(center=(WIDTH // 2, HEIGHT // 2))

def draw_prolog(dt):
    global prolog_stage
    global rabbit_alpha
    global fade_alpha
    global dialogue_index
    # BLACK SCREEN - DIALOGUE 1 TO 3
    if prolog_stage == "BLACK_DIALOGUE":
        screen.fill(BLACK)
        name, text = black_dialogues[dialogue_index]
        draw_dialogue(text, dt)
    # RABBIT FADE IN
    elif prolog_stage == "RABBIT_FADE_IN":
        screen.fill(BLACK)
        rabbit_alpha = min(255, rabbit_alpha + fade_speed * dt)
        rabbit_image.set_alpha(int(rabbit_alpha))
        screen.blit(rabbit_image, rabbit_rect)
        if rabbit_alpha >= 255:
            prolog_stage = "RABBIT_DIALOGUE"
            dialogue_index = 0
    # RABBIT DIALOGUE - 4 TO 9
    elif prolog_stage == "RABBIT_DIALOGUE":
        screen.fill(BLACK)
        rabbit_image.set_alpha(255)
        screen.blit(rabbit_image, rabbit_rect)
        name, text = rabbit_dialogues[dialogue_index]
        draw_dialogue(text, dt)
    # RABBIT FADE OUT
    elif prolog_stage == "RABBIT_FADE_OUT":
        screen.fill(BLACK)
        rabbit_alpha = max(0, rabbit_alpha - fade_speed * dt)
        rabbit_image.set_alpha(int(rabbit_alpha))
        screen.blit(rabbit_image, rabbit_rect)
        if rabbit_alpha <= 0:
            start_room_fade_in()
    # BEDROOM FADE IN
    elif prolog_stage == "ROOM_FADE_IN":
        screen.fill(BLACK)
        fade_alpha = max(0, fade_alpha - fade_speed * dt)
        bedroom_background.set_alpha(int(255 - fade_alpha))
        screen.blit(bedroom_background, (0, 0))
        if fade_alpha <= 0:
            bedroom_background.set_alpha(255)
            prolog_stage = "ROOM_DIALOGUE"
            dialogue_index = 0
    # BEDROOM DIALOGUE
    elif prolog_stage == "ROOM_DIALOGUE":
        screen.blit(bedroom_background, (0, 0))
        name, text = room_dialogues[dialogue_index]
        draw_dialogue(text, dt)
    # DAILY LIFE PLACEHOLDER
    elif prolog_stage == "DAILY_LIFE":
        draw_placeholder("DAILY LIFE")
        
# PROLOG VARIABLES
prolog_stage = "BLACK_DIALOGUE"
dialogue_index = 0
fade_alpha = 255
fade_speed = 300
dialogue_character_cache = {}

# DAILY LIFE VARIABLES
daily_life_stage = "FIRE_ALARM"
daily_life_index = 0
daily_life_timer = 0
flash_alpha = 0
flash_speed = 600
flash_triggered = False
hallway_index = 0
tei_visible = False
yokoi_visible = False
fire_alarm_stopped = False
#HALLWAY TRANSISTION
hallway_fade_alpha = 255
hallway_fade_speed = 500
hallway_transition_alpha = 0
hallway_transition_speed = 500
hallway_transition_active = False
# ELEVATOR TRANSITION
elevator_transition_alpha = 0
elevator_transition_speed = 400
elevator_black_timer = 0
elevator_black_duration = 1
elevator_dialogue_alpha = 0
elevator_dialogue_fade_active = False
elevator_dialogue_fade_duration = 0.8
elevator_index = 0
elevator_fade_alpha = 0
name_alpha = 255
death_dialogue_index = 0
death_dialogue_active = False
#TEI TRANSITION
tei_alpha = 0
tei_fade_speed = 500
tei_fade_active = False
tei_dialogue_waiting = False
# SPRITE CROSSFADE
sprite_transition_duration = 0.25  # Durasi transisi dalam detik
sprite_transition_timer = 0
previous_sprite = None
current_transition_sprite = None
sprite_transition_active = False

# TRIAL MENU VARIABLES
trial_menu_alpha = 0
trial_menu_buttons = [("VIEW TRUTH CARDS", pygame.Rect(820, 340, 380, 55)), ("LOCATION MAP", pygame.Rect(820, 415, 380, 55)), ("BEGIN TRIAL", pygame.Rect(820, 490, 380, 55))]
trial_menu_hovered = None
monomoko_a3_channel = pygame.mixer.Channel(4)
trial_menu_delay_start = None
trial_text_offset_top = 0
trial_text_offset_bottom = 0
trial_text_speed = 120
trial_menu_hovered_button = None
truth_card_index = 0
trial_menu_fade = 255
trial_menu_fading_out = False
trial_transition_stage = None
trial_transition_timer = 0
trial_menu_fade_speed = 300
trial_black_delay = 1.0
death_image_alpha = 0
death_ui_alpha = 0
death_dialogue_delay = 0.5
death_dialogue_timer = 0
opening_trial_stage = "IDLE"
opening_trial_timer = 0
opening_trial_index = 0
opening_trial_last_frame = None
death_fadeout_alpha = 255
death_fadeout_speed = 500
opening_trial_ui_alpha = 0
opening_trial_ui_fade_speed = 500
opening_trial_dialogue_active = False
opening_trial_dialogue_timer = 0
opening_trial_dialogue_index = 0
opening_trial_fade_alpha = 0
opening_trial_wait_timer = 0
opening_trial_fade_speed = 300
opening_trial_wait_duration = 1.0
# SECOND BACKGROUND CAMERA ANIMATION
class_trial_camera_timer = 0
class_trial_sou_zoom_duration = 3.0
class_trial_tei_pan_duration = 1.5
class_trial_new_zoom_start = 1.65
class_trial_new_zoom_end = 1.15
class_trial_tei_zoom = 1.55
# THIRD BACKGROUND CAMERA ANIMATION
class_trial_denden_focus = 0.34
class_trial_hirose_focus = 0.65
class_trial_denden_zoom = 1.40
class_trial_hirose_zoom = 1.40
class_trial_hirose_pan_duration = 1.5
# FOURTH BACKGROUND CAMERA ANIMATION
class_trial_ninomiya_zoom_duration = 4.0
class_trial_ninomiya_zoom_start = 1.0
class_trial_ninomiya_zoom_end = 1.25
class_trial_ninomiya_focus_x = 0.49
class_trial_ninomiya_focus_y = 0.32
# MONOMOKO PROCESS EXPLANATION CAMERA
class_trial_process_zoom_duration = 1.0
class_trial_process_zoom_start = 1.35
class_trial_process_zoom_end = 1.0
# MAEKAWA CAMERA PAN
class_trial_maekawa_pan_duration = 1.5
class_trial_maekawa_zoom = 1.15
class_trial_maekawa_start_focus = 0.35
class_trial_maekawa_end_focus = 0.50
# MONOMOKO INDEX 10 ZOOM
class_trial_monomoko_zoom_duration = 4.0
class_trial_monomoko_zoom_start = 1.0
class_trial_monomoko_zoom_end = 1.25
# CLASS TRIAL INTRO FADE OUT
class_trial_intro_fade_alpha = 0
class_trial_intro_fade_speed = 500
class_trial_video_delay_timer = 0
class_trial_video_delay_duration = 1.5
truth_cards_return_state = "TRIAL_MENU"
# COUNTERING FADE OUT
countering_fade_alpha = 0
countering_fade_speed = 500
# AFTER COUNTERING TRANSITION
countering_wait_timer = 0
countering_wait_duration = 1.0
countering_scene_fade_alpha = 0
countering_scene_fade_speed = 500

# ZOOM IN (INDEX 23)
class_trial_isoda_zoom_duration = 4.0
class_trial_isoda_zoom_start = 1.0
class_trial_isoda_zoom_end = 1.25
# BOTTOM TO TOP (INDEX 24)
class_trial_yokoi_pan_duration = 4.0
class_trial_yokoi_zoom = 1.0
class_trial_yokoi_focus_x = 0.50
class_trial_yokoi_focus_y = 0.40

# PICK THE EVIDENCE
pick_evidence_fade_alpha = 255
pick_evidence_fade_speed = 500
aigedit_fade_out_speed = 255
pick_evidence_red_alpha = 255
pick_evidence_red_fade_speed = 70
pick_evidence_red_surface = pygame.Surface((WIDTH, HEIGHT))
pick_evidence_red_surface.fill((255, 0, 0))
# CORRECT ANSWER
pick_evidence_correct_card_index = 4
# PREVENT REPEATING PICK THE EVIDENCE
pick_evidence_completed = False
aigedit_black_timer = 0
aigedit_black_duration = 1.0

# TRUTH CARDS
truth_card_files = ["body_state", "knife", "alarm_incident", "nishiguchi_knee", "nishiguchi_neck", "crooked_table", "stove_valve", "midazolam", "chair", "missing_cord", "maekawa_account", "stained_cloth", "ninomiya_account", "matthias_account"]
truth_card_names = ["Victim's Body State", "Knife", "Fire Alarm", "Bruised Knees", "Puncture Wound", "Crooked Tables", "Stove Valve", "Midazolam", "Chair", "Missing Cord", "Maekawa's Account", "Cloth with Red Stain", "Ninomiya's Account", "Matthias's Account"]
truth_card_images = []
for filename in truth_card_files:
    image = pygame.image.load(f"assets/images/truth_cards/{filename}.png" ).convert()
    image = pygame.transform.smoothscale(image, (WIDTH, HEIGHT))
    truth_card_images.append(image)

def start_fire_alarm():
    if not fire_alarm_channel.get_busy():
        fire_alarm_channel.play(fire_alarm, loops=-1)
def start_sprite_transition(new_sprite):
    global previous_sprite, current_transition_sprite
    global sprite_transition_timer, sprite_transition_active
    if new_sprite is current_transition_sprite:
        return
    previous_sprite = current_transition_sprite
    current_transition_sprite = new_sprite
    sprite_transition_timer = 0
    sprite_transition_active = True

def draw_hallway(dt):
    global sprite_transition_timer
    global previous_sprite
    global current_transition_sprite
    global sprite_transition_active
    global tei_dialogue_waiting
    screen.blit(hallway_background, (0, 0))
    current_sprite = get_hallway_sprite(hallway_index)
    # DETECT SPRITE CHANGE
    if current_sprite is not current_transition_sprite:
        start_sprite_transition(current_sprite)
    # SPRITE CROSSFADE
    if sprite_transition_active:
        sprite_transition_timer += dt
        progress = min(sprite_transition_timer / sprite_transition_duration, 1)
        # OLD SPRITE
        if previous_sprite is not None:
            old_surface = previous_sprite.copy()
            old_surface.set_alpha(int(255 * (1 - progress)))
            screen.blit(old_surface, (0, 0))
        # NEW SPRITE
        if current_transition_sprite is not None:
            new_surface = current_transition_sprite.copy()
            new_surface.set_alpha(int(255 * progress))
            screen.blit(new_surface, (0, 0))
        # TRANSITION FINISHED
        if progress >= 1:
            sprite_transition_active = False
            previous_sprite = None
            # ALLOW DIALOGUE TO CONTINUE
            tei_dialogue_waiting = False
    else:
        if current_transition_sprite is not None:
            screen.blit(current_transition_sprite, (0, 0))
    # DIALOGUE
    name, text = hallway_dialogues[hallway_index]
    current_name_image = (tei_name_image if name == "Tei" else yokoi_name_image)
    draw_dialogue(text, dt, custom_name_image=current_name_image)

def draw_daily_life(dt):
    global daily_life_stage
    global daily_life_timer
    global dialogue_alpha
    global visible_characters
    global typewriter_timer
    global daily_life_index
    global flash_alpha
    global hallway_transition_alpha
    global elevator_transition_alpha
    global elevator_black_timer
    global elevator_dialogue_alpha
    global elevator_dialogue_fade_active
    global elevator_index
    global elevator_fade_alpha
    global bda_video_timer
    global bda_monologue_index
    global bda_audio
    global bda_audio_channel
    global fire_alarm_stopped
    global rabbit_alpha
    global trial_menu_alpha
    global game_state
    global trial_menu_delay_start

    # FIRE ALARM WAIT
    if daily_life_stage == "FIRE_ALARM_WAIT":
        screen.blit(bedroom_background, (0, 0))
        daily_life_timer += dt
        if daily_life_timer >= 1:
            daily_life_stage = "FIRE_ALARM"
            dialogue_alpha = 0
            visible_characters = 0
            typewriter_timer = 0
            start_flash()

    # FIRE ALARM DIALOGUE
    elif daily_life_stage == "FIRE_ALARM":
        screen.blit(bedroom_background, (0, 0))
        dialogue_text = fire_alarm_dialogues[daily_life_index][1]
        draw_dialogue(dialogue_text, dt)

    # HALLWAY TRANSITION
    elif daily_life_stage == "HALLWAY_TRANSITION":
        screen.blit(bedroom_background, (0, 0))
        hallway_surface = hallway_background.copy()
        hallway_surface.set_alpha(int(hallway_transition_alpha))
        screen.blit(hallway_surface, (0, 0))
        hallway_transition_alpha = min(255, hallway_transition_alpha + hallway_transition_speed * dt)
        if hallway_transition_alpha >= 255:
            daily_life_stage = "HALLWAY"
            dialogue_alpha = 0
            visible_characters = 0
            typewriter_timer = 0

    # HALLWAY DIALOGUE
    elif daily_life_stage == "HALLWAY":
        draw_hallway(dt)

    # ELEVATOR FADE OUT
    elif daily_life_stage == "ELEVATOR_FADE_OUT":
        screen.blit(hallway_background, (0, 0))
        current_sprite = get_hallway_sprite(hallway_index)
        if current_sprite is not None:
            screen.blit(current_sprite, (0, 0))
        name, text = hallway_dialogues[hallway_index]
        current_name_image = (tei_name_image if name == "Tei" else yokoi_name_image)
        visible_characters = get_dialogue_length(text)
        typewriter_timer = 0
        draw_dialogue(text, dt, custom_name_image=current_name_image)
        elevator_transition_alpha = min(255, elevator_transition_alpha + elevator_transition_speed * dt)
        black_surface = pygame.Surface((WIDTH, HEIGHT))
        black_surface.fill(BLACK)
        black_surface.set_alpha(int(elevator_transition_alpha))
        screen.blit(black_surface, (0, 0))
        if elevator_transition_alpha >= 255:
            daily_life_stage = "ELEVATOR_BLACK"
            elevator_black_timer = 0

    # ELEVATOR BLACK SCREEN
    elif daily_life_stage == "ELEVATOR_BLACK":
        screen.fill(BLACK)
        elevator_black_timer += dt
        if elevator_black_timer >= elevator_black_duration:
            daily_life_stage = "ELEVATOR_FADE_IN"
            elevator_transition_alpha = 255

    # ELEVATOR FADE IN
    elif daily_life_stage == "ELEVATOR_FADE_IN":
        screen.blit(elevator_background, (0, 0))
        elevator_transition_alpha = max(0, elevator_transition_alpha - elevator_transition_speed * dt)
        black_surface = pygame.Surface((WIDTH, HEIGHT))
        black_surface.fill(BLACK)
        black_surface.set_alpha(int(elevator_transition_alpha))
        screen.blit(black_surface, (0, 0))
        if elevator_transition_alpha <= 0:
            daily_life_stage = "ELEVATOR"
            elevator_dialogue_alpha = 0
            elevator_dialogue_fade_active = True  
            elevator_index = 0
            dialogue_alpha = 0
            visible_characters = 0
            typewriter_timer = 0

    # ELEVATOR
    elif daily_life_stage == "ELEVATOR":
        screen.blit(elevator_background, (0, 0))
        name, text = elevator_dialogues[elevator_index]
        current_name_image = tei_name_image if name == "Tei" else yokoi_name_image
        draw_dialogue(text, dt, fade_mode="in", custom_name_image=current_name_image)

    elif daily_life_stage == "ELEVATOR_TO_BLACK":
        screen.blit(elevator_background, (0, 0))
        name, text = elevator_dialogues[elevator_index]
        current_name_image = tei_name_image if name == "Tei" else yokoi_name_image
        draw_dialogue(text, dt, custom_name_image=current_name_image)
        elevator_fade_alpha = min(255, elevator_fade_alpha + 300 * dt)
        fade_surface = pygame.Surface((WIDTH, HEIGHT))
        fade_surface.fill(BLACK)
        fade_surface.set_alpha(int(elevator_fade_alpha))
        screen.blit(fade_surface, (0, 0))
        if elevator_fade_alpha >= 255:
            daily_life_stage = "BLACK_MONOLOGUE"
            daily_life_index = 0
            visible_characters = 0
            typewriter_timer = 0
            dialogue_alpha = 0

    elif daily_life_stage == "BLACK_MONOLOGUE":
        screen.fill((0, 0, 0))
        name, dialogue_text = black_monologue_dialogues[daily_life_index]
        draw_dialogue(dialogue_text, dt)
        if daily_life_index == 2 and not fire_alarm_stopped:
            fadeout_fire_alarm(3000)
            fire_alarm_stopped = True

    elif daily_life_stage == "BDA_PANEL_FADE_OUT":
        screen.fill(BLACK)
        name, dialogue_text = black_monologue_dialogues[daily_life_index]
        draw_dialogue(dialogue_text, dt, fade_mode="out")
        if dialogue_alpha <= 0:
            daily_life_stage = "BDA_VIDEO"
            bda_video_timer = 0
            if bda_audio is not None:
                bda_audio_channel.stop()
                bda_audio_channel.play(bda_audio)

    elif daily_life_stage == "BDA_VIDEO":
        screen.fill(BLACK)
        if bda_clip is None:
            bda_audio_channel.stop()
            daily_life_stage = "BDA_PANEL_FADE_OUT"
        else:
            if bda_video_timer < bda_clip.duration:
                frame = bda_clip.get_frame(bda_video_timer)
                frame_surface = pygame.surfarray.make_surface(np.transpose(frame, (1, 0, 2)))
                frame_surface = pygame.transform.smoothscale(frame_surface, (WIDTH, HEIGHT))
                screen.blit(frame_surface, (0, 0))
                bda_video_timer += dt
            else:
                bda_audio_channel.stop()
                daily_life_stage = "BDA_MONOLOGUE"
                bda_monologue_index = 0
                dialogue_alpha = 0
                visible_characters = 0
                typewriter_timer = 0

    elif daily_life_stage == "BDA_MONOLOGUE":
        screen.fill(BLACK)
        # MONOMOKO SPRITE
        if bda_monologue_index in [2, 3]:
            if bda_monologue_index == 2:
                rabbit_alpha = min(255, rabbit_alpha + fade_speed * dt)
            rabbit_surface = rabbit_image.copy()
            rabbit_surface.set_alpha(int(rabbit_alpha))
            rabbit_rect = rabbit_surface.get_rect(center=(WIDTH // 2, HEIGHT // 2))
            screen.blit(rabbit_surface, rabbit_rect)
        name, dialogue_text = bda_monologue_dialogues[bda_monologue_index]
        if bda_monologue_index in [2, 3]:
            draw_dialogue(dialogue_text, dt, custom_name_image=monomoko_name_image)
        else:
            draw_dialogue(dialogue_text, dt, custom_name_image=yokoi_name_image)

    elif daily_life_stage == "BDA_ANNOUNCEMENT":
        screen.fill(BLACK)
        if not monomoko_a3_channel.get_busy():
            if trial_menu_delay_start is None:
                trial_menu_delay_start = pygame.time.get_ticks()
            elif pygame.time.get_ticks() - trial_menu_delay_start >= 1000:
                game_state = "TRIAL_MENU"
                trial_menu_alpha = 0

    # FIRE ALARM FLASH EFFECT
    if flash_alpha > 0 and daily_life_stage in ["FIRE_ALARM_WAIT","FIRE_ALARM"]:
        flash_alpha = max(0, flash_alpha - flash_speed * dt)
        flash_surface = pygame.Surface((WIDTH, HEIGHT))
        flash_surface.fill(WHITE)
        flash_surface.set_alpha(int(flash_alpha))
        screen.blit(flash_surface, (0, 0))

# FONTS
dialogue_font = pygame.font.SysFont("segoeui", 22, bold=True)
name_font = pygame.font.SysFont("impact", 26)

# DIALOGUE ANIMATION
dialogue_alpha = 0
dialogue_fade_speed = 900
visible_characters = 0
typewriter_speed = 40
typewriter_timer = 0
rabbit_alpha = 0


def draw_trial_menu(dt):
    global trial_menu_alpha
    global trial_menu_hovered_button
    trial_menu_alpha = min(255, trial_menu_alpha + fade_speed * dt)
    # BACKGROUND
    background_surface = trial_menu_background
    background_surface.set_alpha(int(trial_menu_alpha))
    screen.blit(background_surface, (0, 0))
    # MOVING CLASS TRIAL TEXT
    draw_trial_text(dt)
    # BUTTONS
    mouse_pos = pygame.mouse.get_pos()
    for text, rect in trial_menu_buttons:
        hovered = rect.collidepoint(mouse_pos)
        if hovered and trial_menu_hovered_button != text:
            hover_sound.play()
            trial_menu_hovered_button = text
        elif not hovered and trial_menu_hovered_button == text:
            trial_menu_hovered_button = None
        button_color = (245, 240, 240) if hovered else (0, 0, 0)
        text_color = BLACK if hovered else WHITE
        # BUTTON SURFACE
        button_surface = pygame.Surface(rect.size, pygame.SRCALPHA)
        fade_width = int(rect.width * 0.25)
        for x in range(rect.width):
            fade = min(1.0, x / fade_width, (rect.width - 1 - x) / fade_width)
            fade = max(0.0, fade)
            alpha = int(trial_menu_alpha * fade)
            pygame.draw.line(button_surface, (*button_color, alpha), (x, 0), (x, rect.height))
        screen.blit(button_surface, rect.topleft)
        # BUTTON TEXT
        text_surface = button_font.render(text, True, text_color)
        text_rect = text_surface.get_rect(center=rect.center)
        screen.blit(text_surface, text_rect)
    # TRIAL MENU FADE OUT + BLACK DELAY
    if trial_transition_stage == "FADE_OUT":
        fade_alpha = 255 - int(trial_menu_fade)
    elif trial_transition_stage == "BLACK_DELAY":
        fade_alpha = 255
    else:
        fade_alpha = 0
    if fade_alpha > 0:
        fade_surface = pygame.Surface((WIDTH, HEIGHT))
        fade_surface.fill(BLACK)
        fade_surface.set_alpha(fade_alpha)
        screen.blit(fade_surface, (0, 0))

def draw_truth_cards():
    # FULL-SCREEN CARD DESIGN
    screen.blit(truth_card_images[truth_card_index], (0, 0))

def draw_nonstop_debate_1_cards():
    selected_card = nonstop_debate_1_cards_scaled[nonstop_debate_1_card_index]
    screen.blit(selected_card, (0, 0))

def draw_nonstop_debate_2_cards():
    selected_card = nonstop_debate_2_cards_scaled[nonstop_debate_2_card_index]
    screen.blit(selected_card, (0, 0))

def draw_location_map():
    screen.blit(location_map_image, (0, 0))

def draw_trial():
    screen.fill((0, 0, 0))

def draw_death_image(dt):
    global death_image_alpha
    global death_ui_alpha
    global death_dialogue_timer
    global death_dialogue_active
    global dialogue_alpha
    screen.fill(BLACK)
    # 1. DEATH IMAGE FADE IN
    if death_image_alpha < 255:
        death_image_alpha = min(255, death_image_alpha + 300 * dt)
    death_surface = death_image.copy()
    death_surface.set_alpha(int(death_image_alpha))
    screen.blit(death_surface, (0, 0))
    # 2. WAIT BEFORE DIALOGUE UI
    if death_image_alpha >= 255:
        death_dialogue_timer += dt
        if death_dialogue_timer >= death_dialogue_delay:
            # 3. DIALOGUE PANEL FADE IN
            if not death_dialogue_active:
                name, text = death_dialogues[death_dialogue_index]
                draw_dialogue(text, dt, custom_name_image=yokoi_name_image)
                death_ui_alpha = dialogue_alpha
                if dialogue_alpha >= 255:
                    death_dialogue_active = True
            # 4. DISPLAY DIALOGUE
            else:
                name, text = death_dialogues[death_dialogue_index]
                draw_dialogue(text, dt, custom_name_image=yokoi_name_image)
                death_ui_alpha = dialogue_alpha

def draw_death_fadeout(dt):
    global death_fadeout_alpha
    global opening_trial_stage
    global opening_trial_timer
    global opening_trial_last_frame

    death_fadeout_alpha = max(0, death_fadeout_alpha - death_fadeout_speed * dt)
    # BLACK OVERLAY
    fade_surface = pygame.Surface((WIDTH, HEIGHT))
    fade_surface.fill(BLACK)
    fade_surface.set_alpha(255 - death_fadeout_alpha)
    screen.blit(fade_surface, (0, 0))
    # START VIDEO AFTER COMPLETE FADE OUT
    if death_fadeout_alpha <= 0:
        opening_trial_stage = "VIDEO_1"
        opening_trial_timer = 0
        opening_trial_last_frame = None
        opening_trial_audio_channel.stop()
        if opening_trial_audios[0] is not None:
            opening_trial_audio_channel.play(opening_trial_audios[0])

def draw_opening_trial(dt):
    global opening_trial_timer
    global opening_trial_stage
    global opening_trial_last_frame
    global opening_trial_ui_alpha
    global opening_trial_dialogue_active
    global dialogue_alpha
    global visible_characters
    global typewriter_timer
    global name_alpha
    global opening_trial_dialogue_index
    clip = opening_trial_clips[0]
    if opening_trial_timer < clip.duration:
        frame = clip.get_frame(opening_trial_timer)
        frame_surface = pygame.surfarray.make_surface(np.transpose(frame, (1, 0, 2)))
        frame_surface = pygame.transform.smoothscale(frame_surface,(WIDTH, HEIGHT))
        screen.blit(frame_surface, (0, 0))
        # SAVE THE LATEST FRAME
        opening_trial_last_frame = frame_surface.copy()
        opening_trial_timer += dt
    else:
        # DISPLAY THE LAST FRAME INSTEAD OF BLACK SCREEN
        if opening_trial_last_frame is not None:
            screen.blit(opening_trial_last_frame, (0, 0))
        opening_trial_audio_channel.stop()
        opening_trial_stage = "VIDEO_1_FINISHED"
        opening_trial_ui_alpha = 0
        dialogue_alpha = 0
        visible_characters = 0
        typewriter_timer = 0
        name_alpha = 0
        opening_trial_dialogue_index = 0

def draw_opening_trial_ui(dt):
    global opening_trial_ui_alpha
    global opening_trial_dialogue_active
    global dialogue_background_rect
    global name_panel_rect
    opening_trial_ui_alpha = min(255, opening_trial_ui_alpha + opening_trial_ui_fade_speed * dt)
    # Draw dialogue UI
    dialogue_background.set_alpha(int(opening_trial_ui_alpha))
    name_panel.set_alpha(int(opening_trial_ui_alpha))
    screen.blit(dialogue_background, dialogue_background_rect)
    screen.blit(name_panel, name_panel_rect)
    # Start dialogue only after UI is fully visible
    if opening_trial_ui_alpha >= 255:
        opening_trial_dialogue_active = True

def draw_opening_trial_ui_fadeout(dt):
    global dialogue_alpha
    dialogue_alpha = max(0, dialogue_alpha - opening_trial_ui_fade_speed * dt)

def draw_opening_trial_2(dt):
    global opening_trial_timer
    global opening_trial_stage
    global opening_trial_last_frame
    global dialogue_alpha
    global visible_characters
    global typewriter_timer
    global opening_trial_dialogue_index
    clip = opening_trial_clips[1]
    if opening_trial_timer < clip.duration:
        frame = clip.get_frame(opening_trial_timer)
        frame_surface = pygame.surfarray.make_surface(np.transpose(frame, (1, 0, 2)))
        frame_surface = pygame.transform.smoothscale(frame_surface, (WIDTH, HEIGHT))
        screen.blit(frame_surface, (0, 0))
        opening_trial_last_frame = frame_surface.copy()
        opening_trial_timer += dt
    else:
        if opening_trial_last_frame is not None:
            screen.blit(opening_trial_last_frame, (0, 0))
        opening_trial_audio_channel.stop()
        opening_trial_stage = "VIDEO_2_FINISHED"
        dialogue_alpha = 0
        visible_characters = 0
        typewriter_timer = 0
        opening_trial_dialogue_index = 0

def draw_opening_trial_3(dt):
    global opening_trial_timer
    global opening_trial_stage
    global opening_trial_last_frame
    global dialogue_alpha
    global visible_characters
    global typewriter_timer
    global opening_trial_dialogue_index
    clip = opening_trial_clips[2]
    if opening_trial_timer < clip.duration:
        frame = clip.get_frame(opening_trial_timer)
        frame_surface = pygame.surfarray.make_surface(np.transpose(frame, (1, 0, 2)))
        frame_surface = pygame.transform.smoothscale(frame_surface, (WIDTH, HEIGHT))
        screen.blit(frame_surface, (0, 0))
        opening_trial_last_frame = frame_surface.copy()
        opening_trial_timer += dt
    else:
        if opening_trial_last_frame is not None:
            screen.blit(opening_trial_last_frame, (0, 0))
        opening_trial_audio_channel.stop()
        opening_trial_stage = "VIDEO_3_FINISHED"
        dialogue_alpha = 0
        opening_trial_dialogue_index = 0
        visible_characters = 0
        typewriter_timer = 0

def draw_opening_trial_transition(dt):
    global opening_trial_stage
    global opening_trial_fade_alpha
    global opening_trial_wait_timer
    global class_trial_open_timer
    # FADE OUT TO BLACK
    if opening_trial_stage == "VIDEO_3_FADE_OUT":
        if opening_trial_last_frame is not None:
            screen.blit(opening_trial_last_frame, (0, 0))
        opening_trial_fade_alpha += opening_trial_fade_speed * dt
        opening_trial_fade_alpha = min(opening_trial_fade_alpha, 255)
        fade_surface = pygame.Surface((WIDTH, HEIGHT))
        fade_surface.fill(BLACK)
        fade_surface.set_alpha(int(opening_trial_fade_alpha))
        screen.blit(fade_surface, (0, 0))
        # START 1-SECOND WAIT
        if opening_trial_fade_alpha >= 255:
            opening_trial_wait_timer = 0
            class_trial_open_audio_channel.stop()
            opening_trial_stage = "VIDEO_3_WAIT"
    # WAIT BEFORE CLASS TRIAL OPEN
    elif opening_trial_stage == "VIDEO_3_WAIT":
        screen.fill(BLACK)
        opening_trial_wait_timer += dt
        if opening_trial_wait_timer >= opening_trial_wait_duration:
            class_trial_open_timer = 0
            if class_trial_open_audio is not None:
                class_trial_open_audio_channel.stop()
                class_trial_open_audio_channel.play(class_trial_open_audio)
            opening_trial_stage = "CLASS_TRIAL_OPEN"

def draw_class_trial_open(dt):
    global class_trial_open_timer
    global opening_trial_stage
    global class_trial_intro_timer
    global visible_characters
    global typewriter_timer
    global dialogue_alpha
    if class_trial_open_timer < class_trial_open_clip.duration:
        frame = class_trial_open_clip.get_frame(class_trial_open_timer)
        frame_surface = pygame.surfarray.make_surface(np.transpose(frame, (1, 0, 2)))
        frame_surface = pygame.transform.smoothscale(frame_surface, (WIDTH, HEIGHT))
        screen.blit(frame_surface, (0, 0))
        class_trial_open_timer += dt
    else:
        opening_trial_stage = "CLASS_TRIAL_INTRO"
        class_trial_intro_timer = 0
        # RESET DIALOGUE
        visible_characters = 0
        typewriter_timer = 0
        dialogue_alpha = 255

def reset_prolog():
    global prolog_stage
    global dialogue_index
    global rabbit_alpha
    global fade_alpha
    global visible_characters
    global typewriter_timer
    global dialogue_alpha
    global daily_life_stage
    global daily_life_index
    global daily_life_timer
    global flash_alpha
    global flash_triggered
    global hallway_index
    global tei_visible
    global yokoi_visible
    global hallway_transition_alpha
    global hallway_transition_active
    global hallway_fade_alpha
    global last_voice_key
    global tei_alpha
    global tei_fade_active
    global tei_dialogue_waiting
    global sprite_transition_timer
    global previous_sprite
    global current_transition_sprite
    global sprite_transition_active
    global elevator_index
    global fire_alarm_stopped
    global trial_menu_hovered_button
    # RESET PROLOG
    prolog_stage = "BLACK_DIALOGUE"
    dialogue_index = 0
    # RESET DIALOGUE ANIMATION
    visible_characters = 0
    typewriter_timer = 0
    dialogue_alpha = 0
    # RESET RABBIT ANIMATION
    rabbit_alpha = 0
    rabbit_image.set_alpha(255)
    # RESET BEDROOM FADE
    fade_alpha = 255
    bedroom_background.set_alpha(255)
    # RESET DAILY LIFE
    daily_life_stage = "FIRE_ALARM_WAIT"
    daily_life_index = 0
    daily_life_timer = 0
    elevator_index = 0
    fire_alarm_stopped = False
    flash_triggered = False
    fadeout_fire_alarm(3000)
    # RESET FLASH
    flash_alpha = 0
    flash_triggered = False
    # RESET HALLWAY
    hallway_index = 0
    tei_visible = False
    yokoi_visible = False
    hallway_transition_alpha = 0
    hallway_transition_active = False
    hallway_fade_alpha = 255
    tei_alpha = 0
    tei_fade_active = False
    tei_visible = False
    tei_dialogue_waiting = False
    # RESET VOICE TRACKING
    last_voice_key = None
    # STOP PREVIOUS AUDIO
    fadeout_fire_alarm(3000)
    stop_dialogue_voice()
    # RESET SPRITE CROSSFADE
    sprite_transition_timer = 0
    previous_sprite = None
    current_transition_sprite = None
    sprite_transition_active = False
    # RESET VOICE TRACKING
    global last_tei_voice_key
    last_tei_voice_key = None

def get_dialogue_length(text):
    if isinstance(text, str):
        return len(text)
    return sum(len(segment_text) for segment_text, color in text)

def draw_dialogue(text, dt, fade_mode="in", custom_name_image=None, text_only=False):
    global dialogue_alpha
    global visible_characters
    global typewriter_timer
    global name_alpha
    # DIALOGUE PANEL FADE
    if fade_mode == "in":
        dialogue_alpha = min(255, dialogue_alpha + dialogue_fade_speed * dt)
    elif fade_mode == "out":
        dialogue_alpha = max(0, dialogue_alpha - dialogue_fade_speed * dt)
    # DRAW DIALOGUE UI ONLY WHEN NOT TEXT-ONLY
    if not text_only:
        # DRAW DIALOGUE PANEL
        panel_surface = dialogue_panel.copy()
        panel_surface.set_alpha(int(dialogue_alpha))
        screen.blit(panel_surface, (0, 0))
        # DRAW NAME PANEL
        name_surface = name_panel.copy()
        name_surface.set_alpha(int(dialogue_alpha))
        screen.blit(name_surface, (0, 0))
        # CHARACTER NAME IMAGE
        if custom_name_image is not None:
            current_name_image = custom_name_image
        elif game_state == "PROLOG" and prolog_stage == "RABBIT_DIALOGUE":
            current_name_image = monomoko_name_image
        else:
            current_name_image = yokoi_name_image
        if game_state == "DAILY_LIFE" and daily_life_stage == "BDA_MONOLOGUE":
            current_name_image.set_alpha(255)
        else:
            current_name_image.set_alpha(int(dialogue_alpha))
        screen.blit(current_name_image, (0, 0))
    # CONVERT TEXT INTO COLORED CHARACTERS
    if isinstance(text, str):
        base_color = WHITE
        if ((game_state == "PROLOG" and prolog_stage in ["BLACK_DIALOGUE", "ROOM_DIALOGUE"]) or (game_state == "DAILY_LIFE" and daily_life_stage == "FIRE_ALARM")):
            base_color = BLUE
        colored_characters = [(char, base_color) for char in text]
    else:
        colored_characters = []
        for segment_text, segment_color in text:
            for char in segment_text:
                colored_characters.append((char, segment_color))
    # TYPEWRITER
    if dialogue_alpha >= 255 and visible_characters < len(colored_characters):
        typewriter_timer += dt
        character_interval = 1 / typewriter_speed
        while typewriter_timer >= character_interval:
            visible_characters = min(visible_characters + 1, len(colored_characters))
            typewriter_timer -= character_interval
    # DIALOGUE TEXT POSITION
    if text_only:
        text_x = 165
        text_y = 570
        line_spacing = 38
        max_width = 900
    else:
        text_x = 200
        text_y = 542
        line_spacing = 38
        max_width = 945
    # DISPLAY TEXT
    current_x = text_x
    visible_text = colored_characters[:visible_characters]
    i = 0
    while i < len(visible_text):
        char, color = visible_text[i]
        # CHECK WORD WIDTH BEFORE DRAWING
        if char != " ":
            word_width = 0
            j = i
            while j < len(colored_characters):
                next_char = colored_characters[j][0]
                if next_char == " ":
                    break
                word_width += dialogue_font.size(next_char)[0]
                j += 1
            # MOVE ENTIRE WORD TO NEXT LINE
            if current_x + word_width > text_x + max_width:
                current_x = text_x
                text_y += line_spacing
        # DRAW CHARACTER
        cache_key = (char, color)
        if cache_key not in dialogue_character_cache:
            rendered_char = dialogue_font.render(char, True, color)
            char_width = dialogue_font.size(char)[0]
            dialogue_character_cache[cache_key] = (rendered_char, char_width)
        rendered_char, char_width = dialogue_character_cache[cache_key]
        rendered_char.set_alpha(int(dialogue_alpha))
        screen.blit(rendered_char, (current_x, text_y))
        current_x += char_width
        i += 1

def start_rabbit_fade_in():
    global prolog_stage
    global rabbit_alpha
    prolog_stage = "RABBIT_FADE_IN"
    rabbit_alpha = 0
def start_rabbit_fade_out():
    global prolog_stage
    prolog_stage = "RABBIT_FADE_OUT"
def start_room_fade_in():
    global prolog_stage
    global fade_alpha
    prolog_stage = "ROOM_FADE_IN"
    fade_alpha = 255

def advance_prolog():
    global dialogue_index
    global prolog_stage
    global game_state
    global daily_life_stage
    global daily_life_index
    global visible_characters
    global typewriter_timer
    global dialogue_alpha
    if prolog_stage == "BLACK_DIALOGUE":
        dialogue_index += 1
        if dialogue_index >= len(black_dialogues):
            dialogue_index = 0
            start_rabbit_fade_in()
    elif prolog_stage == "RABBIT_DIALOGUE":
        dialogue_index += 1
        if dialogue_index >= len(rabbit_dialogues):
            dialogue_index = 0
            start_rabbit_fade_out()
    elif prolog_stage == "ROOM_DIALOGUE":
        dialogue_index += 1
        if dialogue_index >= len(room_dialogues):
            dialogue_index = 0
            game_state = "DAILY_LIFE"
            daily_life_stage = "FIRE_ALARM_WAIT"
            daily_life_index = 0
            daily_life_timer = 0
            visible_characters = 0
            typewriter_timer = 0
            dialogue_alpha = 0
            start_fire_alarm()

def update_bgm():
    if game_state in ["MENU", "OPTION", "LOAD"]:
        if not pygame.mixer.music.get_busy():
            pygame.mixer.music.play(-1)
    else:
        if pygame.mixer.music.get_busy():
            pygame.mixer.music.stop()
def is_dialogue_advance_input(event):
    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
        return True
    if event.type == pygame.KEYDOWN:
        if event.key in [pygame.K_SPACE, pygame.K_RETURN, pygame.K_RIGHT]:
            return True
    return False

last_voice_key = None
def update_dialogue_voice():
    global last_voice_key
    if game_state != "PROLOG":
        last_voice_key = None
        return
    if prolog_stage not in ["BLACK_DIALOGUE", "RABBIT_DIALOGUE", "ROOM_DIALOGUE"]:
        last_voice_key = None
        return
    voice_key = (prolog_stage, dialogue_index)
    if voice_key != last_voice_key:
        voice = monomoko_prolog_voicemap.get(voice_key)
        if voice is not None:
            voice.stop()
            voice.play()
        last_voice_key = voice_key

def stop_dialogue_voice():
    monomoko_v1.stop()
    monomoko_v2.stop()
    monomoko_v3.stop() 
    monomoko_v4.stop()
    monomoko_v5.stop()
    monomoko_v6.stop()

last_tei_voice_key = None
def update_tei_voice():
    global last_tei_voice_key
    if game_state != "DAILY_LIFE":
        last_tei_voice_key = None
        return
    if daily_life_stage not in ["HALLWAY", "ELEVATOR"]:
        last_tei_voice_key = None
        return
    if daily_life_stage == "HALLWAY":
        voice_key = ("HALLWAY", hallway_index)
    else:
        voice_key = ("ELEVATOR", elevator_index)
    if voice_key == last_tei_voice_key:
        return
    last_tei_voice_key = voice_key
    voice = tei_voice_map.get(voice_key)
    if voice is not None:
        print("PLAYING TEI VOICE:", voice_key)
        voice.play()
    else:
        if voice_key[0] in ["HALLWAY", "ELEVATOR"]:
            print("NO VOICE FOR:", voice_key)

last_yokoi_voice_key = None
def update_yokoi_voice():
    global last_yokoi_voice_key
    if game_state != "DAILY_LIFE":
        last_yokoi_voice_key = None
        return
    if daily_life_stage not in ["HALLWAY", "ELEVATOR"]:
        last_yokoi_voice_key = None
        return
    if daily_life_stage == "HALLWAY":
        voice_key = ("HALLWAY", hallway_index)
    else:
        voice_key = ("ELEVATOR", elevator_index)
    if voice_key == last_yokoi_voice_key:
        return
    last_yokoi_voice_key = voice_key
    voice = yokoi_voice_map.get(voice_key)
    if voice is not None:
        print("PLAYING YOKOI VOICE:", voice_key)
        voice.play()
    else:
        if voice_key[0] in ["HALLWAY", "ELEVATOR"]:
            print("NO VOICE FOR:", voice_key)

last_monomoko_announcement_key = None
def update_monomoko_announcement_voice():
    global last_monomoko_announcement_key
    if game_state != "DAILY_LIFE":
        last_monomoko_announcement_key = None
        return
    if daily_life_stage != "BDA_MONOLOGUE":
        last_monomoko_announcement_key = None
        return
    voice_key = ("BDA_MONOLOGUE", bda_monologue_index)
    # Prevent the same voice from playing repeatedly
    if voice_key == last_monomoko_announcement_key:
        return
    last_monomoko_announcement_key = voice_key
    voice = monomoko_announcement_voice_map.get(voice_key)
    if voice is not None:
        monomoko_a1.stop()
        monomoko_a2.stop()
        voice.play()

def stop_daily_life_voice():
    for voice in tei_voice_map.values():
        if voice is not None:
            voice.stop()
    for voice in yokoi_voice_map.values():
        if voice is not None:
            voice.stop()
    for voice in monomoko_announcement_voice_map.values():
        if voice is not None:
            voice.stop()

def start_fire_alarm():
    if not pygame.mixer.Channel(2).get_busy():
        pygame.mixer.Channel(2).play(fire_alarm, loops=-1)
def fadeout_fire_alarm(duration=3000):
    fire_alarm_channel.fadeout(duration)

def start_flash():
    global flash_alpha, flash_triggered
    if not flash_triggered:
        flash_alpha = 255
        flash_triggered = True
        flash_sound.play()

def play_footsteps():
    footsteps_sound.stop()
    footsteps_sound.play()

def prepare_sprite(sprite):
    return pygame.transform.smoothscale(sprite, (WIDTH, HEIGHT))
# PREPARE TEI SPRITES
tei_sprite = prepare_sprite(tei_sprite)
tei_distressed_sprite = prepare_sprite(tei_distressed_sprite)
tei_stressed_sprite = prepare_sprite(tei_stressed_sprite)
# PREPARE YOKOI SPRITES
yokoi_sprite = prepare_sprite(yokoi_sprite)
yokoi_explain_sprite = prepare_sprite(yokoi_explain_sprite)
yokoi_agree_sprite = prepare_sprite(yokoi_agree_sprite)

def get_hallway_sprite(index):
    if index == 3:
        return tei_sprite
    elif index == 4:
        return yokoi_sprite
    elif index == 5:
        return tei_sprite
    elif index == 6:
        return tei_distressed_sprite
    elif index == 7:
        return yokoi_explain_sprite
    elif index in [8, 9]:
        return tei_stressed_sprite
    elif index == 10:
        return yokoi_agree_sprite
    return None

def start_elevator_transition():
    global daily_life_stage
    global elevator_transition_alpha
    global elevator_black_timer
    daily_life_stage = "ELEVATOR_FADE_OUT"
    elevator_transition_alpha = 0
    elevator_black_timer = 0

def update_elevator_dialogue_fade(dt):
    global elevator_dialogue_alpha
    global elevator_dialogue_fade_active
    if elevator_dialogue_fade_active:
        elevator_dialogue_alpha += (255 / elevator_dialogue_fade_duration) * dt
        if elevator_dialogue_alpha >= 255:
            elevator_dialogue_alpha = 255
            elevator_dialogue_fade_active = False

def draw_trial_text(dt):
    global trial_text_offset_top
    global trial_text_offset_bottom
    text = "CLASS TRIAL"
    font = pygame.font.SysFont("impact", 35, bold=True)
    text_surface = font.render(text, True, WHITE)
    text_width = text_surface.get_width()
    text_height = text_surface.get_height()
    spacing = 40
    total_width = text_width + spacing
    # UPDATE POSITION
    trial_text_offset_top += trial_text_speed * dt
    trial_text_offset_bottom -= trial_text_speed * dt
    # RESET POSITION WHEN OUT OF SCREEN
    if trial_text_offset_top >= total_width:
        trial_text_offset_top -= total_width
    if trial_text_offset_bottom <= -total_width:
        trial_text_offset_bottom += total_width
    # TOP ROW: RIGHT
    x = trial_text_offset_top - total_width
    while x < WIDTH:
        screen.blit(text_surface, (x, 30))
        x += total_width
    # BOTTOM ROW: LEFT
    x = trial_text_offset_bottom
    while x < WIDTH:
        screen.blit(text_surface, (x, HEIGHT - text_height - 30))
        x += total_width

def draw_class_trial_intro(dt):
    global class_trial_intro_timer
    global class_trial_camera_timer
    # ==================================
    # MONOMOKO DIALOGUES (INDEX 0 AND 1)
    # ==================================
    if class_trial_dialogue_index <= 1:
        class_trial_intro_timer = min(class_trial_intro_timer + dt, class_trial_intro_duration)
        progress = class_trial_intro_timer / class_trial_intro_duration
        progress = 1 - (1 - progress) ** 3
        zoom = (class_trial_zoom_start + (class_trial_zoom_end - class_trial_zoom_start) * progress)
        background = trial_background_1
        character = trial_monomoko
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        focus_x = scaled_width * 0.50
        focus_y = scaled_height * 0.36
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background, (0, 0), pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
        # BACKGROUND FADE IN
        fade_progress = min(class_trial_intro_timer / class_trial_background_fade_duration, 1.0)
        black_surface = pygame.Surface((WIDTH, HEIGHT))
        black_surface.fill(BLACK)
        black_surface.set_alpha(int(255 * (1 - fade_progress)))
        screen.blit(black_surface, (0, 0))
    # ==================================
    # SOU DIALOGUE (INDEX 2)
    # ==================================
    elif class_trial_dialogue_index == 2:
        class_trial_camera_timer += dt
        progress = min(class_trial_camera_timer / class_trial_sou_zoom_duration, 1.0)
        # SMOOTH ZOOM OUT
        zoom = (class_trial_new_zoom_start + (class_trial_new_zoom_end - class_trial_new_zoom_start) * progress)
        background = trial_background_2
        character = sou_trial
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        # FOCUS ON SOU'S FACE
        focus_x = scaled_width * 0.50
        focus_y = scaled_height * 0.34
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background, (0, 0), pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # ATSUSHI DIALOGUE (INDEX 3)
    # ==================================
    elif class_trial_dialogue_index == 3:
        class_trial_camera_timer += dt
        progress = min(class_trial_camera_timer / class_trial_tei_pan_duration, 1.0)
        # SMOOTH CAMERA MOVEMENT
        progress = 1 - (1 - progress) ** 3
        zoom = class_trial_tei_zoom
        background = trial_background_2
        character = atsushi_trial
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        # MOVE CAMERA FROM SOU TOWARDS TEI
        sou_focus = 0.525
        tei_focus = 0.28
        current_focus = (sou_focus + (tei_focus - sou_focus) * progress)
        focus_x = scaled_width * current_focus
        focus_y = scaled_height * 0.40
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background,(0, 0), pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # DENDEN DIALOGUE (INDEX 4)
    # ==================================
    elif class_trial_dialogue_index == 4:
        # INSTANT CAMERA CUT TO DENDEN
        zoom = class_trial_denden_zoom
        background = trial_background_3
        character = misao_trial
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        # FOCUS ON DENDEN
        focus_x = scaled_width * class_trial_denden_focus
        focus_y = scaled_height * 0.40
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background,(0, 0), pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # HIROSE DIALOGUE (INDEX 5)
    # ==================================
    elif class_trial_dialogue_index == 5:
        class_trial_camera_timer += dt
        progress = min(class_trial_camera_timer / class_trial_hirose_pan_duration, 1.0)
        # SMOOTH CAMERA MOVEMENT
        progress = 1 - (1 - progress) ** 3
        zoom = class_trial_hirose_zoom
        background = trial_background_3
        character = shingo_trial
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        # PAN FROM DENDEN TO HIROSE
        current_focus = (class_trial_denden_focus + (class_trial_hirose_focus - class_trial_denden_focus) * progress)
        focus_x = scaled_width * current_focus
        focus_y = scaled_height * 0.40
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background, (0, 0), pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # NINOMIYA DIALOGUE (INDEX 6)
    # ==================================
    elif class_trial_dialogue_index == 6:
        class_trial_camera_timer += dt
        # ZOOM PROGRESS
        progress = min(class_trial_camera_timer / class_trial_ninomiya_zoom_duration, 1.0)
        # SMOOTH ZOOM IN
        zoom = (class_trial_ninomiya_zoom_start + (class_trial_ninomiya_zoom_end - class_trial_ninomiya_zoom_start) * progress)
        background = trial_background_4
        character = youhei_trial
        # SCALE BACKGROUND
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        # FOCUS ON NINOMIYA
        focus_x = scaled_width * class_trial_ninomiya_focus_x
        focus_y = scaled_height * class_trial_ninomiya_focus_y
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background, (0, 0), pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
        # ==================================
    # MONOMOKO PROCESS EXPLANATION (INDEX 7 AND 8)
    # ==================================
    elif class_trial_dialogue_index in [7, 8]:
        # ONLY ADVANCE CAMERA TIMER DURING FIRST DIALOGUE
        if class_trial_dialogue_index == 7:
            class_trial_camera_timer += dt
            progress = min(class_trial_camera_timer / class_trial_process_zoom_duration, 1.0)
            # SMOOTH ZOOM OUT
            progress = 1 - (1 - progress) ** 3
        else:
            # KEEP THE FINAL CAMERA FRAME FOR INDEX 8
            progress = 1.0
        zoom = (class_trial_process_zoom_start + (class_trial_process_zoom_end - class_trial_process_zoom_start) * progress)
        background = trial_background_1
        character = trial_monomoko
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        # FOCUS ON MONOMOKO
        focus_x = scaled_width * 0.50
        focus_y = scaled_height * 0.36
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background, (0, 0), pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # MAEKAWA DIALOGUE (INDEX 9)
    # ==================================
    elif class_trial_dialogue_index == 9:
        class_trial_camera_timer += dt
        # PAN PROGRESS
        progress = min(class_trial_camera_timer / class_trial_maekawa_pan_duration, 1.0)
        # SMOOTH CAMERA MOVEMENT
        progress = 1 - (1 - progress) ** 3
        zoom = class_trial_maekawa_zoom
        background = trial_background_5
        character = azusa_trial
        # SCALE BACKGROUND
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background,(scaled_width, scaled_height))
        # MOVE CAMERA TO MAEKAWA
        current_focus = 0.44 + (0.50 - 0.44) * progress
        focus_x = scaled_width * current_focus
        focus_y = scaled_height * 0.40
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background,(0, 0),pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # MONOMOKO DIALOGUE (INDEX 10)
    # ==================================
    elif class_trial_dialogue_index == 10:
        class_trial_camera_timer += dt
        # ZOOM PROGRESS
        progress = min(class_trial_camera_timer / class_trial_monomoko_zoom_duration,1.0)
        # SMOOTH ZOOM IN
        progress = 1 - (1 - progress) ** 3
        zoom = (class_trial_monomoko_zoom_start + (class_trial_monomoko_zoom_end - class_trial_monomoko_zoom_start) * progress)
        background = trial_background_1
        character = trial_monomoko
        # SCALE BACKGROUND
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        # CAMERA FOCUS
        focus_x = scaled_width * 0.50
        focus_y = scaled_height * 0.36
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background,(0, 0),pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # AZUSA DIALOGUE (INDEX 11)
    # ==================================
    elif class_trial_dialogue_index == 11:
        class_trial_camera_timer += dt
        progress = min(class_trial_camera_timer / 5.0, 1.0)
        zoom = 1.30
        background = trial_background_6
        character = azusa_trial
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        focus_x = scaled_width * 0.50
        # CAMERA MOVES UPWARD
        current_focus_y = 0.60 + (0.40 - 0.60) * progress
        focus_y = scaled_height * current_focus_y
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background, (0, 0), pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # OSAMU DIALOGUE (INDEX 12)
    # ==================================
    elif class_trial_dialogue_index == 12:
        class_trial_camera_timer += dt
        progress = min(class_trial_camera_timer / 5.0, 1.0)
        zoom = 1.25
        background = trial_background_7
        character = osamu_trial
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        # CAMERA MOVES FROM RIGHT TO LEFT
        current_focus_x = 0.60 + (0.50 - 0.60) * progress
        focus_x = scaled_width * current_focus_x
        focus_y = scaled_height * 0.35
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background, (0, 0), pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # RUKA DIALOGUE (INDEX 13)
    # ==================================
    elif class_trial_dialogue_index == 13:
        class_trial_camera_timer += dt
        progress = min(class_trial_camera_timer / 5.0, 1.0)
        zoom = 1.65 + (1.30 - 1.65) * progress
        background = trial_background_8
        character = ruka_trial
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        # FOCUS ON YOKOI
        focus_x = scaled_width * 0.50
        focus_y = scaled_height * 0.35
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background, (0, 0), pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # RUKA DIALOGUE (INDEX 14)
    # ==================================
    elif class_trial_dialogue_index == 14:
        class_trial_camera_timer += dt
        progress = min(class_trial_camera_timer / 5.0, 1.0)
        zoom = 1.25
        background = trial_background_8
        character = ruka_trial
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        # CAMERA MOVES FROM LEFT TO RIGHT
        current_focus_x = 0.40 + (0.50 - 0.40) * progress
        focus_x = scaled_width * current_focus_x
        focus_y = scaled_height * 0.35
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background, (0, 0), pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # MISAO DIALOGUE (INDEX 15)
    # ==================================
    elif class_trial_dialogue_index == 15:
        class_trial_camera_timer += dt
        progress = min(class_trial_camera_timer / 5.0, 1.0)
        zoom = 1.0 + (1.45 - 1.0) * progress
        background = trial_background_9
        character = misao_trial
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        # FOCUS ON DENDEN
        focus_x = scaled_width * 0.50
        focus_y = scaled_height * 0.40
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background, (0, 0), pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # AZUSA DIALOGUE (INDEX 16)
    # ==================================
    elif class_trial_dialogue_index == 16:
        class_trial_camera_timer += dt
        progress = min(class_trial_camera_timer / 5.0, 1.0)
        zoom = 1.30
        background = trial_background_10
        character = azusa_trial
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        # CAMERA MOVES FROM RIGHT TO LEFT
        current_focus_x = 0.60 + (0.50 - 0.60) * progress
        focus_x = scaled_width * current_focus_x
        focus_y = scaled_height * 0.3
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background, (0, 0), pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # MISAO DIALOGUE (INDEX 17)
    # ==================================
    elif class_trial_dialogue_index == 17:
        class_trial_camera_timer += dt
        progress = min(class_trial_camera_timer / 5.0, 1.0)
        zoom = 1.65 + (1.30 - 1.65) * progress
        background = trial_background_11
        character = misao_trial
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        # FOCUS ON DENDEN
        focus_x = scaled_width * 0.50
        focus_y = scaled_height * 0.35
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background, (0, 0), pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # AZUSA DIALOGUE (INDEX 18)
    # ==================================
    elif class_trial_dialogue_index == 18:
        class_trial_camera_timer += dt
        progress = min(class_trial_camera_timer / 0.5, 1.0)
        # FAST CAMERA MOVEMENT
        progress = 1 - (1 - progress) ** 3
        zoom = 1.15 + (1.40 - 1.15) * progress
        background = trial_background_12
        character = azusa_trial
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background,(scaled_width, scaled_height))
        # FOCUS ON AZUSA
        focus_x = scaled_width * 0.50
        focus_y = scaled_height * 0.35
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background, (0, 0), pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # ATSUSHI DIALOGUE (INDEX 19)
    # ==================================
    elif class_trial_dialogue_index == 19:
        class_trial_camera_timer += dt
        progress = min(class_trial_camera_timer / 1.0, 1.0)
        progress = 1 - (1 - progress) ** 3
        zoom = 1.50
        background = trial_background_13
        character = atsushi_trial
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        # CAMERA MOVES FROM LEFT TO RIGHT, FOCUSING ON TEI
        current_focus_x = 0.40 + (0.25 - 0.40) * progress
        focus_x = scaled_width * current_focus_x
        focus_y = scaled_height * 0.35
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background, (0, 0), pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # ATSUSHI DIALOGUE (INDEX 20)
    # ==================================
    elif class_trial_dialogue_index == 20:
        zoom = 1.50
        background = trial_background_13
        character = atsushi_trial
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        # KEEP THE FINAL CAMERA POSITION FROM INDEX 19
        focus_x = scaled_width * 0.25
        focus_y = scaled_height * 0.35
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background, (0, 0), pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # SOU DIALOGUE (INDEX 21)
    # ==================================
    elif class_trial_dialogue_index == 21:
        class_trial_camera_timer += dt
        progress = min(class_trial_camera_timer / 1.0, 1.0)
        zoom = 1.50
        background = trial_background_13
        character = sou_trial
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        # START FROM EXACT INDEX 20 CAMERA POSITION
        current_focus_x = (1 / 3) + (0.65 - (1 / 3)) * progress
        current_focus_y = 0.35 + (0.42 - 0.35) * progress
        focus_x = scaled_width * current_focus_x
        focus_y = scaled_height * current_focus_y
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background, (0, 0), pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # YOKOI DIALOGUE (INDEX 22)
    # ==================================
    elif class_trial_dialogue_index == 22:
        background = trial_background_14
        character = ruka_trial
        screen.blit(background, (0, 0))
    # ==================================
    # ISODA DIALOGUE (INDEX 23)
    # ==================================
    elif class_trial_dialogue_index == 23:
        class_trial_camera_timer += dt
        # ZOOM PROGRESS
        progress = min(class_trial_camera_timer / class_trial_isoda_zoom_duration,1.0)
        # SMOOTH ZOOM IN
        progress = 1 - (1 - progress) ** 3
        zoom = (class_trial_isoda_zoom_start + (class_trial_isoda_zoom_end - class_trial_isoda_zoom_start) * progress)
        background = trial_background_15
        character = mion_trial
        # SCALE BACKGROUND
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        # CAMERA FOCUS
        focus_x = scaled_width * 0.50
        focus_y = scaled_height * 0.36
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background,(0, 0),pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # YOKOI DIALOGUE (INDEX 24)
    # ==================================
    elif class_trial_dialogue_index == 24:
        class_trial_camera_timer += dt
        progress = min(class_trial_camera_timer / 5.0, 1.0)
        zoom = 1.30
        background = trial_background_16
        character = ruka_trial
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        focus_x = scaled_width * 0.50
        # CAMERA MOVES UPWARD
        current_focus_y = 0.60 + (0.40 - 0.60) * progress
        focus_y = scaled_height * current_focus_y
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background, (0, 0), pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # YOKOI DIALOGUE (INDEX 25)
    # ==================================
    elif class_trial_dialogue_index == 25:
        class_trial_camera_timer += dt
        progress = min(class_trial_camera_timer / 5.0, 1.0)
        zoom = 1.25
        background = trial_background_16
        character = ruka_trial
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        # CAMERA MOVES FROM RIGHT TO LEFT
        current_focus_x = 0.60 + (0.50 - 0.60) * progress
        focus_x = scaled_width * current_focus_x
        focus_y = scaled_height * 0.35
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background, (0, 0), pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # HIROSE DIALOGUE (INDEX 26)
    # ==================================
    elif class_trial_dialogue_index == 26:
        class_trial_camera_timer += dt
        progress = min(class_trial_camera_timer / 5.0, 1.0)
        zoom = 1.45 + (1.20 - 1.45) * progress
        background = trial_background_17
        character = shingo_trial
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        # FOCUS ON YOKOI
        focus_x = scaled_width * 0.50
        focus_y = scaled_height * 0.35
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background, (0, 0), pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # YOKOI DIALOGUE (INDEX 27)
    # ==================================
    elif class_trial_dialogue_index == 27:
        class_trial_camera_timer += dt
        progress = min(class_trial_camera_timer / 5.0, 1.0)
        zoom = 1.0 + (1.45 - 1.0) * progress
        background = trial_background_18
        character = ruka_trial
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        # FOCUS ON CHARACTER
        focus_x = scaled_width * 0.50
        focus_y = scaled_height * 0.40
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background, (0, 0), pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # YAITABASHI DIALOGUE (INDEX 28)
    # ==================================
    elif class_trial_dialogue_index == 28:
        class_trial_camera_timer += dt
        # ZOOM PROGRESS
        progress = min(class_trial_camera_timer / class_trial_isoda_zoom_duration,1.0)
        # SMOOTH ZOOM IN
        progress = 1 - (1 - progress) ** 3
        zoom = (class_trial_isoda_zoom_start + (class_trial_isoda_zoom_end - class_trial_isoda_zoom_start) * progress)
        background = trial_background_19
        character = sou_trial
        # SCALE BACKGROUND
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        # CAMERA FOCUS
        focus_x = scaled_width * 0.50
        focus_y = scaled_height * 0.45
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background,(0, 0),pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # YOKOI DIALOGUE (INDEX 29)
    # ==================================
    elif class_trial_dialogue_index == 29:
        class_trial_camera_timer += dt
        progress = min(class_trial_camera_timer / 5.0, 1.0)
        zoom = 1.30
        background = trial_background_20
        character = ruka_trial
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        focus_x = scaled_width * 0.50
        # CAMERA MOVES UPWARD
        current_focus_y = 0.60 + (0.40 - 0.60) * progress
        focus_y = scaled_height * current_focus_y
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background, (0, 0), pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # YAITABASHI DIALOGUE (INDEX 30)
    # ==================================
    elif class_trial_dialogue_index == 30:
        class_trial_camera_timer += dt
        progress = min(class_trial_camera_timer / 5.0, 1.0)
        zoom = 1.25
        background = trial_background_21
        character = sou_trial
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        # CAMERA MOVES FROM RIGHT TO LEFT
        current_focus_x = 0.60 + (0.50 - 0.60) * progress
        focus_x = scaled_width * current_focus_x
        focus_y = scaled_height * 0.45
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background, (0, 0), pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # YAITABASHI (INDEX 31)
    # ==================================
    elif class_trial_dialogue_index == 31:
        class_trial_camera_timer += dt
        progress = min(class_trial_camera_timer / 5.0, 1.0)
        zoom = 1.65 + (1.30 - 1.65) * progress
        background = trial_background_22
        character = sou_trial
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        # FOCUS ON CHARACTER
        focus_x = scaled_width * 0.50
        focus_y = scaled_height * 0.45
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background, (0, 0), pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # YOKOI DIALOGUE (INDEX 32)
    # ==================================
    elif class_trial_dialogue_index == 32:
        class_trial_camera_timer += dt
        progress = min(class_trial_camera_timer / 5.0, 1.0)
        zoom = 1.0 + (1.45 - 1.0) * progress
        background = trial_background_23
        character = ruka_trial
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        # FOCUS ON CHARACTER
        focus_x = scaled_width * 0.50
        focus_y = scaled_height * 0.40
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background, (0, 0), pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
        # ==================================
    # YAITABASHI (INDEX 33)
    # ==================================
    elif class_trial_dialogue_index == 33:
        class_trial_camera_timer += dt
        # ZOOM PROGRESS
        progress = min(class_trial_camera_timer / class_trial_isoda_zoom_duration,1.0)
        # SMOOTH ZOOM IN
        progress = 1 - (1 - progress) ** 3
        zoom = (class_trial_isoda_zoom_start + (class_trial_isoda_zoom_end - class_trial_isoda_zoom_start) * progress)
        background = trial_background_24
        character = sou_trial
        # SCALE BACKGROUND
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        # CAMERA FOCUS
        focus_x = scaled_width * 0.50
        focus_y = scaled_height * 0.45
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background,(0, 0),pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # MAEKAWA DIALOGUE (INDEX 34)
    # ==================================
    elif class_trial_dialogue_index == 34:
        class_trial_camera_timer += dt
        progress = min(class_trial_camera_timer / 5.0, 1.0)
        zoom = 1.30
        background = trial_background_25
        character = azusa_trial
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        focus_x = scaled_width * 0.50
        # CAMERA MOVES UPWARD
        current_focus_y = 0.60 + (0.40 - 0.60) * progress
        focus_y = scaled_height * current_focus_y
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background, (0, 0), pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # TEI DIALOGUE (INDEX 35)
    # ==================================
    elif class_trial_dialogue_index == 35:
        class_trial_camera_timer += dt
        progress = min(class_trial_camera_timer / 5.0, 1.0)
        zoom = 1.25
        background = trial_background_26
        character = atsushi_trial
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        # CAMERA MOVES FROM RIGHT TO LEFT
        current_focus_x = 0.60 + (0.50 - 0.60) * progress
        focus_x = scaled_width * current_focus_x
        focus_y = scaled_height * 0.35
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background, (0, 0), pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # YOKOI DIALOGUE (INDEX 36)
    # ==================================
    elif class_trial_dialogue_index == 36:
        class_trial_camera_timer += dt
        progress = min(class_trial_camera_timer / 5.0, 1.0)
        zoom = 1.65 + (1.30 - 1.65) * progress
        background = trial_background_27
        character = ruka_trial
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        # FOCUS ON YOKOI
        focus_x = scaled_width * 0.50
        focus_y = scaled_height * 0.35
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background, (0, 0), pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # YOKOI DIALOGUE (INDEX 37)
    # ==================================
    elif class_trial_dialogue_index == 37:
        class_trial_camera_timer += dt
        progress = min(class_trial_camera_timer / 5.0, 1.0)
        zoom = 1.0 + (1.45 - 1.0) * progress
        background = trial_background_28
        character = ruka_trial
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        # FOCUS ON CHARACTER
        focus_x = scaled_width * 0.50
        focus_y = scaled_height * 0.40
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background, (0, 0), pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # YOKOI DIALOGUE (INDEX 38)
    # ==================================
    elif class_trial_dialogue_index == 38:
        class_trial_camera_timer += dt
        progress = min(class_trial_camera_timer / 4.0, 1.0)
        # SMOOTH ZOOM IN
        progress = 1 - (1 - progress) ** 3
        zoom = 1.0 + (1.35 - 1.0) * progress
        background = trial_background_29
        character = ruka_trial
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background,(scaled_width, scaled_height))
        focus_x = scaled_width * 0.50
        focus_y = scaled_height * 0.40
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background,(0, 0), pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # YOKOI DIALOGUE (INDEX 39)
    # ==================================
    elif class_trial_dialogue_index == 39:
        background = trial_background_39
        character = ruka_trial
        screen.blit(background, (0, 0))
    # ==================================
    # DENDEN DIALOGUE (INDEX 40)
    # ==================================
    elif class_trial_dialogue_index == 40:
        class_trial_camera_timer += dt
        # ZOOM PROGRESS
        progress = min(class_trial_camera_timer / class_trial_isoda_zoom_duration,1.0)
        # SMOOTH ZOOM IN
        progress = 1 - (1 - progress) ** 3
        zoom = (class_trial_isoda_zoom_start + (class_trial_isoda_zoom_end - class_trial_isoda_zoom_start) * progress)
        background = trial_background_40
        character = misao_trial
        # SCALE BACKGROUND
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        # CAMERA FOCUS
        focus_x = scaled_width * 0.50
        focus_y = scaled_height * 0.36
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background,(0, 0),pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # TEI DIALOGUE (INDEX 41)
    # ==================================
    elif class_trial_dialogue_index == 41:
        class_trial_camera_timer += dt
        progress = min(class_trial_camera_timer / 5.0, 1.0)
        zoom = 1.30
        background = trial_background_41
        character = atsushi_trial
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        focus_x = scaled_width * 0.50
        # CAMERA MOVES UPWARD
        current_focus_y = 0.60 + (0.40 - 0.60) * progress
        focus_y = scaled_height * current_focus_y
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background, (0, 0), pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # SHISHIKURA DIALOGUE (INDEX 42)
    # ==================================
    elif class_trial_dialogue_index == 42:
        class_trial_camera_timer += dt
        progress = min(class_trial_camera_timer / 5.0, 1.0)
        zoom = 1.25
        background = trial_background_42
        character = osamu_trial
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        # CAMERA MOVES FROM RIGHT TO LEFT
        current_focus_x = 0.60 + (0.50 - 0.60) * progress
        focus_x = scaled_width * current_focus_x
        focus_y = scaled_height * 0.35
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background, (0, 0), pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # SHISHIKURA DIALOGUE (INDEX 43)
    # ==================================
    elif class_trial_dialogue_index == 43:
        class_trial_camera_timer += dt
        progress = min(class_trial_camera_timer / 5.0, 1.0)
        zoom = 1.45 + (1.20 - 1.45) * progress
        background = trial_background_42
        character = osamu_trial
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        # FOCUS ON YOKOI
        focus_x = scaled_width * 0.50
        focus_y = scaled_height * 0.35
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background, (0, 0), pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # SHISHIKURA DIALOGUE (INDEX 44)
    # ==================================
    elif class_trial_dialogue_index == 44:
        class_trial_camera_timer += dt
        progress = min(class_trial_camera_timer / 5.0, 1.0)
        zoom = 1.0 + (1.45 - 1.0) * progress
        background = trial_background_44
        character = osamu_trial
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        # FOCUS ON CHARACTER
        focus_x = scaled_width * 0.50
        focus_y = scaled_height * 0.40
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background, (0, 0), pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # MAEKAWA DIALOGUE (INDEX 45)
    # ==================================
    elif class_trial_dialogue_index == 45:
        class_trial_camera_timer += dt
        # ZOOM PROGRESS
        progress = min(class_trial_camera_timer / class_trial_isoda_zoom_duration,1.0)
        # SMOOTH ZOOM IN
        progress = 1 - (1 - progress) ** 3
        zoom = (class_trial_isoda_zoom_start + (class_trial_isoda_zoom_end - class_trial_isoda_zoom_start) * progress)
        background = trial_background_45
        character = azusa_trial
        # SCALE BACKGROUND
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        # CAMERA FOCUS
        focus_x = scaled_width * 0.50
        focus_y = scaled_height * 0.36
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background,(0, 0),pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # SHISHIKURA DIALOGUE (INDEX 46)
    # ==================================
    elif class_trial_dialogue_index == 46:
        class_trial_camera_timer += dt
        progress = min(class_trial_camera_timer / 5.0, 1.0)
        zoom = 1.30
        background = trial_background_46
        character = osamu_trial
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        focus_x = scaled_width * 0.50
        # CAMERA MOVES UPWARD
        current_focus_y = 0.60 + (0.40 - 0.60) * progress
        focus_y = scaled_height * current_focus_y
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background, (0, 0), pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # YAITABASHI (INDEX 47)
    # ==================================
    elif class_trial_dialogue_index == 47:
        class_trial_camera_timer += dt
        progress = min(class_trial_camera_timer / 5.0, 1.0)
        zoom = 1.25
        background = trial_background_47
        character = sou_trial
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        # CAMERA MOVES FROM RIGHT TO LEFT
        current_focus_x = 0.60 + (0.50 - 0.60) * progress
        focus_x = scaled_width * current_focus_x
        focus_y = scaled_height * 0.35
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background, (0, 0), pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # HIROSE DIALOGUE (INDEX 48)
    # ==================================
    elif class_trial_dialogue_index == 48:
        class_trial_camera_timer += dt
        progress = min(class_trial_camera_timer / 5.0, 1.0)
        zoom = 1.45 + (1.20 - 1.45) * progress
        background = trial_background_48
        character = shingo_trial
        scaled_width = int(WIDTH * zoom)
        scaled_height = int(HEIGHT * zoom)
        zoomed_background = pygame.transform.smoothscale(background, (scaled_width, scaled_height))
        # FOCUS ON YOKOI
        focus_x = scaled_width * 0.50
        focus_y = scaled_height * 0.35
        crop_x = int(focus_x - WIDTH / 2)
        crop_y = int(focus_y - HEIGHT / 2)
        crop_x = max(0, min(crop_x, scaled_width - WIDTH))
        crop_y = max(0, min(crop_y, scaled_height - HEIGHT))
        screen.blit(zoomed_background, (0, 0), pygame.Rect(crop_x, crop_y, WIDTH, HEIGHT))
    # ==================================
    # TEMPORARY DIALOGUE (INDEX 49)
    # ==================================
    elif class_trial_dialogue_index == 49:
        background = trial_background_49
        character = ruka_trial
        screen.blit(background, (0, 0))
    # ==================================
    # DISPLAY CHARACTER AND DIALOGUE
    # ==================================
    if class_trial_intro_timer >= 1.0:
        screen.blit(trial_dialogue_panel, (0, 0))
        screen.blit(character, (0, 0))
        dialogue_text = class_trial_dialogues[class_trial_dialogue_index][1]
        draw_dialogue(dialogue_text, dt, fade_mode="none", text_only=True)

if DEBUG_SCENE == "MENU":
    game_state = "MENU"
elif DEBUG_SCENE == "PROLOG":
    game_state = "PROLOG"
elif DEBUG_SCENE == "CLASS_TRIAL_INTRO":
    game_state = "DEATH"
    opening_trial_stage = "CLASS_TRIAL_INTRO"
    # RESET CLASS TRIAL
    class_trial_intro_timer = 0
    class_trial_camera_timer = 0
    class_trial_dialogue_index = 0
    # RESET DIALOGUE
    dialogue_alpha = 255
    visible_characters = 0
    typewriter_timer = 0
elif DEBUG_SCENE == "CLASS_TRIAL_AFTER_NONSTOP":
    game_state = "DEATH"
    opening_trial_stage = "COUNTERING_NEW_INTRO"
    # START FROM INDEX 22
    class_trial_dialogue_index = 22
    # RESET CLASS TRIAL ANIMATION
    class_trial_intro_timer = 3.0
    class_trial_camera_timer = 0
    # RESET DIALOGUE
    dialogue_alpha = 255
    visible_characters = 0
    typewriter_timer = 0
    # DISABLE FADE-IN FOR DEBUGGING
    countering_scene_fade_alpha = 0
else:
    game_state = "DAILY_LIFE"
    daily_life_index = 0
    bda_monologue_index = 0
    dialogue_alpha = 0
    name_alpha = 255
    visible_characters = 0
    typewriter_timer = 0
    if DEBUG_SCENE == "FIRE_ALARM":
        daily_life_stage = "FIRE_ALARM"
    elif DEBUG_SCENE == "HALLWAY":
        daily_life_stage = "HALLWAY"
    elif DEBUG_SCENE == "ELEVATOR":
        daily_life_stage = "ELEVATOR"
    elif DEBUG_SCENE == "BLACK_MONOLOGUE":
        daily_life_stage = "BLACK_MONOLOGUE"
    elif DEBUG_SCENE == "BDA_VIDEO":
        daily_life_stage = "BDA_VIDEO"
        bda_video_timer = 0
    elif DEBUG_SCENE == "BDA_MONOLOGUE":
        daily_life_stage = "BDA_MONOLOGUE"

running = True

while running:
    dt = clock.tick(60) / 1000
    update_bgm()
    update_dialogue_voice()
    update_tei_voice()
    update_yokoi_voice()
    update_monomoko_announcement_voice()

    # EVENT HANDLING
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                if game_state == "TRUTH_CARDS":
                    game_state = truth_cards_return_state
                elif game_state == "LOCATION_MAP":
                    game_state = "TRIAL_MENU"
                elif game_state == "TRIAL_MENU":
                    game_state = "MENU"
                elif game_state in ["PROLOG", "DAILY_LIFE"]:
                    fadeout_fire_alarm(3000)
                    stop_dialogue_voice()
                    fire_alarm_stopped = False
                    flash_triggered = False
                    game_state = "MENU"
                elif game_state == "LOCATION_MAP":
                    game_state = "TRIAL_MENU"
                elif game_state == "TRIAL_MENU":
                    game_state = "MENU"
                elif game_state in ["PROLOG", "DAILY_LIFE"]:
                    fadeout_fire_alarm(3000)
                    stop_dialogue_voice()
                    fire_alarm_stopped = False
                    flash_triggered = False
                    game_state = "MENU"
        update_dialogue_voice()
        if game_state == "MENU":
            if next_button.is_clicked(event):
                fadeout_fire_alarm(3000)
                stop_daily_life_voice()
                stop_dialogue_voice()
                pygame.mixer.music.fadeout(1000)
                reset_prolog()
                game_state = "PROLOG"
            elif load_button.is_clicked(event):
                game_state = "LOAD"
            elif option_button.is_clicked(event):
                game_state = "OPTION"
            elif exit_button.is_clicked(event):
                running = False
        if game_state == "PROLOG":
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 or (event.type == pygame.KEYDOWN and event.key in [pygame.K_SPACE, pygame.K_RETURN, pygame.K_RIGHT]):
                # INITIALIZE CURRENT DIALOGUES
                current_dialogues = None
                if prolog_stage == "BLACK_DIALOGUE":
                    current_dialogues = black_dialogues
                elif prolog_stage == "RABBIT_DIALOGUE":
                    current_dialogues = rabbit_dialogues
                elif prolog_stage == "ROOM_DIALOGUE":
                    current_dialogues = room_dialogues
                else:
                    current_dialogues = None
                # ONLY ADVANCE WHEN A DIALOGUE IS ACTIVE
                if current_dialogues is not None and dialogue_alpha >= 255:
                    name, text = current_dialogues[dialogue_index]
                    total_characters = get_dialogue_length(text)
                    if visible_characters < total_characters:
                        visible_characters = total_characters
                        typewriter_timer = 0
                    else:
                        stop_dialogue_voice()
                        advance_prolog()
                        visible_characters = 0
                        typewriter_timer = 0
        
        if game_state == "DAILY_LIFE":
            if daily_life_stage == "FIRE_ALARM":
                if is_dialogue_advance_input(event):
                    current_text = fire_alarm_dialogues[daily_life_index][1]
                    total_characters = get_dialogue_length(current_text)
                    if visible_characters < total_characters:
                        visible_characters = total_characters
                        typewriter_timer = 0
                    else:
                        daily_life_index += 1
                        visible_characters = 0
                        typewriter_timer = 0
                        if daily_life_index >= len(fire_alarm_dialogues):
                            daily_life_index = 0
                            daily_life_stage = "HALLWAY_TRANSITION"
                            hallway_index = 0
                            tei_visible = False
                            hallway_transition_alpha = 0
                            hallway_transition_active = True
                            hallway_fade_alpha = 255
                            dialogue_alpha = 0
                            visible_characters = 0
                            typewriter_timer = 0

            elif daily_life_stage == "HALLWAY":
                if is_dialogue_advance_input(event) and not tei_dialogue_waiting:
                    current_text = hallway_dialogues[hallway_index][1]
                    total_characters = get_dialogue_length(current_text)
                    if visible_characters < total_characters:
                        visible_characters = total_characters
                        typewriter_timer = 0
                    else:
                        stop_daily_life_voice()
                        hallway_index += 1
                        visible_characters = 0
                        typewriter_timer = 0
                        if hallway_index in [0, 11]:
                            play_footsteps()
                        if hallway_index == 3:
                            tei_visible = True
                            tei_alpha = 0
                            tei_fade_active = True
                            tei_dialogue_waiting = True
                        if hallway_index >= len(hallway_dialogues):
                            hallway_index = len(hallway_dialogues) - 1
                            start_elevator_transition()

            elif daily_life_stage == "ELEVATOR":
                if is_dialogue_advance_input(event):
                    current_text = elevator_dialogues[elevator_index][1]
                    total_characters = get_dialogue_length(current_text)
                    if visible_characters < total_characters:
                        visible_characters = total_characters
                        typewriter_timer = 0
                    else:
                        stop_daily_life_voice()
                        if elevator_index < len(elevator_dialogues) - 1:
                            elevator_index += 1
                            visible_characters = 0
                            typewriter_timer = 0
                            dialogue_alpha = 255
                        else:
                            daily_life_stage = "ELEVATOR_TO_BLACK"
                            elevator_fade_alpha = 0

            elif daily_life_stage == "BLACK_MONOLOGUE":
                if is_dialogue_advance_input(event):
                    current_text = black_monologue_dialogues[daily_life_index][1]
                    total_characters = get_dialogue_length(current_text)
                    if visible_characters < total_characters:
                        visible_characters = total_characters
                    else:
                        if daily_life_index < len(black_monologue_dialogues) - 1:
                            daily_life_index += 1
                            visible_characters = 0
                            typewriter_timer = 0
                        else:
                            daily_life_stage = "BDA_PANEL_FADE_OUT"

            elif daily_life_stage == "BDA_MONOLOGUE":
                if is_dialogue_advance_input(event):
                    current_text = bda_monologue_dialogues[bda_monologue_index][1]
                    total_characters = get_dialogue_length(current_text)
                    if visible_characters < total_characters:
                        visible_characters = total_characters
                        typewriter_timer = 0
                    else:
                        if bda_monologue_index < len(bda_monologue_dialogues) - 1:
                            bda_monologue_index += 1
                            if bda_monologue_index == 2:
                                rabbit_alpha = 0
                            visible_characters = 0
                            typewriter_timer = 0
                        else:
                            daily_life_stage = "BDA_ANNOUNCEMENT"
                            rabbit_alpha = 0
                            dialogue_alpha = 0
                            name_alpha = 0
                            visible_characters = 0
                            typewriter_timer = 0
                            trial_menu_delay_start = None
                            monomoko_a3_channel.stop()
                            monomoko_a3_channel.play(monomoko_a3)

        # DEATH DIALOGUE EVENT
        if game_state == "DEATH" and opening_trial_stage in ["IDLE", "FADE_OUT"]:
            if is_dialogue_advance_input(event) and death_dialogue_active:
                current_text = death_dialogues[death_dialogue_index][1]
                total_characters = get_dialogue_length(current_text)
                if visible_characters < total_characters:
                    # Finish typewriter animation
                    visible_characters = total_characters
                    typewriter_timer = 0
                else:
                    # Move to next dialogue
                    if death_dialogue_index < len(death_dialogues) - 1:
                        death_dialogue_index += 1
                        visible_characters = 0
                        typewriter_timer = 0
                        dialogue_alpha = 255
                    else:
                        opening_trial_stage = "FADE_OUT"
                        death_fadeout_alpha = 255
                        death_dialogue_active = False

        # OPENING TRIAL DIALOGUE EVENT
        if game_state == "DEATH":
            if not is_dialogue_advance_input(event):
                pass
            elif opening_trial_stage == "VIDEO_1_FINISHED":
                current_text = opening_trial_dialogues[opening_trial_dialogue_index][1]
                total_characters = get_dialogue_length(current_text)
                if visible_characters < total_characters:
                    visible_characters = total_characters
                    typewriter_timer = 0
                elif opening_trial_dialogue_index < len(opening_trial_dialogues) - 1:
                    opening_trial_dialogue_index += 1
                    visible_characters = 0
                    typewriter_timer = 0
                else:
                    opening_trial_stage = "UI_FADE_OUT"

            elif opening_trial_stage == "VIDEO_2_FINISHED":
                current_text = opening_trial_dialogues_2[opening_trial_dialogue_index][1]
                total_characters = get_dialogue_length(current_text)
                if visible_characters < total_characters:
                    visible_characters = total_characters
                    typewriter_timer = 0
                elif opening_trial_dialogue_index < len(opening_trial_dialogues_2) - 1:
                    opening_trial_dialogue_index += 1
                    visible_characters = 0
                    typewriter_timer = 0
                else:
                    opening_trial_stage = "VIDEO_2_UI_FADE_OUT"

            elif opening_trial_stage == "VIDEO_3_FINISHED":
                current_text = opening_trial_dialogues_3[opening_trial_dialogue_index][1]
                total_characters = get_dialogue_length(current_text)
                if visible_characters < total_characters:
                    # COMPLETE TYPEWRITER WHEN PLAYER PRESSES
                    visible_characters = total_characters
                    typewriter_timer = 0
                elif opening_trial_dialogue_index < len(opening_trial_dialogues_3) - 1:
                    # MOVE TO NEXT DIALOGUE
                    opening_trial_dialogue_index += 1
                    visible_characters = 0
                    typewriter_timer = 0
                else:
                    print("OPENING TRIAL DIALOGUE 3 FINISHED")
                    opening_trial_fade_alpha = 0
                    opening_trial_wait_timer = 0
                    opening_trial_stage = "VIDEO_3_FADE_OUT"

        # CLASS TRIAL DIALOGUE EVENT
        if game_state == "DEATH" and opening_trial_stage == "CLASS_TRIAL_INTRO":
            if class_trial_intro_timer >= 1.0 and is_dialogue_advance_input(event):
                current_text = class_trial_dialogues[class_trial_dialogue_index][1]
                total_characters = get_dialogue_length(current_text)
                if visible_characters < total_characters:
                    # FINISH TYPEWRITER
                    visible_characters = total_characters
                    typewriter_timer = 0
                else:
                    # MOVE TO NEXT DIALOGUE
                    if class_trial_dialogue_index < 21:
                        class_trial_dialogue_index += 1
                        visible_characters = 0
                        typewriter_timer = 0
                        if class_trial_dialogue_index != 8:
                            class_trial_camera_timer = 0
                    else:
                        print("CLASS TRIAL DIALOGUE FINISHED")
                        class_trial_intro_fade_alpha = 0
                        opening_trial_stage = "CLASS_TRIAL_INTRO_FADE_OUT"
                            
        # COUNTERING NEW INTRO DIALOGUE EVENT
        if game_state == "DEATH" and opening_trial_stage == "COUNTERING_NEW_INTRO":
            if countering_scene_fade_alpha <= 0 and is_dialogue_advance_input(event):
                current_text = class_trial_dialogues[class_trial_dialogue_index][1]
                total_characters = get_dialogue_length(current_text)
                # FINISH TYPEWRITER FIRST
                if visible_characters < total_characters:
                    visible_characters = total_characters
                    typewriter_timer = 0
                else:
                    # PICK THE EVIDENCE - INDEX 38
                    if class_trial_dialogue_index == 38 and not pick_evidence_completed:
                        truth_card_index = 0
                        pick_evidence_fade_alpha = 255
                        opening_trial_stage = "PICK_EVIDENCE_FADE_IN"
                    else:
                        # INDEX 48 IS THE LAST DIALOGUE BEFORE NONSTOP DEBATE 2
                        if class_trial_dialogue_index == 48:
                            nonstop_debate_2_fade_alpha = 0
                            opening_trial_stage = "NONSTOP_DEBATE_2_FADE_OUT"
                        else:
                            class_trial_dialogue_index += 1
                            visible_characters = 0
                            typewriter_timer = 0
                            class_trial_camera_timer = 0
                            print(f"CLASS TRIAL DIALOGUE INDEX {class_trial_dialogue_index}")
        # PICK THE EVIDENCE EVENT
        if game_state == "DEATH" and opening_trial_stage == "PICK_EVIDENCE_VIEW":
            if event.type == pygame.KEYDOWN:
                # NEXT CARD
                if event.key in [pygame.K_s, pygame.K_DOWN]:
                    truth_card_index = (truth_card_index + 1) % len(truth_card_images)
                # PREVIOUS CARD
                elif event.key in [pygame.K_w, pygame.K_UP]:
                    truth_card_index = (truth_card_index - 1) % len(truth_card_images)
            # SELECT CARD
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                click_sound.play()
                # CORRECT ANSWER
                if truth_card_index == pick_evidence_correct_card_index:
                    pick_evidence_fade_alpha = 0
                    opening_trial_stage = "PICK_EVIDENCE_CORRECT_FADE_OUT"
                # WRONG ANSWER
                else:
                    pick_evidence_fade_alpha = 0
                    opening_trial_stage = "PICK_EVIDENCE_WRONG_FADE_OUT"
        # TRIAL MENU EVENT
        if game_state == "TRIAL_MENU":
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                for text, rect in trial_menu_buttons:
                    if rect.collidepoint(event.pos):
                        click_sound.play()
                        if text == "VIEW TRUTH CARDS":
                            truth_card_index = 0
                            truth_cards_return_state = "TRIAL_MENU"
                            game_state = "TRUTH_CARDS"
                        elif text == "LOCATION MAP":
                            game_state = "LOCATION_MAP"
                        elif text == "BEGIN TRIAL":
                            trial_menu_fade = 255
                            trial_transition_stage = "FADE_OUT"

        # NONSTOP DEBATE NEUTRAL DIALOGUE EVENT
        if game_state == "DEATH" and opening_trial_stage == "NONSTOP_DEBATE_1_NEUTRAL_DIALOGUE":
            if is_dialogue_advance_input(event):
                current_text = nonstop_debate_1_neutral_dialogues[nonstop_debate_1_neutral_dialogue_index]
                total_characters = get_dialogue_length(current_text)
                # FINISH TYPEWRITER FIRST
                if visible_characters < total_characters:
                    visible_characters = total_characters
                    typewriter_timer = 0
                # MOVE TO NEXT DIALOGUE
                elif nonstop_debate_1_neutral_dialogue_index < len(nonstop_debate_1_neutral_dialogues) - 1:
                    nonstop_debate_1_neutral_dialogue_index += 1
                    visible_characters = 0
                    typewriter_timer = 0
                # FINISH ALL DIALOGUES
                else:
                    opening_trial_stage = "NONSTOP_DEBATE_1_NEUTRAL_DIALOGUE_FADE_OUT"
        # NONSTOP DEBATE 2 NEUTRAL DIALOGUE EVENT
        if game_state == "DEATH" and opening_trial_stage == "NONSTOP_DEBATE_2_NEUTRAL_DIALOGUE":
            if is_dialogue_advance_input(event):
                current_text = nonstop_debate_2_neutral_dialogues[nonstop_debate_2_neutral_dialogue_index]
                total_characters = get_dialogue_length(current_text)
                # FINISH TYPEWRITER FIRST
                if visible_characters < total_characters:
                    visible_characters = total_characters
                    typewriter_timer = 0
                # MOVE TO NEXT DIALOGUE
                elif nonstop_debate_2_neutral_dialogue_index < len(nonstop_debate_2_neutral_dialogues) - 1:
                    nonstop_debate_2_neutral_dialogue_index += 1
                    visible_characters = 0
                    typewriter_timer = 0
                # FINISH ALL DIALOGUES
                else:
                    opening_trial_stage = "NONSTOP_DEBATE_2_NEUTRAL_DIALOGUE_FADE_OUT"
        # NONSTOP DEBATE EVENT
        if game_state == "DEATH" and opening_trial_stage == "NONSTOP_DEBATE_1_OPENING":
            # SHOOT WITH RIGHT MOUSE BUTTON
            if (event.type == pygame.MOUSEBUTTONDOWN and event.button == 3 and nonstop_debate_1_opening_timer >= 6 and nonstop_debate_1_shoot_stage is None):
                # SAVE CURRENT SELECTED CARD
                nonstop_debate_1_shoot_card = nonstop_debate_1_shoot_evidence
                # START SHOOT ANIMATION
                nonstop_debate_1_shoot_card_index = nonstop_debate_1_card_index
                nonstop_debate_1_shoot_timestamp = nonstop_debate_1_opening_timer
                nonstop_debate_1_shoot_stage = "LAUNCH"
                nonstop_debate_1_shoot_timer = 0
            if event.type == pygame.KEYDOWN:
                # PREVIOUS CARD
                if event.key == pygame.K_q and nonstop_debate_1_opening_timer >= 6 and nonstop_debate_1_shoot_stage is None:
                    nonstop_debate_1_card_index = (nonstop_debate_1_card_index - 1) % len(nonstop_debate_1_cards)
                # NEXT CARD
                elif event.key == pygame.K_e and nonstop_debate_1_opening_timer >= 6 and nonstop_debate_1_shoot_stage is None:
                    nonstop_debate_1_card_index = (nonstop_debate_1_card_index + 1) % len(nonstop_debate_1_cards)
                # OPEN TRUTH CARDS
                elif event.key == pygame.K_r and nonstop_debate_1_opening_timer >= 6:
                    truth_card_index = 0
                    truth_cards_return_state = "DEATH"
                    # PAUSE VIDEO AUDIO
                    nonstop_debate_1_opening_audio_channel.pause()
                    game_state = "TRUTH_CARDS"

        # NONSTOP DEBATE 2 EVENT
        if game_state == "DEATH" and opening_trial_stage == "NONSTOP_DEBATE_2_OPENING":
            # SHOOT WITH RIGHT MOUSE BUTTON
            if (event.type == pygame.MOUSEBUTTONDOWN and event.button == 3 and nonstop_debate_2_timer >= 6 and nonstop_debate_2_shoot_stage is None):
                nonstop_debate_2_shoot_card_index = nonstop_debate_2_card_index
                nonstop_debate_2_shoot_timestamp = nonstop_debate_2_timer
                nonstop_debate_2_shoot_stage = "LAUNCH"
                nonstop_debate_2_shoot_timer = 0
            if event.type == pygame.KEYDOWN:
                # PREVIOUS CARD
                if (event.key == pygame.K_q and nonstop_debate_2_timer >= 6 and nonstop_debate_2_shoot_stage is None):
                    nonstop_debate_2_card_index = (nonstop_debate_2_card_index - 1) % len(nonstop_debate_2_cards)
                # NEXT CARD
                elif (event.key == pygame.K_e and nonstop_debate_2_timer >= 6 and nonstop_debate_2_shoot_stage is None):
                    nonstop_debate_2_card_index = (nonstop_debate_2_card_index + 1) % len(nonstop_debate_2_cards)
                # OPEN TRUTH CARDS
                elif event.key == pygame.K_r and nonstop_debate_2_timer >= 6:
                    truth_card_index = 0
                    truth_cards_return_state = "NONSTOP_DEBATE_2"
                    nonstop_debate_2_audio_channel.pause()
                    game_state = "TRUTH_CARDS"
                # VIDEO FINISHED - START NEUTRAL TRANSITION
                if nonstop_debate_2_timer >= nonstop_debate_2_clip.duration:
                    nonstop_debate_2_reader.stop()
                    nonstop_debate_2_audio_channel.stop()
                    nonstop_debate_2_neutral_fade_alpha = 0
                    opening_trial_stage = "NONSTOP_DEBATE_2_NEUTRAL_FADE_OUT"

        # TRUTH CARDS EVENT
        elif game_state == "TRUTH_CARDS":
            if event.type == pygame.KEYDOWN:
                # NEXT TRUTH CARD
                if event.key in [pygame.K_s, pygame.K_DOWN]:
                    truth_card_index = (truth_card_index + 1) % len(truth_card_images)
                # PREVIOUS TRUTH CARD
                elif event.key in [pygame.K_w, pygame.K_UP]:
                    truth_card_index = (truth_card_index - 1) % len(truth_card_images)
            # RELEASE R TO RETURN TO VIDEO
            elif event.type == pygame.KEYUP and event.key == pygame.K_r:
                if truth_cards_return_state == "DEATH":
                    nonstop_debate_1_opening_audio_channel.unpause()
                    game_state = "DEATH"               
                elif truth_cards_return_state == "NONSTOP_DEBATE_2":
                    nonstop_debate_2_audio_channel.unpause()
                    game_state = "DEATH"
                # TRUTH CARDS EVENT
                elif game_state == "TRUTH_CARDS":
                    if event.type == pygame.KEYDOWN:
                        # NEXT TRUTH CARD
                        if event.key in [pygame.K_s, pygame.K_DOWN]:
                            truth_card_index = (truth_card_index + 1) % len(truth_card_images)
                        # PREVIOUS TRUTH CARD
                        elif event.key in [pygame.K_w, pygame.K_UP]:
                            truth_card_index = (truth_card_index - 1) % len(truth_card_images)
                    # RELEASE R TO RETURN TO NONSTOP DEBATE
                    elif event.type == pygame.KEYUP and event.key == pygame.K_r:
                        if truth_cards_return_state == "DEATH":
                            game_state = "DEATH"

    # TRIAL TRANSITION UPDATE
    if trial_transition_stage == "FADE_OUT":
        trial_menu_fade -= trial_menu_fade_speed * dt
        if trial_menu_fade <= 0:
            trial_menu_fade = 0
            trial_transition_stage = "BLACK_DELAY"
            trial_transition_timer = 0
    elif trial_transition_stage == "BLACK_DELAY":
        trial_transition_timer += dt
        if trial_transition_timer >= trial_black_delay:
            trial_transition_stage = None
            game_state = "DEATH"
            death_image_alpha = 0
            death_ui_alpha = 0
            death_dialogue_timer = 0
            death_dialogue_index = 0
            death_dialogue_active = False
            dialogue_alpha = 0
            visible_characters = 0
            typewriter_timer = 0

    # DRAW SCREEN
    if game_state == "MENU":
        draw_menu(dt)
    elif game_state == "PROLOG":
        draw_prolog(dt)
    elif game_state == "DAILY_LIFE":
        draw_daily_life(dt)
    elif game_state == "TRIAL_MENU":
        draw_trial_menu(dt)
    elif game_state == "TRUTH_CARDS":
        draw_truth_cards()
    elif game_state == "LOCATION_MAP":
        draw_location_map()
    elif game_state == "TRIAL":
        draw_trial()
    elif game_state == "DEATH":
        if opening_trial_stage == "IDLE":
            draw_death_image(dt)
        elif opening_trial_stage == "FADE_OUT":
            draw_death_image(dt)
            draw_death_fadeout(dt)
        elif opening_trial_stage == "VIDEO_1":
            draw_opening_trial(dt)
        elif opening_trial_stage == "VIDEO_1_FINISHED":
            if opening_trial_last_frame is not None:
                screen.blit(opening_trial_last_frame, (0, 0))
            name, text = opening_trial_dialogues[opening_trial_dialogue_index]
            draw_dialogue(text, dt, fade_mode="in")
        elif opening_trial_stage == "UI_FADE_OUT":
            if opening_trial_last_frame is not None:
                screen.blit(opening_trial_last_frame, (0, 0))
            draw_dialogue("", dt, fade_mode="out")
            if dialogue_alpha <= 0:
                opening_trial_stage = "VIDEO_2"
                opening_trial_timer = 0
                opening_trial_last_frame = None
                opening_trial_audio_channel.stop()
                if opening_trial_audios[1] is not None:
                    opening_trial_audio_channel.play(opening_trial_audios[1])
        elif opening_trial_stage == "VIDEO_2":
            draw_opening_trial_2(dt)
        elif opening_trial_stage == "VIDEO_2_FINISHED":
            if opening_trial_last_frame is not None:
                screen.blit(opening_trial_last_frame, (0, 0))
            name, text = opening_trial_dialogues_2[opening_trial_dialogue_index]
            draw_dialogue(text, dt, fade_mode="in")
        elif opening_trial_stage == "VIDEO_2_UI_FADE_OUT":
            if opening_trial_last_frame is not None:
                screen.blit(opening_trial_last_frame, (0, 0))
            draw_dialogue("", dt, fade_mode="out")
            if dialogue_alpha <= 0:
                opening_trial_stage = "VIDEO_3"
                opening_trial_timer = 0
                opening_trial_last_frame = None
                opening_trial_audio_channel.stop()
                if opening_trial_audios[2] is not None:
                    opening_trial_audio_channel.play(opening_trial_audios[2])
        elif opening_trial_stage == "VIDEO_3":
            draw_opening_trial_3(dt)
        elif opening_trial_stage == "VIDEO_3_FINISHED":
            if opening_trial_last_frame is not None:
                screen.blit(opening_trial_last_frame, (0, 0))
            name, text = opening_trial_dialogues_3[opening_trial_dialogue_index]
            draw_dialogue(text, dt, fade_mode="in")
        elif opening_trial_stage in ["VIDEO_3_FADE_OUT", "VIDEO_3_WAIT"]:
            draw_opening_trial_transition(dt)
        elif opening_trial_stage == "CLASS_TRIAL_OPEN":
            draw_class_trial_open(dt)
        elif opening_trial_stage == "CLASS_TRIAL_INTRO":
            draw_class_trial_intro(dt)
        elif opening_trial_stage == "CLASS_TRIAL_INTRO_FADE_OUT":
            draw_class_trial_intro(dt)
            class_trial_intro_fade_alpha = min(255, class_trial_intro_fade_alpha + class_trial_intro_fade_speed * dt)
            fade_surface = pygame.Surface((WIDTH, HEIGHT))
            fade_surface.fill(BLACK)
            fade_surface.set_alpha(int(class_trial_intro_fade_alpha))
            screen.blit(fade_surface, (0, 0))
            if class_trial_intro_fade_alpha >= 255:
                opening_trial_stage = "NONSTOP_DEBATE_1_DELAY"
                class_trial_video_delay_timer = 0
        elif opening_trial_stage == "NONSTOP_DEBATE_1_DELAY":
            screen.fill(BLACK)
            class_trial_video_delay_timer += dt
            if class_trial_video_delay_timer >= class_trial_video_delay_duration:
                # RESET VIDEO TIMER
                nonstop_debate_1_opening_timer = 0
                nonstop_debate_1_frame_accumulator = 0
                nonstop_debate_1_opening_last_frame = None
                # RESET AUDIO SYNC
                nonstop_debate_1_audio_started = False
                nonstop_debate_1_replay_mode = False
                # START BACKGROUND VIDEO READER
                nonstop_debate_1_video_reader.start()
                # PINDAH KE NONSTOP DEBATE
                opening_trial_stage = "NONSTOP_DEBATE_1_OPENING"
        elif opening_trial_stage == "NONSTOP_DEBATE_1_OPENING":
            if nonstop_debate_1_opening_timer < nonstop_debate_1_opening_clip.duration:
                # WAIT FOR FIRST VIDEO FRAME
                if nonstop_debate_1_opening_last_frame is None:
                    frame = nonstop_debate_1_video_reader.get_frame()
                    if frame is not None:
                        nonstop_debate_1_opening_last_frame = pygame.image.frombuffer(frame.tobytes(), (WIDTH, HEIGHT), "RGB").copy()
                        # PLAY AUDIO WHEN FIRST FRAME IS READY
                        if not nonstop_debate_1_audio_started:
                            if nonstop_debate_1_replay_mode:
                                audio_to_play = nonstop_debate_1_replay_audio
                            else:
                                audio_to_play = nonstop_debate_1_opening_audio
                            if audio_to_play is not None:
                                nonstop_debate_1_opening_audio_channel.stop()
                                nonstop_debate_1_opening_audio_channel.play(audio_to_play)
                            nonstop_debate_1_audio_started = True
                # UPDATE VIDEO AFTER FIRST FRAME
                else:
                    nonstop_debate_1_opening_timer += dt
                    nonstop_debate_1_frame_accumulator += dt
                    while nonstop_debate_1_frame_accumulator >= nonstop_debate_1_frame_interval:
                        frame = nonstop_debate_1_video_reader.get_frame()
                        if frame is not None:
                            nonstop_debate_1_opening_last_frame = pygame.image.frombuffer(frame.tobytes(), (WIDTH, HEIGHT), "RGB").copy()
                        nonstop_debate_1_frame_accumulator -= nonstop_debate_1_frame_interval
            # TAMPILKAN FRAME TERAKHIR
            if nonstop_debate_1_opening_last_frame is not None:
                screen.blit(nonstop_debate_1_opening_last_frame, (0, 0))
            # VIDEO FINISHED
            if nonstop_debate_1_opening_timer >= nonstop_debate_1_opening_clip.duration:
                nonstop_debate_1_opening_audio_channel.stop()
                nonstop_debate_1_video_reader.stop()
                # START NEUTRAL FADE OUT
                opening_trial_stage = "NONSTOP_DEBATE_1_NEUTRAL_FADE_OUT"
                nonstop_debate_1_neutral_fade_alpha = 0
            # SHOOTING SYSTEM
            if nonstop_debate_1_opening_timer >= 6:
                # NORMAL CARD DISPLAY
                if nonstop_debate_1_shoot_stage is None:
                    draw_nonstop_debate_1_cards()
                # CARD LAUNCH ANIMATION
                elif nonstop_debate_1_shoot_stage == "LAUNCH":
                    nonstop_debate_1_shoot_timer += dt
                    progress = min(nonstop_debate_1_shoot_timer / nonstop_debate_1_shoot_duration, 1.0)
                    # EASE-IN-OUT MOVEMENT
                    eased_progress = progress * progress * (3 - 2 * progress)
                    # MOVE CANVAS UPWARD
                    shoot_y = HEIGHT - (HEIGHT * 2 * eased_progress)
                    # DRAW EVIDENCE CANVAS CENTERED
                    screen.blit(nonstop_debate_1_shoot_evidence, (0, int(shoot_y)))
                    if progress >= 1.0:
                        correct_card = (nonstop_debate_1_shoot_card_index == nonstop_debate_1_correct_card_index)
                        correct_time = (nonstop_debate_1_correct_time_start <= nonstop_debate_1_shoot_timestamp <= nonstop_debate_1_correct_time_end)
                        if correct_card and correct_time:
                            nonstop_debate_1_video_reader.stop()
                            nonstop_debate_1_opening_audio_channel.stop()
                            countering_video_timer = 0
                            countering_frame_accumulator = 0
                            countering_last_frame = None
                            countering_video_reader.start()
                            if countering_audio is not None:
                                countering_audio_channel.stop()
                                countering_audio_channel.play(countering_audio)
                            opening_trial_stage = "NONSTOP_DEBATE_1_COUNTERING"
                        else:
                            nonstop_debate_1_shoot_stage = "WRONG_FLASH"
                            nonstop_debate_1_red_alpha = 255
                # ==================================
                # WRONG ANSWER RED FLASH
                # ==================================
                elif nonstop_debate_1_shoot_stage == "WRONG_FLASH":
                    # KEEP CARD DISPLAYED
                    draw_nonstop_debate_1_cards()
                    # FADE RED OVERLAY
                    nonstop_debate_1_red_alpha = max(0, nonstop_debate_1_red_alpha - nonstop_debate_1_red_fade_speed * dt)
                    nonstop_debate_1_red_surface.set_alpha(int(nonstop_debate_1_red_alpha))
                    screen.blit(nonstop_debate_1_red_surface, (0, 0))
                    # RETURN TO NORMAL DEBATE
                    if nonstop_debate_1_red_alpha <= 0:
                        nonstop_debate_1_shoot_stage = None
                        nonstop_debate_1_shoot_timer = 0
        # ==================================
        # NONSTOP DEBATE 2 FADE OUT
        # ==================================
        elif opening_trial_stage == "NONSTOP_DEBATE_2_FADE_OUT":
            draw_class_trial_intro(dt)
            nonstop_debate_2_fade_alpha = min(255,nonstop_debate_2_fade_alpha + nonstop_debate_2_fade_speed * dt)
            fade_surface = pygame.Surface((WIDTH, HEIGHT))
            fade_surface.fill(BLACK)
            fade_surface.set_alpha(int(nonstop_debate_2_fade_alpha))
            screen.blit(fade_surface, (0, 0))
            # FADE FINISHED: START VIDEO IMMEDIATELY
            if nonstop_debate_2_fade_alpha >= 255:
                nonstop_debate_2_timer = 0
                nonstop_debate_2_frame_accumulator = 0
                nonstop_debate_2_last_frame = None
                nonstop_debate_2_audio_started = False
                nonstop_debate_2_card_index = 0
                nonstop_debate_2_shoot_stage = None
                nonstop_debate_2_shoot_timer = 0
                nonstop_debate_2_reader.start()
                opening_trial_stage = "NONSTOP_DEBATE_2_OPENING"
        # ==================================
        # NONSTOP DEBATE 2 VIDEO
        # ==================================
        elif opening_trial_stage == "NONSTOP_DEBATE_2_OPENING":
            screen.fill(BLACK)
            # WAIT FOR FIRST FRAME
            if nonstop_debate_2_last_frame is None:
                frame = nonstop_debate_2_reader.get_frame()
                if frame is not None:
                    nonstop_debate_2_last_frame = pygame.image.frombuffer(frame.tobytes(), (WIDTH, HEIGHT), "RGB").copy()
                    # START AUDIO WITH FIRST FRAME
                    if not nonstop_debate_2_audio_started:
                        nonstop_debate_2_audio_channel.stop()
                        if nonstop_debate_2_replay_mode:
                            if nonstop_debate_2_replay_audio is not None:
                                nonstop_debate_2_audio_channel.play(nonstop_debate_2_replay_audio)
                        else:
                            if nonstop_debate_2_audio is not None:
                                nonstop_debate_2_audio_channel.play(nonstop_debate_2_audio)
                        nonstop_debate_2_audio_started = True
            # UPDATE VIDEO
            else:
                nonstop_debate_2_timer += dt
                nonstop_debate_2_frame_accumulator += dt
                while nonstop_debate_2_frame_accumulator >= nonstop_debate_1_frame_interval:
                    frame = nonstop_debate_2_reader.get_frame()
                    if frame is not None:
                        nonstop_debate_2_last_frame = pygame.image.frombuffer(frame.tobytes(), (WIDTH, HEIGHT), "RGB").copy()
                    nonstop_debate_2_frame_accumulator -= nonstop_debate_1_frame_interval
            # DISPLAY VIDEO
            if nonstop_debate_2_last_frame is not None:
                screen.blit(nonstop_debate_2_last_frame, (0, 0))
            # ==================================
            # SHOOTING SYSTEM
            # ==================================
            if nonstop_debate_2_timer >= 6:
                # NORMAL CARD DISPLAY
                if nonstop_debate_2_shoot_stage is None:
                    draw_nonstop_debate_2_cards()
                # PROJECTILE ANIMATION
                elif nonstop_debate_2_shoot_stage == "LAUNCH":
                    nonstop_debate_2_shoot_timer += dt
                    progress = min(nonstop_debate_2_shoot_timer / nonstop_debate_2_shoot_duration,1.0)
                    eased_progress = progress * progress * (3 - 2 * progress)
                    shoot_y = HEIGHT - (HEIGHT * 2 * eased_progress)
                    screen.blit(nonstop_debate_1_shoot_evidence, (0, int(shoot_y)))
                    if progress >= 1.0:
                        correct_card = (
                            nonstop_debate_2_shoot_card_index
                            == nonstop_debate_2_correct_card_index)
                        correct_time = (
                            nonstop_debate_2_correct_time_start
                            <= nonstop_debate_2_shoot_timestamp
                            <= nonstop_debate_2_correct_time_end)
                        if correct_card and correct_time:
                            nonstop_debate_2_reader.stop()
                            nonstop_debate_2_audio_channel.stop()
                            countering_video_timer = 0
                            countering_frame_accumulator = 0
                            countering_last_frame = None
                            countering_video_reader.start()
                            if countering_audio is not None:
                                countering_audio_channel.stop()
                                countering_audio_channel.play(countering_audio)
                            opening_trial_stage = "NONSTOP_DEBATE_2_COUNTERING"
                        else:
                            nonstop_debate_2_shoot_stage = "WRONG_FLASH"
                            nonstop_debate_2_red_alpha = 255
                # WRONG ANSWER RED FLASH
                elif nonstop_debate_2_shoot_stage == "WRONG_FLASH":
                    draw_nonstop_debate_2_cards()
                    nonstop_debate_2_red_alpha = max(0, nonstop_debate_2_red_alpha - nonstop_debate_2_red_fade_speed * dt)
                    nonstop_debate_2_red_surface.set_alpha(int(nonstop_debate_2_red_alpha))
                    screen.blit(nonstop_debate_2_red_surface, (0, 0))
                    if nonstop_debate_2_red_alpha <= 0:
                        nonstop_debate_2_shoot_stage = None
                        nonstop_debate_2_shoot_timer = 0
            # ==================================
            # CHECK IF NONSTOP DEBATE 2 VIDEO FINISHED
            # ==================================
            if (nonstop_debate_2_timer >= nonstop_debate_2_clip.duration and nonstop_debate_2_shoot_stage is None):
                nonstop_debate_2_reader.stop()
                nonstop_debate_2_audio_channel.stop()
                nonstop_debate_2_neutral_fade_alpha = 0
                opening_trial_stage = "NONSTOP_DEBATE_2_NEUTRAL_FADE_OUT"
        # ==================================
        # NONSTOP DEBATE 2 NEUTRAL FADE OUT
        # ==================================
        elif opening_trial_stage == "NONSTOP_DEBATE_2_NEUTRAL_FADE_OUT":
            if nonstop_debate_2_last_frame is not None:
                screen.blit(nonstop_debate_2_last_frame, (0, 0))
            nonstop_debate_2_neutral_fade_alpha = min(255,nonstop_debate_2_neutral_fade_alpha+ nonstop_debate_2_neutral_fade_speed * dt)
            nonstop_debate_1_black_overlay.set_alpha(int(nonstop_debate_2_neutral_fade_alpha))
            screen.blit(nonstop_debate_1_black_overlay, (0, 0))
            if nonstop_debate_2_neutral_fade_alpha >= 255:
                opening_trial_stage = "NONSTOP_DEBATE_2_NEUTRAL_DIALOGUE"
                nonstop_debate_2_neutral_dialogue_index = 0
                dialogue_alpha = 0
                visible_characters = 0
                typewriter_timer = 0
        # ==================================
        # NONSTOP DEBATE 2 NEUTRAL DIALOGUE
        # ==================================
        elif opening_trial_stage == "NONSTOP_DEBATE_2_NEUTRAL_DIALOGUE":
            screen.fill(BLACK)
            current_text = nonstop_debate_2_neutral_dialogues[nonstop_debate_2_neutral_dialogue_index]
            draw_dialogue(current_text,dt, fade_mode="in", custom_name_image=yokoi_name_image)
        # ==================================
        # NONSTOP DEBATE 2 NEUTRAL DIALOGUE FADE OUT
        # ==================================
        elif opening_trial_stage == "NONSTOP_DEBATE_2_NEUTRAL_DIALOGUE_FADE_OUT":
            screen.fill(BLACK)
            draw_dialogue("", dt, fade_mode="out", custom_name_image=yokoi_name_image)
            if dialogue_alpha <= 0:
                nonstop_debate_2_timer = 6.0
                nonstop_debate_2_frame_accumulator = 0
                nonstop_debate_2_last_frame = None
                nonstop_debate_2_audio_started = False
                nonstop_debate_2_replay_mode = True
                nonstop_debate_2_reader.start(6)
                opening_trial_stage = "NONSTOP_DEBATE_2_OPENING"
        # ==================================
        # NONSTOP DEBATE 1 NEUTRAL FADE OUT
        # ==================================
        elif opening_trial_stage == "NONSTOP_DEBATE_1_NEUTRAL_FADE_OUT":
            # KEEP LAST VIDEO FRAME VISIBLE
            if nonstop_debate_1_opening_last_frame is not None:
                screen.blit(nonstop_debate_1_opening_last_frame, (0, 0))
            # FADE VIDEO TO BLACK
            nonstop_debate_1_neutral_fade_alpha = min(255, nonstop_debate_1_neutral_fade_alpha + nonstop_debate_1_neutral_fade_speed * dt)
            nonstop_debate_1_black_overlay.set_alpha(int(nonstop_debate_1_neutral_fade_alpha))
            screen.blit(nonstop_debate_1_black_overlay, (0, 0))
            # START YOKOI DIALOGUE
            if nonstop_debate_1_neutral_fade_alpha >= 255:
                opening_trial_stage = "NONSTOP_DEBATE_1_NEUTRAL_DIALOGUE"
                nonstop_debate_1_neutral_dialogue_index = 0
                dialogue_alpha = 0
                visible_characters = 0
                typewriter_timer = 0
        elif opening_trial_stage == "NONSTOP_DEBATE_1_NEUTRAL_DIALOGUE":
            # BLACK BACKGROUND
            screen.fill(BLACK)
            current_text = nonstop_debate_1_neutral_dialogues[nonstop_debate_1_neutral_dialogue_index]
            # YOKOI DIALOGUE UI
            draw_dialogue(current_text, dt, fade_mode="in", custom_name_image=yokoi_name_image)
        elif opening_trial_stage == "NONSTOP_DEBATE_1_NEUTRAL_DIALOGUE_FADE_OUT":
            screen.fill(BLACK)
            # FADE OUT DIALOGUE PANEL AND TEXT
            draw_dialogue("", dt, fade_mode="out", custom_name_image=yokoi_name_image)
            # RESTART VIDEO FROM SECOND 6
            if dialogue_alpha <= 0:
                nonstop_debate_1_opening_timer = 6.0
                nonstop_debate_1_frame_accumulator = 0
                nonstop_debate_1_opening_last_frame = None
                # RESET AUDIO SYNC
                nonstop_debate_1_audio_started = False
                nonstop_debate_1_replay_mode = True
                # START VIDEO FROM SECOND 6
                nonstop_debate_1_video_reader.start(6)
                # RETURN TO NONSTOP DEBATE
                opening_trial_stage = "NONSTOP_DEBATE_1_OPENING"
                # START VIDEO FROM SECOND 6
                nonstop_debate_1_video_reader.start(6)
                # PLAY AUDIO FROM SECOND 6
                if nonstop_debate_1_replay_audio is not None:
                    nonstop_debate_1_opening_audio_channel.stop()
                    nonstop_debate_1_opening_audio_channel.play(nonstop_debate_1_replay_audio)
                # RETURN TO NONSTOP DEBATE
                opening_trial_stage = "NONSTOP_DEBATE_1_OPENING"
        # ==================================
        # COUNTERING VIDEO
        # ==================================
        elif opening_trial_stage == "NONSTOP_DEBATE_1_COUNTERING":
            screen.fill(BLACK)
            # UPDATE VIDEO TIMER
            if countering_video_timer < countering_clip.duration:
                countering_video_timer += dt
                countering_frame_accumulator += dt
                # READ VIDEO FRAMES
                while countering_frame_accumulator >= nonstop_debate_1_frame_interval:
                    frame = countering_video_reader.get_frame()
                    if frame is not None:
                        countering_last_frame = pygame.image.frombuffer(frame.tobytes(), (WIDTH, HEIGHT), "RGB").copy()
                    countering_frame_accumulator -= nonstop_debate_1_frame_interval
            # DISPLAY LAST FRAME
            if countering_last_frame is not None:
                screen.blit(countering_last_frame, (0, 0))
            # VIDEO FINISHED
            if countering_video_timer >= countering_clip.duration:
                countering_video_reader.stop()
                countering_audio_channel.stop()
                countering_fade_alpha = 0
                opening_trial_stage = "NONSTOP_DEBATE_1_COUNTERING_FADE_OUT"
        # ==================================
        # COUNTERING FADE OUT
        # ==================================
        elif opening_trial_stage == "NONSTOP_DEBATE_1_COUNTERING_FADE_OUT":
            # DISPLAY LAST COUNTERING FRAME
            if countering_last_frame is not None:
                screen.blit(countering_last_frame, (0, 0))
            else:
                screen.fill(BLACK)
            # FADE TO BLACK
            countering_fade_alpha = min(255, countering_fade_alpha + countering_fade_speed * dt)
            countering_fade_surface = pygame.Surface((WIDTH, HEIGHT))
            countering_fade_surface.fill(BLACK)
            countering_fade_surface.set_alpha(int(countering_fade_alpha))
            screen.blit(countering_fade_surface, (0, 0))
            # RETURN TO CLASS TRIAL INTRO
            if countering_fade_alpha >= 255:
                # START 1-SECOND BLACK SCREEN
                countering_wait_timer = 0
                opening_trial_stage = "COUNTERING_BLACK_DELAY"
                # RESET CAMERA ANIMATION
                class_trial_camera_timer = 0
                print("RETURNING TO CLASS TRIAL INTRO")
        # ==================================
        # NONSTOP DEBATE 2 COUNTERING
        # ==================================
        elif opening_trial_stage == "NONSTOP_DEBATE_2_COUNTERING":
            screen.fill(BLACK)
            if countering_video_timer < countering_clip.duration:
                countering_video_timer += dt
                countering_frame_accumulator += dt
                while countering_frame_accumulator >= nonstop_debate_1_frame_interval: 
                    frame = countering_video_reader.get_frame()
                    if frame is not None:
                        countering_last_frame = pygame.image.frombuffer(frame.tobytes(), (WIDTH, HEIGHT),"RGB").copy()
                    countering_frame_accumulator -= nonstop_debate_1_frame_interval
            if countering_last_frame is not None:
                screen.blit(countering_last_frame, (0, 0))
            if countering_video_timer >= countering_clip.duration:
                countering_video_reader.stop()
                countering_audio_channel.stop()
                countering_fade_alpha = 0
                opening_trial_stage = "NONSTOP_DEBATE_2_COUNTERING_FADE_OUT"
        # ==================================
        # NONSTOP DEBATE 2 COUNTERING FADE OUT
        # ==================================
        elif opening_trial_stage == "NONSTOP_DEBATE_2_COUNTERING_FADE_OUT":
            if countering_last_frame is not None:
                screen.blit(countering_last_frame, (0, 0))
            else:
                screen.fill(BLACK)
            countering_fade_alpha = min(255, countering_fade_alpha + countering_fade_speed * dt)
            fade_surface = pygame.Surface((WIDTH, HEIGHT))
            fade_surface.fill(BLACK)
            fade_surface.set_alpha(int(countering_fade_alpha))
            screen.blit(fade_surface, (0, 0))
            if countering_fade_alpha >= 255:
                # CONTINUE CLASS TRIAL AT INDEX 49
                class_trial_dialogue_index = 49
                # RESET DIALOGUE ANIMATION
                dialogue_alpha = 255
                visible_characters = 0
                typewriter_timer = 0
                # START FADE IN
                countering_scene_fade_alpha = 255
                # RETURN TO CLASS TRIAL
                opening_trial_stage = "COUNTERING_NEW_INTRO"
                print("RETURNING TO CLASS TRIAL - INDEX 49")
        # ==================================
        # NONSTOP DEBATE 2 FINISHED
        # ==================================
        elif opening_trial_stage == "NONSTOP_DEBATE_2_FINISHED":
            screen.fill(BLACK)
        # ==================================
        # BLACK SCREEN DELAY
        # ==================================
        elif opening_trial_stage == "COUNTERING_BLACK_DELAY":
            screen.fill(BLACK)
            countering_wait_timer += dt
            if countering_wait_timer >= countering_wait_duration:
                # CONTINUE CLASS TRIAL DIALOGUE AT INDEX 22
                class_trial_dialogue_index = 22
                # RESET DIALOGUE ANIMATION
                dialogue_alpha = 255
                visible_characters = 0
                typewriter_timer = 0
                # START FADE IN FROM BLACK
                countering_scene_fade_alpha = 255
                opening_trial_stage = "COUNTERING_NEW_INTRO"
        # ==================================
        # PICK THE EVIDENCE - FADE IN
        # ==================================
        elif opening_trial_stage == "PICK_EVIDENCE_FADE_IN":
            draw_truth_cards()
            pick_evidence_fade_alpha = max(0, pick_evidence_fade_alpha - pick_evidence_fade_speed * dt)
            fade_surface = pygame.Surface((WIDTH, HEIGHT))
            fade_surface.fill(BLACK)
            fade_surface.set_alpha(int(pick_evidence_fade_alpha))
            screen.blit(fade_surface, (0, 0))
            if pick_evidence_fade_alpha <= 0:
                opening_trial_stage = "PICK_EVIDENCE_VIEW"
        # ==================================
        # PICK THE EVIDENCE - NORMAL VIEW
        # ==================================
        elif opening_trial_stage == "PICK_EVIDENCE_VIEW":
            draw_truth_cards()
        # ==================================
        # WRONG ANSWER - FADE OUT
        # ==================================
        elif opening_trial_stage == "PICK_EVIDENCE_WRONG_FADE_OUT":
            draw_truth_cards()
            pick_evidence_fade_alpha = min(255, pick_evidence_fade_alpha + pick_evidence_fade_speed * dt)
            fade_surface = pygame.Surface((WIDTH, HEIGHT))
            fade_surface.fill(BLACK)
            fade_surface.set_alpha(int(pick_evidence_fade_alpha))
            screen.blit(fade_surface, (0, 0))
            if pick_evidence_fade_alpha >= 255:
                pick_evidence_red_alpha = 255
                opening_trial_stage = "PICK_EVIDENCE_RED_FLASH"
        # ==================================
        # WRONG ANSWER - RED FLASH
        # ==================================
        elif opening_trial_stage == "PICK_EVIDENCE_RED_FLASH":
            screen.fill(BLACK)
            pick_evidence_red_alpha = max(0, pick_evidence_red_alpha - pick_evidence_red_fade_speed * dt)
            pick_evidence_red_surface.set_alpha(int(pick_evidence_red_alpha))
            screen.blit(pick_evidence_red_surface, (0, 0))
            if pick_evidence_red_alpha <= 0:
                pick_evidence_fade_alpha = 255
                opening_trial_stage = "PICK_EVIDENCE_WRONG_FADE_IN"
        # ==================================
        # WRONG ANSWER - RETURN TO CARDS
        # ==================================
        elif opening_trial_stage == "PICK_EVIDENCE_WRONG_FADE_IN":
            draw_truth_cards()
            pick_evidence_fade_alpha = max(0, pick_evidence_fade_alpha - pick_evidence_fade_speed * dt)
            fade_surface = pygame.Surface((WIDTH, HEIGHT))
            fade_surface.fill(BLACK)
            fade_surface.set_alpha(int(pick_evidence_fade_alpha))
            screen.blit(fade_surface, (0, 0))
            if pick_evidence_fade_alpha <= 0:
                opening_trial_stage = "PICK_EVIDENCE_VIEW"
        # ==================================
        # CORRECT ANSWER - FADE OUT
        # ==================================
        elif opening_trial_stage == "PICK_EVIDENCE_CORRECT_FADE_OUT":
            draw_truth_cards()
            pick_evidence_fade_alpha = min(255, pick_evidence_fade_alpha + pick_evidence_fade_speed * dt)
            fade_surface = pygame.Surface((WIDTH, HEIGHT))
            fade_surface.fill(BLACK)
            fade_surface.set_alpha(int(pick_evidence_fade_alpha))
            screen.blit(fade_surface, (0, 0))
            if pick_evidence_fade_alpha >= 255:
                # RESET VIDEO
                aigedit_video_timer = 0
                aigedit_frame_accumulator = 0
                aigedit_last_frame = None
                # START VIDEO
                aigedit_video_reader.start()
                # START AUDIO
                if aigedit_audio is not None:
                    aigedit_audio_channel.stop()
                    aigedit_audio_channel.play(aigedit_audio)
                opening_trial_stage = "PICK_EVIDENCE_VIDEO"
        # ==================================
        # AIGEDIT VIDEO
        # ==================================
        elif opening_trial_stage == "PICK_EVIDENCE_VIDEO":
            screen.fill(BLACK)
            # UPDATE VIDEO
            if aigedit_video_timer < aigedit_clip.duration:
                aigedit_video_timer += dt
                aigedit_frame_accumulator += dt
                while aigedit_frame_accumulator >= nonstop_debate_1_frame_interval:
                    frame = aigedit_video_reader.get_frame()
                    if frame is not None:
                        aigedit_last_frame = pygame.image.frombuffer(frame.tobytes(), (WIDTH, HEIGHT), "RGB").copy()
                    aigedit_frame_accumulator -= nonstop_debate_1_frame_interval
            # DISPLAY VIDEO
            if aigedit_last_frame is not None:
                screen.blit(aigedit_last_frame, (0, 0))
            # VIDEO FINISHED
            if aigedit_video_timer >= aigedit_clip.duration:
                aigedit_video_reader.stop()
                aigedit_audio_channel.stop()
                pick_evidence_fade_alpha = 0
                opening_trial_stage = "PICK_EVIDENCE_VIDEO_FADE_OUT"
        # ==================================
        # VIDEO FADE OUT
        # ==================================
        elif opening_trial_stage == "PICK_EVIDENCE_VIDEO_FADE_OUT":
            if aigedit_last_frame is not None:
                screen.blit(aigedit_last_frame, (0, 0))
            else:
                screen.fill(BLACK)
            # FADE OUT
            pick_evidence_fade_alpha = min(255,pick_evidence_fade_alpha + pick_evidence_fade_speed * dt)
            fade_surface = pygame.Surface((WIDTH, HEIGHT))
            fade_surface.fill(BLACK)
            fade_surface.set_alpha(int(pick_evidence_fade_alpha))
            screen.blit(fade_surface, (0, 0))
            # FADE OUT FINISHED
            if pick_evidence_fade_alpha >= 255:
                pick_evidence_completed = True
                aigedit_black_timer = 0
                opening_trial_stage = "AIGEDIT_BLACK_DELAY"
        # ==================================
        # AIGEDIT - BLACK SCREEN DELAY
        # ==================================
        elif opening_trial_stage == "AIGEDIT_BLACK_DELAY":
            screen.fill(BLACK)
            aigedit_black_timer += dt
            if aigedit_black_timer >= 1.0:
                class_trial_dialogue_index = 39
                class_trial_intro_timer = 3.0
                class_trial_camera_timer = 0
                dialogue_alpha = 255
                visible_characters = 0
                typewriter_timer = 0
                countering_scene_fade_alpha = 255
                opening_trial_stage = "COUNTERING_NEW_INTRO"
        # ==================================
        # NEW CLASS TRIAL INTRO - INDEX 22
        # ==================================
        elif opening_trial_stage == "COUNTERING_NEW_INTRO":
            # DRAW BACKGROUND, CHARACTER, PANEL AND DIALOGUE
            draw_class_trial_intro(dt)
            # FADE IN EVERYTHING TOGETHER
            countering_scene_fade_alpha = max(0, countering_scene_fade_alpha - countering_scene_fade_speed * dt)
            # BLACK OVERLAY
            countering_scene_fade_surface = pygame.Surface((WIDTH, HEIGHT))
            countering_scene_fade_surface.fill(BLACK)
            countering_scene_fade_surface.set_alpha(int(countering_scene_fade_alpha))
            screen.blit(countering_scene_fade_surface, (0, 0))

    elif game_state == "LOAD":
        draw_placeholder("NO SAVE DATA FOUND")
    elif game_state == "OPTION":
        draw_placeholder("OPTION")

    # MAIN MENU FADE
    if fade_alpha > 0 and game_state == "MENU":
        fade_alpha = max(0, fade_alpha - fade_speed * dt)
        fade_surface = pygame.Surface((WIDTH, HEIGHT))
        fade_surface.fill(BLACK)
        fade_surface.set_alpha(int(fade_alpha))
        screen.blit(fade_surface, (0, 0))
    fps = clock.get_fps()
    fps_text = small_font.render(f"FPS: {fps:.1f}",True,WHITE)
    screen.blit(fps_text, (10, 10))

    pygame.display.flip()

pygame.quit()
sys.exit()