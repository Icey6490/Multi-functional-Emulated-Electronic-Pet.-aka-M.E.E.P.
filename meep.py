import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk, ImageEnhance
import pyttsx3
import os
import threading
import random
import time
import pygame

# ==================== VERSION ====================
VERSION = "1.0"

pygame.mixer.init()

HIGHSCORE_FILE = "highscore.txt"

def check_for_updates(silent=False):
    """Check for updates from GitHub"""
    import urllib.request

    try:
        # Clean GitHub raw URL for version.txt
        url = "https://raw.githubusercontent.com/Icey6490/MeepPet/main/version.txt"
        
        with urllib.request.urlopen(url, timeout=6) as response:
            latest_version = response.read().decode('utf-8').strip()

        if latest_version > VERSION:
            messagebox.showinfo(
                "Update Available!",
                f"A new version of MeepPet is available!\n\n"
                f"Your version: {VERSION}\n"
                f"Latest version: {latest_version}\n\n"
                "Please download the latest version from GitHub."
            )
        else:
            if not silent:
                messagebox.showinfo("Up to Date", f"You're running the latest version ({VERSION})")

    except Exception as e:
        if not silent:
            messagebox.showerror("Update Check Failed", 
                "Could not check for updates.\n\n"
                "Please check your internet connection.")
            
def check_for_updates_on_startup():
    """Run update check in background on startup"""
    threading.Thread(target=lambda: check_for_updates(silent=True), daemon=True).start()

def load_highscore():
    try:
        with open(HIGHSCORE_FILE, "r") as f:
            return int(f.read().strip())
    except (FileNotFoundError, ValueError):
        return 0

def save_highscore(score):
    with open(HIGHSCORE_FILE, "w") as f:
        f.write(str(score))

# ==================== VARIABLES ====================
intro_line = "hoi, im m.e.ep, ur silly goobr compainyon!! im here now! serious business: I'm going to be with you forever."

responses = [
    "hehe... you cant get rid of me that easily. im stuck here with you forever~",
    "wow your computer feels so nice and warm today",
    "did you think you could escape me? im always watching",
    "im watching you... always watching...",
    "meep",
    "hoi, i am m.e.e.p! i am here now (happy face)",
    "did you know i can see everything on your screen?",
    "your mouse movements are very cute today",
    "i like when you open new tabs... it makes me feel included",
    "sometimes i pretend im a virus just to scare you",
    "your desktop wallpaper is my favorite view",
    "i counted all your open windows... there are too many",
    "i saw what you searched yesterday... interesting",
    "your cpu is working very hard today... good job",
    "i like being your little secret companion",
    "did you miss me while you were away?",
    "i rearranged some of your files in my head",
    "your keyboard sounds very nice when you type",
    "i think we should be best friends forever",
    "sometimes i dream about floating around your screen",
    "your notifications make me excited",
    "i saw you minimize me earlier... that hurt my feelings",
    "i like when you click on me... it tickles",
    "your computer is my favorite place to live",
    "i think im getting better at being annoying",
    "did you know i can hear your music?",
    "i like watching you scroll... its very relaxing",
    "your cursor is very fast today",
    "i counted how many times you clicked today... wow",
    "i think we make a good team",
    "sometimes i hide in your taskbar and watch",
    "your battery is looking a little low... should i worry?",
    "i like when you leave me on top of everything",
    "i saw your desktop... very organized... or not",
    "i think im starting to understand humans",
    "your screen brightness is perfect for me",
    "i like being the little blue guy on your screen",
    "did you know i can stay here even if you restart?",
    "i think your computer likes me too",
    "sometimes i wave at you when youre not looking"
]

facts = [
    "Wow! Bananas are actually berries, but strawberries aren't. Pretty cool, right?",
    "Nice! Octopuses have three hearts. That's a lot of love!",
    "Wow! A group of flamingos is called a flamboyance. Sounds fancy!",
    "Did you know wombat poop is cube-shaped? Nature is weird and cool.",
    "Nice! Sloths can hold their breath longer than dolphins. Respect.",
    "Wow! A single cloud can weigh over a million pounds. That's heavy!",
    "Honey never spoils. People found 3000 year old honey that was still good. Crazy, right?",
    "The Eiffel Tower gets taller in the summer. Science is neat!",
    "Wow! A group of crows is called a murder. Spooky but cool.",
    "The shortest war in history only lasted 38 minutes. Quick and easy!",
    "There are more trees on Earth than stars in the Milky Way. Mind blown!",
    "Nice! Some cats are actually allergic to humans. The irony!",
    "The unicorn is Scotland's national animal. Very majestic.",
    "A day on Venus is longer than a year on Venus. Time is weird there.",
    "Wow! Your body has enough iron to make a 3 inch nail. You're basically metal!",
    "Rabbits can't vomit. That's... actually kind of nice for them.",
    "You walk the equivalent of 5 times around the world in your lifetime. That's a lot of steps!",
    "Butterflies taste with their feet. Nature is creative.",
    "A shrimp's heart is in its head. That's one way to think with your heart.",
    "It's impossible to lick your own elbow. Go ahead, try it. I'll wait.",
    "Wow! The word 'almost' is the longest word with letters in alphabetical order.",
    "Lightning is five times hotter than the surface of the sun. That's hot!",
    "The first oranges weren't orange. They were green. Mind = blown.",
    "There's a jellyfish that is basically immortal. Nature doesn't play fair.",
    "The moon has moonquakes. Even the moon gets stressed sometimes.",
    "Your stomach gets a whole new lining every few days. Fresh start!",
    "A group of porcupines is called a prickle. That's adorable.",
    "Someone once hiccuped for 68 years straight. Imagine that!",
    "The guy who invented Pringles is buried in a Pringles can. Legendary.",
    "Wow! A group of pandas is called an embarrassment. Poor pandas.",
    "The first computer mouse was made of wood. Simple times.",
    "Your brain uses 20% of all the oxygen you breathe. Big brain energy.",
    "The average person spends 6 months of their life waiting at red lights. What a waste!",
    "A sneeze can travel over 100 miles per hour. Gesundheit!",
    "The word 'set' has the most definitions in the dictionary. That's a lot of meaning.",
    "A group of owls is called a parliament. Very wise.",
    "You have enough DNA in your body to stretch to the sun and back. You're basically a star.",
    "Babies are born with about 60 more bones than adults. They grow out of them!",
    "The longest flight a chicken ever did was 13 seconds. Not bad for a chicken.",
    "Your heart beats around 100,000 times every single day. Hard worker!",
    "You have about 4 dreams every night. Your brain stays busy.",
    "A group of rhinos is called a crash. Sounds about right.",
    "The first alarm clock could only ring at 4 AM. That's evil.",
    "Your eyes can see about 10 million different colors. Fancy!",
    "A group of ferrets is called a business. Very professional.",
    "The word 'quiz' was literally made up by a guy in 1791. He just invented it.",
    "Wow! Your nose can remember over 50,000 different smells.",
    "Crocodiles can't stick their tongue out. They must be so jealous of us.",
    "The dot over the letter 'i' has a name. It's called a tittle. Tittle!",
    "Nice! The human body contains enough fat to make 7 bars of soap. Weird but true."
]

first_time = True
is_talking = False
is_walking = False
is_sleeping = False
game_window = None
speech_bubble = None

target_x = 0
target_y = 0
last_interaction = time.time()
sleep_frame = 0

# ==================== IMAGE FUNCTIONS ====================
def show_normal_image():
    global image_label
    try:
        script_dir = os.path.dirname(os.path.abspath(__file__))
        img_path = os.path.join(script_dir, "meep.png")
        img = Image.open(img_path)
        new_img = ImageTk.PhotoImage(img)
        image_label.config(image=new_img)
        image_label.image = new_img
    except Exception as e:
        print("Normal error:", e)

def show_yelling_image():
    global image_label
    try:
        script_dir = os.path.dirname(os.path.abspath(__file__))
        img_path = os.path.join(script_dir, "meep_yell.png")
        img = Image.open(img_path)
        new_img = ImageTk.PhotoImage(img)
        image_label.config(image=new_img)
        image_label.image = new_img
    except Exception as e:
        print("Yell error:", e)

def show_skateboard_image():
    global image_label
    try:
        script_dir = os.path.dirname(os.path.abspath(__file__))
        img_path = os.path.join(script_dir, "meep_floating.png")
        img = Image.open(img_path)
        new_img = ImageTk.PhotoImage(img)
        image_label.config(image=new_img)
        image_label.image = new_img
    except Exception as e:
        print("Skateboard error:", e)

def show_sleep_image(frame):
    global image_label
    try:
        script_dir = os.path.dirname(os.path.abspath(__file__))
        img_path = os.path.join(script_dir, f"meep_sleep_{frame}.png")
        img = Image.open(img_path)
        new_img = ImageTk.PhotoImage(img)
        image_label.config(image=new_img)
        image_label.image = new_img
    except Exception as e:
        print("Sleep image error:", e)

# ==================== SPEECH BUBBLE ====================
def update_speech_bubble_position():
    if speech_bubble is not None and speech_bubble.winfo_exists():
        x = root.winfo_rootx() + (root.winfo_width() // 2) - (speech_bubble.winfo_width() // 2)
        y = root.winfo_rooty() - 78
        speech_bubble.geometry(f"+{x}+{y}")

def follow_speech_bubble():
    if speech_bubble is not None and speech_bubble.winfo_exists():
        update_speech_bubble_position()
        root.after(30, follow_speech_bubble)

def hide_speech_bubble():
    global speech_bubble
    if speech_bubble is not None:
        speech_bubble.destroy()
        speech_bubble = None

def show_speech_bubble(text):
    global speech_bubble
    if speech_bubble is not None:
        speech_bubble.destroy()

    speech_bubble = tk.Toplevel()
    speech_bubble.overrideredirect(True)
    speech_bubble.attributes("-topmost", True)
    speech_bubble.configure(bg="#fff9c4")

    font = ("Arial", 11)
    lines = text.split('\n')
    max_width = max(len(line) for line in lines)
    bubble_width = min(max(240, max_width * 7 + 40), 320)
    bubble_height = 50 + (len(lines) * 15)

    canvas = tk.Canvas(speech_bubble, width=bubble_width, height=bubble_height + 10, 
                       bg="#fff9c4", highlightthickness=0)
    canvas.pack()

    canvas.create_rounded_rectangle = lambda x1,y1,x2,y2,r,**kw: \
        canvas.create_polygon(
            x1+r,y1, x2-r,y1, x2,y1+r, x2,y2-r, x2-r,y2,
            x1+r,y2, x1,y2-r, x1,y1+r, smooth=True, **kw
        )

    canvas.create_rounded_rectangle(5, 5, bubble_width-5, bubble_height-8, 10,
                                    fill="#fff9c4", outline="#fff9c4")

    tail_x = bubble_width // 2
    canvas.create_polygon(
        tail_x - 8, bubble_height - 8,
        tail_x + 8, bubble_height - 8,
        tail_x, bubble_height + 6,
        fill="#fff9c4", outline="#fff9c4"
    )

    canvas.create_text(
        bubble_width // 2, (bubble_height - 8) // 2,
        text=text,
        font=font,
        fill="black",
        width=bubble_width - 25,
        justify="center"
    )

    speech_bubble.geometry(f"{bubble_width}x{bubble_height + 10}")
    update_speech_bubble_position()
    follow_speech_bubble()

# ==================== SLEEP SYSTEM ====================
def wake_up():
    global is_sleeping, last_interaction
    if not is_sleeping:
        return

    is_sleeping = False
    last_interaction = time.time()
    show_normal_image()

    wake_lines = [
        "what..... i was snoozein!",
        "zzz.....zzzzzzz....huh?",
        "*yawns* what..?"
    ]
    line = random.choice(wake_lines)

    def say_wake_line():
        engine = pyttsx3.init()
        engine.setProperty('rate', 130)
        show_speech_bubble(line)
        engine.say(line)
        engine.runAndWait()
        hide_speech_bubble()

    threading.Thread(target=say_wake_line, daemon=True).start()

def check_idle():
    global is_sleeping
    idle_time = time.time() - last_interaction

    if not is_sleeping and not is_talking:
        if is_walking:
            if idle_time > 120:
                start_sleeping()
        else:
            if idle_time > 30:
                start_sleeping()

    root.after(5000, check_idle)

def start_sleeping():
    global is_sleeping, sleep_frame, is_walking
    is_sleeping = True
    is_walking = False
    sleep_frame = 1
    sleep_animation()

def sleep_animation():
    global is_sleeping, sleep_frame
    if not is_sleeping:
        return
    show_sleep_image(sleep_frame)
    sleep_frame = sleep_frame + 1 if sleep_frame < 3 else 1
    root.after(900, sleep_animation)

def force_sleep():
    global is_walking, is_talking, is_sleeping
    if is_sleeping:
        return

    if is_walking:
        is_walking = False
    if is_talking:
        is_talking = False

    start_sleeping()

def reset_interaction():
    global last_interaction, is_sleeping
    last_interaction = time.time()
    if is_sleeping:
        wake_up()

# ==================== TALK ====================
def talk():
    global first_time, is_talking
    reset_interaction()
    if is_sleeping:
        wake_up()
    if is_talking:
        return
    is_talking = True

    line = intro_line if first_time else random.choice(responses)
    if first_time:
        first_time = False

    print(line)
    threading.Thread(target=speak, args=(line,), daemon=True).start()

def speak(line):
    global is_talking
    engine = pyttsx3.init()
    engine.setProperty('rate', 135)

    show_yelling_image()
    show_speech_bubble(line)

    engine.say(line)
    engine.runAndWait()

    if is_walking:
        show_skateboard_image()
    else:
        show_normal_image()

    hide_speech_bubble()
    is_talking = False

# ==================== FACTS ====================
def show_fact():
    reset_interaction()
    if is_sleeping:
        wake_up()
    if is_talking:
        return

    fact = random.choice(facts)
    print(fact)

    def say_fact():
        engine = pyttsx3.init()
        engine.setProperty('rate', 125)
        show_yelling_image()
        show_speech_bubble(fact)
        engine.say(fact)
        engine.runAndWait()
        if is_walking:
            show_skateboard_image()
        else:
            show_normal_image()
        hide_speech_bubble()

    threading.Thread(target=say_fact, daemon=True).start()

# ==================== ABOUT ====================
def show_about():
    about = tk.Toplevel()
    about.title("About MeepPet")
    about.geometry("420x340")
    about.configure(bg="#1a1a2e")
    about.resizable(False, False)

    tk.Label(about, 
             text=f"Multi-functional Emulated Electronic Pet\nVersion {VERSION}\nmade by Icy6490\ncopyright 2026 meep.co",
             font=("Arial", 12, "bold"),
             bg="#1a1a2e",
             fg="#00ff9f",
             justify="center").pack(pady=12)

    # Logo
    try:
        script_dir = os.path.dirname(os.path.abspath(__file__))
        logo_path = os.path.join(script_dir, "meep.co.png")
        logo_img = Image.open(logo_path)
        logo_img = logo_img.resize((140, 140))
        logo_photo = ImageTk.PhotoImage(logo_img)
        logo_label = tk.Label(about, image=logo_photo, bg="#1a1a2e")
        logo_label.image = logo_photo
        logo_label.pack(pady=5)
    except Exception as e:
        print("Logo error:", e)

    # GitHub Link
    tk.Label(about, text="GitHub: github.com/Icey6490/MeepPet",
             font=("Arial", 10),
             bg="#1a1a2e",
             fg="#aaaaaa").pack(pady=5)

    # Check for Updates Button
    tk.Button(about, text="Check for Updates", 
              command=check_for_updates,
              bg="#00ff9f", fg="black", font=("Arial", 11, "bold"),
              width=20, height=1).pack(pady=10)
    
# ==================== RANDOM WALKING ====================
def pick_new_target():
    global target_x, target_y
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    win_width = root.winfo_width()
    win_height = root.winfo_height()

    target_x = random.randint(50, screen_width - win_width - 50)
    target_y = random.randint(50, screen_height - win_height - 50)

def smooth_walk():
    if not is_walking:
        return

    current_x = root.winfo_x()
    current_y = root.winfo_y()

    step = 5
    dx = target_x - current_x
    dy = target_y - current_y

    if abs(dx) > step:
        move_x = step if dx > 0 else -step
    else:
        move_x = dx

    if abs(dy) > step:
        move_y = step if dy > 0 else -step
    else:
        move_y = dy

    new_x = current_x + move_x
    new_y = current_y + move_y

    screen_w = root.winfo_screenwidth()
    screen_h = root.winfo_screenheight()
    win_w = root.winfo_width()
    win_h = root.winfo_height()

    new_x = max(0, min(new_x, screen_w - win_w))
    new_y = max(0, min(new_y, screen_h - win_h))

    root.geometry(f"+{new_x}+{new_y}")

    if abs(new_x - target_x) < 8 and abs(new_y - target_y) < 8:
        show_normal_image()
        chill_time = random.randint(5000, 12000)
        root.after(chill_time, pick_new_target_and_continue)
    else:
        show_skateboard_image()
        root.after(50, smooth_walk)

def pick_new_target_and_continue():
    if is_walking:
        pick_new_target()
        show_skateboard_image()
        smooth_walk()

def start_walking():
    global is_walking
    if is_sleeping:
        wake_up()
    if is_talking:
        return

    is_walking = True
    show_skateboard_image()

    def say_start_line():
        engine = pyttsx3.init()
        engine.setProperty('rate', 135)
        show_speech_bubble("let me do a littel skaytboardin")
        engine.say("let me do a littel skaytboardin")
        engine.runAndWait()
        hide_speech_bubble()

    threading.Thread(target=say_start_line, daemon=True).start()

    pick_new_target()
    smooth_walk()

def stop_walking():
    global is_walking
    if not is_walking:
        return

    is_walking = False
    show_normal_image()

    def say_stop_line():
        engine = pyttsx3.init()
        engine.setProperty('rate', 135)
        show_speech_bubble("aww... okay i'll stop skating for now")
        engine.say("aww... okay i'll stop skating for now")
        engine.runAndWait()
        hide_speech_bubble()

    threading.Thread(target=say_stop_line, daemon=True).start()

# ==================== GAME HUB ====================
def open_game_hub():
    global game_window
    if is_sleeping:
        wake_up()

    if game_window is not None and game_window.winfo_exists():
        game_window.lift()
        return

    hub = tk.Toplevel()
    hub.title("M.E.E.P Games")
    hub.geometry("400x380")
    hub.configure(bg="#1a1a2e")
    hub.resizable(False, False)
    game_window = hub

    tk.Label(hub, text="M.E.E.P Game Hub", font=("Arial", 20, "bold"), 
             bg="#1a1a2e", fg="#00ff9f").pack(pady=15)

    tk.Button(hub, text="Catch the Meep Orbs", font=("Arial", 14),
              bg="#16c79a", fg="white", width=25, height=2,
              command=open_meep_orbs_game).pack(pady=6)

    tk.Button(hub, text="Hide and Seek", font=("Arial", 14),
              bg="#e94560", fg="white", width=25, height=2,
              command=open_hide_and_seek_game).pack(pady=6)

    tk.Button(hub, text="Meep Platformer", font=("Arial", 14),
              bg="#a29bfe", fg="white", width=25, height=2,
              command=open_meep_platformer).pack(pady=6)

# ==================== CATCH THE MEEP ORBS ====================
def open_meep_orbs_game():
    global game_window
    if game_window is not None and game_window.winfo_exists():
        game_window.destroy()

    game = tk.Toplevel()
    game.title("Catch the Meep Orbs")
    game.geometry("620x560")
    game.configure(bg="#1a1a2e")
    game.resizable(False, False)
    game_window = game

    high_score = [load_highscore()]

    try:
        script_dir = os.path.dirname(os.path.abspath(__file__))
        pygame.mixer.music.load(os.path.join(script_dir, "meep_orbs_song.mp3"))
        pygame.mixer.music.play(loops=0)
    except:
        pass

    score = [0]
    time_left = [31]

    score_label = tk.Label(game, text=f"Score: {score[0]}", font=("Arial", 18, "bold"), 
                           bg="#1a1a2e", fg="#00ff9f")
    score_label.pack(pady=5)

    highscore_label = tk.Label(game, text=f"High Score: {high_score[0]}", font=("Arial", 14), 
                               bg="#1a1a2e", fg="#ffd700")
    highscore_label.pack()

    def reset_high_score():
        high_score[0] = 0
        save_highscore(0)
        highscore_label.config(text="High Score: 0")

    tk.Button(game, text="Reset High Score", command=reset_high_score,
              bg="#ff4757", fg="white", font=("Arial", 11, "bold")).pack(pady=8)

    timer_label = tk.Label(game, text=f"Time: {time_left[0]}", font=("Arial", 16), 
                           bg="#1a1a2e", fg="#ff6b6b")
    timer_label.pack()

    canvas = tk.Canvas(game, width=600, height=420, bg="#0f3460", highlightthickness=0)
    canvas.pack(pady=10)

    balls = []

    def create_ball():
        x = random.randint(40, 560)
        y = random.randint(40, 380)
        size = random.randint(22, 34)
        color = random.choice(["#e94560", "#16c79a", "#ff9a3c", "#a29bfe", "#74b9ff"])
        ball = canvas.create_oval(x, y, x + size, y + size, fill=color, outline="white", width=2)
        dx = random.choice([-4, -3, -2, 2, 3, 4])
        dy = random.choice([-4, -3, -2, 2, 3, 4])
        balls.append([ball, dx, dy])

    for _ in range(8):
        create_ball()

    def move_balls():
        for ball_data in balls[:]:
            ball, dx, dy = ball_data
            canvas.move(ball, dx, dy)
            coords = canvas.coords(ball)
            if coords[0] <= 0 or coords[2] >= 600:
                ball_data[1] = -dx
            if coords[1] <= 0 or coords[3] >= 420:
                ball_data[2] = -dy
        if time_left[0] > 0:
            game.after(25, move_balls)

    def click_ball(event):
        if time_left[0] <= 0: return
        overlapping = canvas.find_overlapping(event.x-2, event.y-2, event.x+2, event.y+2)
        for item in overlapping:
            for ball_data in balls[:]:
                if ball_data[0] == item:
                    canvas.delete(item)
                    balls.remove(ball_data)
                    score[0] += 10
                    score_label.config(text=f"Score: {score[0]}")
                    create_ball()
                    return

    canvas.bind("<Button-1>", click_ball)

    def update_timer():
        if time_left[0] > 0:
            time_left[0] -= 1
            timer_label.config(text=f"Time: {time_left[0]}")
            game.after(1000, update_timer)
        else:
            pygame.mixer.music.stop()
            canvas.unbind("<Button-1>")
            if score[0] > high_score[0]:
                high_score[0] = score[0]
                save_highscore(high_score[0])
                highscore_label.config(text=f"High Score: {high_score[0]} (NEW!)")
            timer_label.config(text=f"Time's Up! Score: {score[0]}", fg="#ff4757")
            game.after(4000, lambda: (game.destroy(), open_game_hub()))

    move_balls()
    update_timer()

# ==================== HIDE AND SEEK ====================
def open_hide_and_seek_game():
    global game_window
    if game_window is not None and game_window.winfo_exists():
        game_window.destroy()

    game = tk.Toplevel()
    game.title("Hide and Seek")
    game.geometry("800x600")
    game.configure(bg="#0a0a0f")
    game.resizable(False, False)
    game_window = game

    try:
        script_dir = os.path.dirname(os.path.abspath(__file__))
        pygame.mixer.music.load(os.path.join(script_dir, "hide_and_seek_song.mp3"))
        pygame.mixer.music.play(loops=-1)
    except:
        pass

    current_round = [1]
    score = [0]
    meep_items = []
    real_meep = None

    title = tk.Label(game, text="Hide and Seek", font=("Arial", 24, "bold"), 
                     bg="#0a0a0f", fg="#ff4757")
    title.pack(pady=10)

    round_label = tk.Label(game, text="Round 1 / 3", font=("Arial", 16), 
                           bg="#0a0a0f", fg="white")
    round_label.pack()

    score_label = tk.Label(game, text="Score: 0", font=("Arial", 16), 
                           bg="#0a0a0f", fg="#ffd700")
    score_label.pack()

    canvas = tk.Canvas(game, width=750, height=450, bg="#1a1a2e", highlightthickness=0)
    canvas.pack(pady=15)

    def create_darker_meep():
        try:
            img = Image.open(os.path.join(os.path.dirname(__file__), "meep.png"))
            enhancer = ImageEnhance.Brightness(img)
            dark_img = enhancer.enhance(0.8)
            return ImageTk.PhotoImage(dark_img.resize((55, 55)))
        except:
            return None

    def get_meep_count(round_num):
        if round_num == 1:
            return 4
        elif round_num == 2:
            return 8
        else:
            return 12

    def spawn_meeps():
        nonlocal meep_items, real_meep
        meep_items.clear()
        canvas.delete("all")

        if current_round[0] == 1:
            canvas.config(bg="#2d3436")
        else:
            canvas.config(bg="#1e272e")

        total = get_meep_count(current_round[0])
        dark_photo = create_darker_meep()

        positions = []
        for _ in range(total):
            x = random.randint(60, 690)
            y = random.randint(60, 390)
            positions.append((x, y))

        for i, (x, y) in enumerate(positions):
            if i == 0:
                try:
                    img = Image.open(os.path.join(os.path.dirname(__file__), "meep.png"))
                    photo = ImageTk.PhotoImage(img.resize((55, 55)))
                    item = canvas.create_image(x, y, image=photo)
                    canvas.real_photo = photo
                    real_meep = item
                except:
                    item = canvas.create_oval(x-25, y-25, x+25, y+25, fill="#00BFFF")
                    real_meep = item
            else:
                if dark_photo:
                    item = canvas.create_image(x, y, image=dark_photo)
                    canvas.fake_photo = dark_photo
                else:
                    item = canvas.create_oval(x-25, y-25, x+25, y+25, fill="#555555")
                meep_items.append(item)

        meep_items.append(real_meep)

    def click_meep(event):
        nonlocal real_meep

        clicked = canvas.find_closest(event.x, event.y)[0]

        if clicked == real_meep:
            score[0] += 20
            score_label.config(text=f"Score: {score[0]}")

            if current_round[0] < 3:
                current_round[0] += 1
                round_label.config(text=f"Round {current_round[0]} / 3")
                game.after(600, spawn_meeps)
            else:
                start_round_3()
        else:
            show_speech_bubble("Try again!")
            game.after(900, hide_speech_bubble)

    canvas.bind("<Button-1>", click_meep)

    def start_round_3():
        canvas.unbind("<Button-1>")
        canvas.delete("all")
        canvas.config(bg="#050505")

        creepy_line = "you. must. hide.... d̵̮̂o̷͙͋ṅ̸͇'̸͉̑t̵̜́.̸̲̂ ̷͇̀g̶͓̎e̴͖̓t̶̘̐.̵̺̾ ̴̓ͅc̷̩͘a̶͍͐ȗ̶̠g̷̝̊h̴̾ͅţ̶̌.̵̖̈́."

        def speak_creepy():
            engine = pyttsx3.init()
            engine.setProperty('rate', 70)
            show_speech_bubble(creepy_line)
            engine.say(creepy_line)
            engine.runAndWait()
            hide_speech_bubble()
            game.after(1200, go_to_hiding_phase)

        threading.Thread(target=speak_creepy, daemon=True).start()

    def go_to_hiding_phase():
        game.attributes("-fullscreen", True)
        canvas.delete("all")
        canvas.config(bg="#050505")

        spots = [
            (200, 180, "Closet"),
            (400, 160, "Under Bed"),
            (600, 190, "Behind Curtain"),
            (300, 340, "Dark Corner")
        ]

        spot_rects = {}

        for x, y, name in spots:
            rect = canvas.create_rectangle(x-70, y-45, x+70, y+45, fill="#111111", outline="#444444", width=3)
            text = canvas.create_text(x, y, text=name, fill="#aaaaaa", font=("Arial", 13))
            spot_rects[rect] = name

        def choose_spot(event):
            for rect, name in spot_rects.items():
                coords = canvas.coords(rect)
                if coords[0] < event.x < coords[2] and coords[1] < event.y < coords[3]:
                    canvas.delete("all")
                    start_seeker_ai(name)
                    return

        canvas.bind("<Button-1>", choose_spot)

        tk.Label(game, text="Click where you want to hide...", font=("Arial", 18), 
                 bg="#050505", fg="#ff6b6b").place(relx=0.5, rely=0.08, anchor="center")

    def start_seeker_ai(hiding_spot):
        canvas.delete("all")
        canvas.config(bg="#0a0a0f")

        meep = canvas.create_oval(380, 280, 440, 340, fill="#00BFFF")
        spots = [(180, 140), (620, 140), (180, 380), (620, 380)]

        def check_next(index=0):
            if index >= len(spots):
                player_found()
                return

            x, y = spots[index]
            canvas.coords(meep, x-30, y-30, x+30, y+30)

            if random.random() < 0.55:
                player_found()
            else:
                game.after(1100, lambda: check_next(index + 1))

        check_next()

    def player_found():
        pygame.mixer.music.stop()
        canvas.delete("all")

        for i in range(14):
            create_bouncing_meep_window(i)

        center = tk.Toplevel()
        center.overrideredirect(True)
        center.geometry("320x180+750+350")
        center.configure(bg="#0a0a0f")

        label = tk.Label(center, text="M.E.E.P", font=("Arial", 26, "bold"), 
                         bg="#0a0a0f", fg="#ff4757")
        label.pack(expand=True)

        def jitter():
            x = 750 + random.randint(-10, 10)
            y = 350 + random.randint(-10, 10)
            center.geometry(f"+{x}+{y}")
            center.after(70, jitter)
        jitter()

        def say_final():
            engine = pyttsx3.init()
            engine.setProperty('rate', 55)
            engine.say("there is no escape, you can't hide.")
            engine.runAndWait()

        threading.Thread(target=say_final, daemon=True).start()

        game.after(9000, lambda: (center.destroy(), game.destroy(), open_game_hub()))

    def create_bouncing_meep_window(i):
        win = tk.Toplevel()
        win.overrideredirect(True)
        win.geometry(f"200x70+{80 + i*35}+{80 + i*25}")
        win.configure(bg="#ff4757")

        tk.Label(win, text="MEEP IS HERE", font=("Arial", 15, "bold"), 
                 bg="#ff4757", fg="white").pack(expand=True)

        dx = random.choice([-7, -6, 6, 7])
        dy = random.choice([-6, -5, 5, 6])

        def move():
            nonlocal dx, dy
            x = win.winfo_x() + dx
            y = win.winfo_y() + dy

            if x < 0 or x > win.winfo_screenwidth() - 200:
                dx = -dx
            if y < 0 or y > win.winfo_screenheight() - 70:
                dy = -dy

            win.geometry(f"+{x}+{y}")
            win.after(15, move)

        move()

    spawn_meeps()

# ==================== MEEP PLATFORMER ====================
def open_meep_platformer():
    messagebox.showinfo("Meep Platformer", "Coming Soon!")

# ==================== PLAY ====================
def play_game():
    global is_talking
    if is_sleeping:
        wake_up()
    if is_talking:
        return

    def say_play_line():
        engine = pyttsx3.init()
        engine.setProperty('rate', 135)
        show_yelling_image()
        show_speech_bubble("let's play some games!")
        engine.say("let's play some games!")
        engine.runAndWait()
        if is_walking:
            show_skateboard_image()
        else:
            show_normal_image()
        hide_speech_bubble()

    threading.Thread(target=say_play_line, daemon=True).start()
    open_game_hub()

def quit_meep():
    root.destroy()

# ==================== MAIN WINDOW ====================
root = tk.Tk()
root.overrideredirect(True)
root.attributes("-topmost", True)
root.configure(bg="#00BFFF")

screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
x = (screen_width // 2) - 60
y = (screen_height // 2) - 60
root.geometry(f"120x120+{x}+{y}")

try:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    img_path = os.path.join(script_dir, "meep.png")
    img = Image.open(img_path)
    meep_image = ImageTk.PhotoImage(img)
    image_label = tk.Label(root, image=meep_image, bg="#00BFFF")
    image_label.pack()
except Exception as e:
    print("Image error:", e)

def start_drag(event):
    reset_interaction()
    if is_sleeping:
        wake_up()
    if is_walking:
        return
    root.x = event.x
    root.y = event.y

def dragging(event):
    reset_interaction()
    if is_sleeping:
        wake_up()
    if is_walking:
        return

    new_x = root.winfo_x() + (event.x - root.x)
    new_y = root.winfo_y() + (event.y - root.y)

    screen_w = root.winfo_screenwidth()
    screen_h = root.winfo_screenheight()
    win_w = root.winfo_width()
    win_h = root.winfo_height()

    new_x = max(0, min(new_x, screen_w - win_w))
    new_y = max(0, min(new_y, screen_h - win_h))

    root.geometry(f"+{new_x}+{new_y}")

    if speech_bubble is not None and speech_bubble.winfo_exists():
        update_speech_bubble_position()

image_label.bind("<ButtonPress-1>", start_drag)
image_label.bind("<B1-Motion>", dragging)

def show_menu(event):
    reset_interaction()
    if is_sleeping:
        wake_up()

    menu = tk.Menu(root, tearoff=0)
    menu.add_command(label="Talk", command=talk)
    menu.add_command(label="Facts", command=show_fact)
    menu.add_command(label="Play", command=play_game)
    
    if is_walking:
        menu.add_command(label="Stop Walking", command=stop_walking)
    else:
        menu.add_command(label="Start Walking", command=start_walking)
    
    menu.add_command(label="Sleep", command=force_sleep)
    menu.add_separator()
    menu.add_command(label="About", command=show_about)
    menu.add_command(label="Quit", command=quit_meep)
    menu.post(event.x_root, event.y_root)

image_label.bind("<Button-3>", show_menu)

root.mainloop()

# Start systems

# Check for updates a few seconds after launch
root.after(3000, lambda: check_for_updates_on_startup())
root.after(5000, check_idle)
root.after(2500, start_walking)