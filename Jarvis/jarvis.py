import pyttsx3
import datetime
import speech_recognition as sr
import wikipedia
import webbrowser as wb
import os
import pyautogui
import pyjokes
import requests
import psutil
import ctypes
import json
import urllib.parse
import time
import pygetwindow as gw
import pyperclip
import asyncio
import tempfile
import pygame
import pyaudio
import struct
import math
import secrets
import string
import sys
import threading
from edge_tts import Communicate

_SKY_STATUS = "idle"
_LAST_COMMAND = ""

def _set_status(s):
    global _SKY_STATUS
    _SKY_STATUS = s

_LANG = "en"
_LANG_VOICES = {"en": "en-US-ChristopherNeural", "sw": "sw-TZ-RehemaNeural"}

_SW = {
    "Welcome back Collin, how may I help you?": "Karibu tena Collin, nikusaidie vipi?",
    "Let me look.": "Wacha niangalie.",
    "Camera not available.": "Kamera haipatikani.",
    "Vision system is not available.": "Mfumo wa kuona haupo.",
    "Reading text.": "Nasoma maandishi.",
    "No text found.": "Hakuna maandishi yaliyopatikana.",
    "I see nothing in particular.": "Sioni chochote maalum.",
    "The current time is": "Sasa ni saa",
    "The current date is": "Tarehe ya leo ni",
    "Goodbye Collin, I am always here for you.": "Kwaheri Collin, nipo hapa kwako siku zote.",
    "Going offline. Have a good day!": "Naondoka. Siku njema!",
    "I didn't understand that command.": "Sikuelewa amri yako.",
    "Sorry Collin, I didn't understand that command.": "Samahani Collin, sikuelewa amri yako.",
    "Which song would you like to play?": "Ungependa kucheza wimbo gani?",
    "Playing": "Nacheza",
    "on Spotify.": "kwenye Spotify.",
    "Let me set up your email. What is your email address?": "Wacha nisanidi barua pepe yako. Anwani yako ya barua pepe ni nini?",
    "Email configured. To send, say send email.": "Barua pepe imesanidiwa. Kutuma, sema tuma barua pepe.",
    "Please set up email first. Say set up email.": "Tafadhali sanidi barua pepe kwanza. Sema sanidi barua pepe.",
    "Who should I send it to?": "Nimtumie nani?",
    "What is the subject?": "Kichwa cha habari ni nini?",
    "What should I say?": "Niseme nini?",
    "Email sent": "Barua pepe imetumwa",
    "Could not send email.": "Haikuweza kutuma barua pepe.",
    "Could not calculate that.": "Haikuweza kuhesabu.",
    "Okay, give me your math problem and I will solve it.": "Sawa, nipe tatizo lako la hesabu nilitatue.",
    "I didn't hear any numbers.": "Sikusikia nambari zozote.",
    "The result is": "Jibu ni",
    "Vision system activated.": "Mfumo wa kuona umeamilishwa.",
    "Let's do calculation": "Nipe hesabu",
    "What apps are open": "Programu gani zimefunguliwa",
    "Open applications:": "Programu zilizofunguliwa:",
    "No open applications found.": "Hakuna programu zilizofunguliwa.",
    "Your IP address is": "Anwani yako ya IP ni",
    "Could not fetch IP address.": "Haikuweza kupata anwani ya IP.",
    "I am functioning perfectly, sir.": "Ninafanya kazi vizuri kabisa, bwana.",
    "All systems operational.": "Mifumo yote inafanya kazi.",
    "Ready to serve, as always.": "Tayari kutumikia, kama kawaida.",
    "Password generated and copied to clipboard.": "Nywila imetengenezwa na kunakiliwa.",
    "Battery is at": "Betri iko kwa",
    "percent and": "asilimia na",
    "plugged in": "imechajiwa",
    "not plugged in": "haijachajiwa",
    "Could not read battery status.": "Haikuweza kusoma hali ya betri.",
    "Could not fetch news.": "Haikuweza kupata habari.",
    "Timer set for": "Muda umewekwa kwa",
    "minutes.": "dakika.",
    "Time is up!": "Muda umekwisha!",
    "PC locked.": "Kompyuta imefungwa.",
    "Volume increased.": "Sauti imeongezeka.",
    "Volume decreased.": "Sauti imepungua.",
    "Toggled mute.": "Sauti imenyamazishwa.",
    "Here are your notes.": "Hizi ndizo noti zako.",
    "Note saved.": "Noti imehifadhiwa.",
    "No notes found.": "Hakuna noti zilizopatikana.",
    "Screenshot saved": "Picha ya skrini imehifadhiwa",
    "Opening": "Na fungua",
    "Could not open": "Haikuweza kufungua",
    "Searching Google for": "Natafuta Google kwa",
    "Searching Wikipedia...": "Natafuta Wikipedia...",
    "Wi-Fi turned on.": "Wi-Fi imewashwa.",
    "Wi-Fi turned off.": "Wi-Fi imezimwa.",
    "Internet is connected.": "Mtandao umeunganishwa.",
    "No internet connection.": "Hakuna muunganisho wa mtandao.",
    "Ping complete.": "Ping imekamilika.",
    "Running network diagnostics.": "Nafanya uchunguzi wa mtandao.",
    "New tab opened.": "Kichupo kipya kimefunguliwa.",
    "Tab closed.": "Kichupo kimefungwa.",
    "Bookmark added.": "Alamisho imeongezwa.",
    "Opening history.": "Nafungua historia.",
    "Opening terminal.": "Nafungua terminal.",
    "Opening email.": "Nafungua barua pepe.",
    "Opening maps.": "Nafungua ramani.",
    "Desktop refreshed.": "Eneo-kazi limeburudishwa.",
    "Wallpaper changed.": "Picha ya mandhari imebadilishwa.",
    "Opening Device Manager.": "Nafungua Kidhibiti cha Vifaa.",
    "Opening Registry Editor.": "Nafungua Kihariri cha Usajili.",
    "Activating work mode.": "Naamsha hali ya kazi.",
    "Activating coding mode.": "Naamsha hali ya usimbaji.",
    "Activating study mode.": "Naamsha hali ya kusoma.",
    "Activating focus mode.": "Naamsha hali ya makini.",
    "Activating gaming mode.": "Naamsha hali ya michezo.",
    "Focus mode enabled.": "Hali ya makini imewashwa.",
    "High performance mode enabled.": "Hali ya utendaji wa juu imewashwa.",
    "System is up for": "Mfumo umekuwa wazi kwa",
    "hours and": "saa na",
    "CPU is at": "CPU iko kwa",
    "percent. RAM is at": "asilimia. RAM iko kwa",
    "percent used.": "asilimia imetumika.",
    "gigabytes free.": "gigabytes zimebaki.",
    "That is your daily briefing, Collin.": "Huo ndio muhtasari wako wa kila siku, Collin.",
    "Searching for": "Natafuta",
    "Opening night light settings.": "Nafungua mipangilio ya taa ya usiku.",
    "Opening sound settings.": "Nafungua mipangilio ya sauti.",
    "Opening network settings.": "Nafungua mipangilio ya mtandao.",
    "Opening display settings.": "Nafungua mipangilio ya skrini.",
    "Could not take selfie.": "Haikuweza kupiga picha.",
    "Selfie saved to Pictures.": "Picha imehifadhiwa kwenye Picha.",
    "Typing done.": "Kuandika kumekamilika.",
    "Clipboard has:": "Ubao wa kunakili una:",
    "Clipboard is empty.": "Ubao wa kunakili hauna kitu.",
    "Clipboard cleared.": "Ubao wa kunakili umesafishwa.",
    "Minimized all windows.": "Madirisha yote yamepunguzwa.",
    "Recycle bin emptied.": "Takataka zimetupwa.",
    "Could not empty recycle bin.": "Haikuweza kutupa takataka.",
    "Opening recent files.": "Nafungua faili za hivi karibuni.",
    "Compressed": "Imebanwa",
    "Extracted": "Imefunuliwa",
    "Folder": "Folda",
    "created on desktop.": "imeundwa kwenye eneo-kazi.",
    "Could not create folder.": "Haikuweza kuunda folda.",
    "Deleted": "Ime futa",
    "Could not delete that file.": "Haikuweza kufuta faili hiyo.",
    "Moved": "Imehamishwa",
    "Copied": "Imenakiliwa",
    "Could not move file.": "Haikuweza kuhamisha faili.",
    "Could not copy file.": "Haikuweza kunakili faili.",
    "Could not send email.": "Haikuweza kutuma barua pepe.",
    "Could not fetch weather.": "Haikuweza kupata hali ya hewa.",
    "Opening router settings.": "Nafungua mipangilio ya router.",
    "Checking for updates...": "Naangalia masasisho...",
    "Zip file extracted.": "Faili la ZIP limefunuliwa.",
    "Folder compressed.": "Folda imebanwa.",
    "Let me set up your email.": "Wacha nisanidi barua pepe yako.",
    "Nimebadilisha lugha hadi Kiswahili.": "Nimebadilisha lugha hadi Kiswahili.",
    "Switched to English.": "Switched to English.",
    "Switching windows.": "Nabadilisha madirisha.",
    "Window maximized.": "Dirisha limekuzwa.",
    "What should I rename?": "Nibadilishe jina la nini?",
    "What is the new name?": "Jina jipya ni nini?",
    "Renamed.": "Jina limebadilishwa.",
    "Organizing downloads.": "Napanga upakuaji.",
    "Opening PowerPoint.": "Na fungua PowerPoint.",
    "Printing.": "Nachapisha.",
    "CPU is at": "CPU iko kwa",
    "percent. RAM is at": "asilimia. RAM iko kwa",
    "total.": "jumla.",
    "Disk space:": "Nafasi ya diski:",
    "Generating boilerplate code.": "Naunda mfumo wa msingi.",
    "Creating Vite project.": "Naunda mradi wa Vite.",
    "Backing up files.": "Nahifadhi faili.",
    "Reminder set for": "Ukumbusho umewekwa kwa",
    "Reminder:": "Ukumbusho:",
    "Playing video.": "Nacheza video.",
    "Stopped.": "Imesimamishwa.",
    "Timer cancelled.": "Muda umeghairiwa.",
    "Reminder cancelled.": "Ukumbusho umeghairiwa.",
    "Everything stopped.": "Kila kitu kimesimamishwa.",
}

_PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, _PROJECT_ROOT)

import blind_assistant.config
sys.path.insert(0, os.path.join(_PROJECT_ROOT, "blind_assistant"))
from main import VisionEngine

pygame.mixer.init()

engine_fallback = pyttsx3.init()
engine_fallback.setProperty('rate', 160)

def speak(text) -> None:
    _set_status("speaking")
    if _LANG == "sw":
        text = _SW.get(text, text)
    try:
        asyncio.run(_speak_async(text))
    except Exception:
        engine_fallback.say(text)
        engine_fallback.runAndWait()
    _set_status("idle")

async def _speak_async(text):
    voice = _LANG_VOICES.get(_LANG, "en-US-ChristopherNeural")
    tts = Communicate(text, voice, rate="+10%")
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as f:
        await tts.save(f.name)
        tmp = f.name
    pygame.mixer.music.load(tmp)
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        await asyncio.sleep(0.05)
    pygame.mixer.music.unload()
    try:
        os.unlink(tmp)
    except:
        pass


def tell_time() -> None:
    """Tells the current time."""
    current_time = datetime.datetime.now().strftime("%I:%M:%S %p")
    speak("The current time is")
    speak(current_time)
    print("The current time is", current_time)


def date() -> None:
    """Tells the current date."""
    now = datetime.datetime.now()
    speak("The current date is")
    speak(f"{now.day} {now.strftime('%B')} {now.year}")
    print(f"The current date is {now.day}/{now.month}/{now.year}")


def wishme() -> None:
    """Greets the user."""
    speak("Welcome back Collin, how may I help you?")
    print("Welcome back Collin, how may I help you?")


def screenshot() -> None:
    """Takes a screenshot and saves it."""
    img = pyautogui.screenshot()
    img_path = os.path.expanduser("~\\Pictures\\screenshot.png")
    img.save(img_path)
    speak(f"Screenshot saved as {img_path}.")
    print(f"Screenshot saved as {img_path}.")

vosk_model = None
try:
    vosk_model = vosk.Model("Jarvis/vosk-model-sm-en")
except Exception:
    pass

def _rms(data):
    count = len(data) // 2
    if count == 0:
        return 0
    samples = struct.unpack(f"<{count}h", data[:count*2])
    s = sum(sample * sample for sample in samples)
    return int(math.sqrt(s / count))

def takecommand() -> str:
    """Takes microphone input from the user and returns it as text."""
    result = _recognize_google()
    if result:
        return result
    if vosk_model:
        return _recognize_vosk()
    return None


def _recognize_vosk() -> str:
    _set_status("listening")
    p = pyaudio.PyAudio()
    stream = p.open(format=pyaudio.paInt16, channels=1, rate=16000,
                    input=True, frames_per_buffer=4000)
    print("Listening (Vosk)...")
    speech_detected = False
    frames = []
    for _ in range(40):
        data = stream.read(4000, exception_on_overflow=False)
        rms = _rms(data)
        if rms > 20:
            speech_detected = True
        if speech_detected:
            frames.append(data)
    stream.stop_stream()
    stream.close()
    p.terminate()

    if not speech_detected:
        return None

    audio_bytes = b"".join(frames)
    rec = vosk.KaldiRecognizer(vosk_model, 16000)
    if rec.AcceptWaveform(audio_bytes):
        result = json.loads(rec.Result())
        text = result.get("text", "").strip().lower()
        if text:
            print(f"You: {text}")
            return text
    partial = json.loads(rec.PartialResult())
    text = partial.get("partial", "").strip().lower()
    if text:
        print(f"You: {text}")
        return text
    return None


def _recognize_google() -> str:
    _set_status("listening")
    r = sr.Recognizer()
    r.dynamic_energy_threshold = True
    r.energy_threshold = 400
    r.pause_threshold = 0.6
    for attempt in range(2):
        try:
            with sr.Microphone() as src:
                if attempt == 0:
                    r.adjust_for_ambient_noise(src, duration=0.5)
                print("Listening..." if attempt == 0 else "Listening again...")
                audio = r.listen(src, timeout=10, phrase_time_limit=8)
        except sr.WaitTimeoutError:
            continue
        except Exception:
            continue
        try:
            lang_code = "sw" if _LANG == "sw" else "en-US"
            query = r.recognize_google(audio, language=lang_code)
            if query and query.strip():
                print(f"You: {query}")
                return query.lower()
        except sr.UnknownValueError:
            print("[Not understood]")
            continue
        except sr.RequestError as e:
            print(f"[API: {e}]")
            return None
        except Exception as e:
            print(f"[Error: {e}]")
            continue
    return None

def play_music(song_name=None) -> None:
    """Searches and plays a song on Spotify."""
    if not song_name:
        speak("Which song would you like to play?")
        print("Which song would you like to play?")
        song_name = takecommand()
        if not song_name:
            return
    speak(f"Playing {song_name} on Spotify.")
    query = song_name.replace(" ", "%20")
    try:
        import win32com.client
        wb.open(f"spotify:search:{query}")
        time.sleep(6)
        wins = gw.getWindowsWithTitle("Spotify")
        if not wins:
            speak("Spotify not found.")
            return
        wins[0].activate()
        time.sleep(2)
        shell = win32com.client.Dispatch("WScript.Shell")
        shell.AppActivate(wins[0].title)
        time.sleep(1)
        shell.SendKeys("{TAB 4}")
        time.sleep(0.5)
        shell.SendKeys("{ENTER}")
        print(f"[Spotify] Now playing: {song_name}")
    except Exception as e:
        print(f"[Spotify error] {e}")

def set_name() -> None:
    """Sets a new name for the assistant."""
    speak("What would you like to name me?")
    name = takecommand()
    if name:
        with open("assistant_name.txt", "w") as file:
            file.write(name)
        speak(f"Alright, I will be called {name} from now on.")
    else:
        speak("Sorry, I couldn't catch that.")

def load_name() -> str:
    """Loads the assistant's name from a file, or uses a default name."""
    try:
        with open("assistant_name.txt", "r") as file:
            return file.read().strip()
    except FileNotFoundError:
        return "Sky"  # Default name


def search_wikipedia(query):
    """Searches Wikipedia and returns a summary."""
    try:
        speak("Searching Wikipedia...")
        result = wikipedia.summary(query, sentences=2)
        speak(result)
        print(result)
    except wikipedia.exceptions.DisambiguationError:
        speak("Multiple results found. Please be more specific.")
    except Exception:
        speak("I couldn't find anything on Wikipedia.")


def open_app(app_name: str) -> None:
    """Opens a specified application."""
    apps = {
        "notepad": "notepad",
        "calculator": "calc",
        "cmd": "cmd",
        "command prompt": "cmd",
        "paint": "mspaint",
        "chrome": "chrome",
        "google chrome": "chrome",
        "discord": "discord",
        "spotify": "spotify",
        "vscode": "code",
        "vs code": "code",
        "virtual studio": "code",
        "virtual studio code": "code",
        "visual studio": "devenv",
        "visual studio code": "code",
        "control panel": "control",
        "task manager": "taskmgr",
        "file explorer": "explorer",
        "camera": "microsoft.windows.camera:",
        "calendar": "outlookcal:",
        "settings": "ms-settings:",
        "snipping tool": "SnippingTool",
        "word": "WINWORD",
        "microsoft word": "WINWORD",
        "excel": "EXCEL",
        "microsoft excel": "EXCEL",
        "powerpoint": "POWERPNT",
        "microsoft powerpoint": "POWERPNT",
        "edge": "msedge",
        "microsoft edge": "msedge",
        "firefox": "firefox",
        "mozilla firefox": "firefox",
        "outlook": "OUTLOOK",
        "microsoft outlook": "OUTLOOK",
        "teams": "Teams",
        "microsoft teams": "Teams",
        "claude": "https://claude.ai",
        "chatgpt": "https://chat.openai.com",
        "chat gpt": "https://chat.openai.com",
        "gemini": "https://gemini.google.com",
        "copilot": "https://copilot.microsoft.com",
        "perplexity": "https://perplexity.ai",
        "deepseek": "https://chat.deepseek.com",
        "github": "https://github.com",
        "stackoverflow": "https://stackoverflow.com",
        "reddit": "https://reddit.com",
        "whatsapp": "https://web.whatsapp.com",
        "gmail": "https://mail.google.com",
        "drive": "https://drive.google.com",
        "translate": "https://translate.google.com",
        "pinterest": "https://pinterest.com",
        "telegram": "Telegram",
        "slack": "slack",
        "zoom": "Zoom",
        "skype": "skype",
        "vlc": "vlc",
        "vlc media player": "vlc",
        "obsidian": "obsidian",
        "notion": "notion",
        "figma": "figma",
        "postman": "postman",
        "docker": "docker",
        "mysql": "mysql",
        "mongodb compass": "mongodb-compass",
        "android studio": "studio64",
        "intellij": "idea64",
        "pycharm": "pycharm64",
        "sublime text": "sublime_text",
        "atom": "atom",
        "thunderbird": "thunderbird",
        "adobe": "photoshop",
        "photoshop": "photoshop",
        "illustrator": "illustrator",
    }
    exe = apps.get(app_name)
    if exe:
        if exe.startswith("http"):
            wb.open(exe)
            speak(f"Opening {app_name}.")
        else:
            try:
                os.startfile(exe)
                speak(f"Opening {app_name}.")
            except Exception:
                os.system(f"start {exe}")
                speak(f"Opening {app_name}.")
    else:
        speak(f"Sorry, I don't know how to open {app_name}.")


def search_google(query: str) -> None:
    """Searches Google for the given query."""
    search_url = f"https://www.google.com/search?q={urllib.parse.quote(query)}"
    wb.open(search_url)
    speak(f"Searching Google for {query}.")


def volume_up() -> None:
    pyautogui.press("volumeup", presses=5)
    speak("Volume increased.")


def volume_down() -> None:
    pyautogui.press("volumedown", presses=5)
    speak("Volume decreased.")


def mute_volume() -> None:
    pyautogui.press("volumemute")
    speak("Toggled mute.")


def lock_pc() -> None:
    ctypes.windll.user32.LockWorkStation()
    speak("PC locked.")


def get_ip() -> None:
    try:
        ip = requests.get("https://api.ipify.org", timeout=5).text
        speak(f"Your IP address is {ip}")
        print(f"IP Address: {ip}")
    except Exception:
        speak("Could not fetch IP address.")


notepad_file = os.path.expanduser("~\\Documents\\jarvis_notes.txt")


def take_note() -> None:
    speak("What should I remember?")
    note = takecommand()
    if note:
        with open(notepad_file, "a") as f:
            f.write(f"{datetime.datetime.now()}: {note}\n")
        speak("Note saved.")


def show_notes() -> None:
    if os.path.exists(notepad_file):
        with open(notepad_file, "r") as f:
            notes = f.read()
        if notes.strip():
            speak("Here are your notes.")
            print(notes)
        else:
            speak("No notes found.")
    else:
        speak("No notes found.")


def close_app(app_name: str) -> None:
    """Closes an application by name."""
    processes = {
        "notepad": "notepad.exe",
        "calculator": "calculator.exe",
        "chrome": "chrome.exe",
        "google chrome": "chrome.exe",
        "edge": "msedge.exe",
        "firefox": "firefox.exe",
        "spotify": "spotify.exe",
        "discord": "discord.exe",
        "vscode": "code.exe",
        "cmd": "cmd.exe",
        "paint": "mspaint.exe",
        "word": "WINWORD.EXE",
        "excel": "EXCEL.EXE",
        "powerpoint": "POWERPNT.EXE",
        "task manager": "Taskmgr.exe",
        "telegram": "Telegram.exe",
        "slack": "slack.exe",
        "zoom": "Zoom.exe",
        "skype": "skype.exe",
        "vlc": "vlc.exe",
        "vlc media player": "vlc.exe",
        "obsidian": "Obsidian.exe",
        "notion": "Notion.exe",
        "figma": "Figma.exe",
        "postman": "Postman.exe",
        "docker": "Docker Desktop.exe",
        "thunderbird": "thunderbird.exe",
        "adobe": "Photoshop.exe",
        "photoshop": "Photoshop.exe",
        "illustrator": "Illustrator.exe",
        "sublime text": "sublime_text.exe",
        "atom": "atom.exe",
    }
    proc = processes.get(app_name, f"{app_name}.exe")
    try:
        os.system(f"taskkill /f /im {proc} >nul 2>&1")
        speak(f"Closed {app_name}.")
    except Exception:
        speak(f"Could not close {app_name}.")


def battery_status() -> None:
    battery = psutil.sensors_battery()
    if battery:
        percent = battery.percent
        plugged = "plugged in" if battery.power_plugged else "not plugged in"
        speak(f"Battery is at {percent} percent and {plugged}.")
        print(f"Battery: {percent}%, {plugged}")
    else:
        speak("Could not read battery status.")


def minimize_all() -> None:
    pyautogui.hotkey("win", "d")
    speak("Minimized all windows.")


def empty_recycle_bin() -> None:
    speak("Are you sure you want to empty the recycle bin?")
    confirm = takecommand()
    if not confirm or not ("yes" in confirm or "yeah" in confirm or "sure" in confirm):
        speak("Operation cancelled.")
        return
    try:
        ctypes.windll.shell32.SHEmptyRecycleBinW(None, None, 0)
        speak("Recycle bin emptied.")
    except Exception:
        speak("Could not empty recycle bin.")


def tell_news() -> None:
    try:
        resp = requests.get("https://news.google.com/rss?hl=en-US&gl=US&ceid=US:en", timeout=5, headers={"User-Agent": "Mozilla/5.0"})
        if resp.status_code == 200:
            import xml.etree.ElementTree as ET
            root = ET.fromstring(resp.content)
            items = root.findall(".//item")[:5] or root.findall(".//{http://www.w3.org/2005/Atom}entry")[:5]
            if items:
                speak("Here are the top headlines.")
                for item in items:
                    title = item.find("title")
                    if title is None:
                        title = item.find("{http://www.w3.org/2005/Atom}title")
                    if title is not None and title.text:
                        speak(title.text)
                        print(title.text)
                return
        speak("Could not fetch news.")
    except Exception:
        speak("Could not fetch news.")


def system_info() -> None:
    """Reports CPU, RAM, and disk usage."""
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory()
    disk = psutil.disk_usage("/")
    msg = f"CPU is at {cpu} percent. RAM is at {ram.percent} percent, {ram.available // (1024**3)} gigabytes free. Disk is at {disk.percent} percent used."
    speak(msg)
    print(msg)


def full_pc_analysis() -> None:
    """Comprehensive PC analysis - specs, usage, health."""
    import platform
    lines = []
    lines.append("=== FULL SYSTEM ANALYSIS ===")

    # OS
    os_info = f"{platform.system()} {platform.release()} {platform.version()}"
    lines.append(f"OS: {os_info}")
    print(f"OS: {os_info}")

    # CPU
    cpu_phys = psutil.cpu_count(logical=False) or "N/A"
    cpu_log = psutil.cpu_count(logical=True)
    cpu_freq = psutil.cpu_freq()
    cpu_perc = psutil.cpu_percent(interval=0.5)
    cpu_info = f"CPU: {platform.processor()} | {cpu_phys} cores, {cpu_log} threads | {cpu_perc}% used"
    if cpu_freq:
        cpu_info += f" | {cpu_freq.current:.0f} MHz"
    lines.append(cpu_info)
    print(cpu_info)

    # RAM
    ram = psutil.virtual_memory()
    ram_total = ram.total // (1024**3)
    ram_used = ram.used // (1024**3)
    ram_free = ram.available // (1024**3)
    ram_info = f"RAM: {ram_total}GB total | {ram_used}GB used ({ram.percent}%) | {ram_free}GB free"
    lines.append(ram_info)
    print(ram_info)

    # Disks
    lines.append("Disks:")
    print("Disks:")
    for part in psutil.disk_partitions():
        try:
            usage = psutil.disk_usage(part.mountpoint)
            total = usage.total // (1024**3)
            used = usage.used // (1024**3)
            free = usage.free // (1024**3)
            d = f"  {part.device} ({part.mountpoint}) - {total}GB total, {used}GB used, {free}GB free ({usage.percent}%)"
            lines.append(d)
            print(d)
        except:
            pass

    # GPU
    try:
        import subprocess
        gpu_out = subprocess.run(["wmic", "path", "win32_videocontroller", "get", "name"], capture_output=True, text=True, timeout=3)
        gpu_lines = [l.strip() for l in gpu_out.stdout.split("\n") if l.strip() and "Name" not in l]
        if gpu_lines:
            gpu_info = f"GPU: {', '.join(gpu_lines)}"
            lines.append(gpu_info)
            print(gpu_info)
    except:
        pass

    # Network
    net = psutil.net_io_counters()
    sent = net.bytes_sent // (1024**2)
    recv = net.bytes_recv // (1024**2)
    net_info = f"Network: {sent}MB sent, {recv}MB received this session"
    lines.append(net_info)
    print(net_info)

    # Battery
    battery = psutil.sensors_battery()
    if battery:
        bat_info = f"Battery: {battery.percent}% {'(plugged in)' if battery.power_plugged else '(on battery)'}"
        lines.append(bat_info)
        print(bat_info)

    # Uptime
    uptime_sec = time.time() - psutil.boot_time()
    hours = int(uptime_sec // 3600)
    mins = int((uptime_sec % 3600) // 60)
    up_info = f"Uptime: {hours}h {mins}m"
    lines.append(up_info)
    print(up_info)

    # Top processes by memory
    procs = sorted(psutil.process_iter(["name", "memory_percent"]), key=lambda p: p.info["memory_percent"] or 0, reverse=True)[:5]
    proc_names = [p.info["name"] for p in procs if p.info["name"]]
    proc_info = f"Top memory users: {', '.join(proc_names)}"
    lines.append(proc_info)
    print(proc_info)

    # Speak summary (key points only)
    c_disk = psutil.disk_usage("C:\\")
    summary = f"System analysis complete. {os_info.split()[0]} {platform.release()}, {cpu_phys} core CPU at {cpu_perc} percent, {ram_total} gigs RAM at {ram.percent} percent, C drive at {c_disk.percent} percent used."
    speak(summary)

    # Log full report
    log_path = os.path.expanduser("~\\Desktop\\sky_pc_analysis.txt")
    with open(log_path, "w") as f:
        f.write("\n".join(lines))
    speak(f"Full report saved to desktop as sky_pc_analysis.txt.")


def list_files(path: str = ".") -> None:
    """Lists files in a directory."""
    try:
        files = os.listdir(os.path.expanduser(path))
        names = [f for f in files if not f.startswith(".")][:15]
        msg = f"Files: {', '.join(names)}"
        speak(msg)
        print(msg)
    except Exception:
        speak("Could not list that directory.")


def open_folder(path: str) -> None:
    """Opens a folder in File Explorer."""
    try:
        os.startfile(os.path.expanduser(path))
        speak(f"Opening {path}.")
    except Exception:
        speak("Could not open that folder.")


_TIMER_CANCEL = threading.Event()

def set_timer(minutes: int) -> None:
    """Sets a timer for given minutes in background thread."""
    _TIMER_CANCEL.clear()
    speak(f"Timer set for {minutes} minutes.")
    def _wait():
        if _TIMER_CANCEL.wait(timeout=minutes * 60):
            return  # cancelled
        speak("Time is up!")
    t = threading.Thread(target=_wait, daemon=True)
    t.start()

def stop_timer():
    _TIMER_CANCEL.set()
    speak("Timer cancelled.")


def calculate(expression: str) -> None:
    """Evaluates a math expression."""
    try:
        cleaned = expression.replace("x", "*").replace("×", "*").replace("÷", "/").replace("X", "*")
        result = eval(cleaned, {"__builtins__": {}}, {"sqrt": __import__("math").sqrt, "abs": abs, "round": round, "pow": pow})
        speak(f"The result is {result}")
        print(f"{expression} = {result}")
    except Exception:
        speak("Could not calculate that.")

def do_calculation():
    speak("Okay, give me your math problem and I will solve it.")
    print("[Listening for math problem...]")
    problem = takecommand()
    if problem:
        calculate(problem)
    else:
        speak("I didn't hear any numbers.")


def generate_password(length: int = 12) -> None:
    """Generates a random password of given length."""
    chars = string.ascii_letters + string.digits + string.punctuation
    pw = "".join(secrets.choice(chars) for _ in range(length))
    pyperclip.copy(pw)
    speak(f"Password generated and copied to clipboard.")
    print(f"Password: {pw}")


def clipboard_get() -> None:
    """Reads and speaks the clipboard content."""
    try:
        text = pyperclip.paste()
        if text:
            speak(f"Clipboard has: {text[:200]}")
        else:
            speak("Clipboard is empty.")
    except Exception:
        speak("Could not read clipboard.")


def media_stop() -> None:
    pyautogui.press("stop")
    speak("Stopped.")

def media_play_pause() -> None:
    pyautogui.press("playpause")
    speak("Toggled play pause.")


def media_next() -> None:
    pyautogui.press("nexttrack")
    speak("Next track.")


def media_previous() -> None:
    pyautogui.press("prevtrack")
    speak("Previous track.")


def brightness_up() -> None:
    pyautogui.press("brightnessup", presses=3)


def brightness_down() -> None:
    pyautogui.press("brightnessdown", presses=3)


def type_text(text: str) -> None:
    """Types the given text using the keyboard."""
    pyautogui.write(text, interval=0.05)
    speak("Typing done.")


def list_processes() -> None:
    """Lists top 10 processes by CPU usage."""
    procs = sorted(psutil.process_iter(["name", "cpu_percent"]), key=lambda p: p.info["cpu_percent"] or 0, reverse=True)[:10]
    names = [p.info["name"] for p in procs if p.info["name"]]
    msg = f"Top processes: {', '.join(names)}"
    speak(msg)
    print(msg)

def list_open_apps():
    """Lists visible application windows currently open."""
    try:
        windows = gw.getAllWindows()
        apps = []
        for w in windows:
            title = w.title.strip()
            if title and w.visible and title not in ("", "Settings", "Microsoft Text Input Application", "Calculator"):
                apps.append(title)
        apps = list(dict.fromkeys(apps))[:12]
        if apps:
            msg = "Open applications: " + ", ".join(apps)
            speak(msg)
            print(msg)
        else:
            speak("No open applications found.")
    except Exception:
        speak("Could not list open applications.")


def kill_process(name: str) -> None:
    """Kills a process by name."""
    try:
        os.system(f"taskkill /f /im {name}.exe >nul 2>&1")
        speak(f"Killed {name}.")
    except Exception:
        speak(f"Could not kill {name}.")


def system_uptime() -> None:
    uptime_sec = time.time() - psutil.boot_time()
    hours = int(uptime_sec // 3600)
    mins = int((uptime_sec % 3600) // 60)
    msg = f"System has been up for {hours} hours and {mins} minutes."
    speak(msg)
    print(msg)


def get_weather(city: str) -> None:
    """Gets weather for a city using wttr.in."""
    try:
        resp = requests.get(f"https://wttr.in/{urllib.parse.quote(city)}?format=%C+%t", timeout=5)
        if resp.status_code == 200:
            msg = f"Weather in {city}: {resp.text}"
            speak(msg)
            print(msg)
        else:
            speak("Could not get weather.")
    except Exception:
        speak("Could not get weather.")


def empty_clipboard() -> None:
    pyperclip.copy("")
    speak("Clipboard cleared.")


def open_recent_files() -> None:
    os.startfile("shell:recent")
    speak("Opening recent files.")


def connect_wifi(ssid: str) -> None:
    """Connects to a WiFi network."""
    try:
        os.system(f'netsh wlan connect name="{ssid}" >nul 2>&1')
        speak(f"Connecting to {ssid}.")
    except Exception:
        speak("Could not connect to WiFi.")


def list_wifi() -> None:
    """Lists available WiFi networks."""
    try:
        result = os.popen("netsh wlan show networks").read()
        networks = [line.split(":")[1].strip() for line in result.split("\n") if "SSID" in line and "BSSID" not in line][:8]
        if networks:
            msg = f"Available networks: {', '.join(networks)}"
            speak(msg)
            print(msg)
        else:
            speak("No networks found.")
    except Exception:
        speak("Could not scan networks.")


def open_folder_quick(folder: str) -> None:
    """Opens common Windows folders."""
    paths = {
        "downloads": os.path.expanduser("~\\Downloads"),
        "documents": os.path.expanduser("~\\Documents"),
        "pictures": os.path.expanduser("~\\Pictures"),
        "music": os.path.expanduser("~\\Music"),
        "videos": os.path.expanduser("~\\Videos"),
        "desktop": os.path.expanduser("~\\Desktop"),
        "this pc": "shell:MyComputerFolder",
        "drive c": "C:\\",
    }
    target = paths.get(folder)
    if not target:
        speak(f"Don't know folder {folder}.")
        return
    try:
        os.startfile(target)
        speak(f"Opening {folder}.")
    except Exception:
        speak(f"Could not open {folder}.")


def scroll(direction: str = "down") -> None:
    """Scrolls the page up or down."""
    clicks = 3
    if direction == "up":
        pyautogui.scroll(clicks)
    else:
        pyautogui.scroll(-clicks)


def mouse_click(button: str = "left") -> None:
    """Clicks the mouse."""
    pyautogui.click(button=button)
    speak(f"{button} click.")


def move_mouse(x: int = 0, y: int = 0) -> None:
    """Moves the mouse cursor by offset."""
    pyautogui.moveRel(x, y)


def open_maps(location: str = "") -> None:
    """Opens Google Maps, optionally to a location."""
    if location:
        wb.open(f"https://www.google.com/maps/search/{urllib.parse.quote(location)}")
        speak(f"Searching {location} on maps.")
    else:
        wb.open("https://www.google.com/maps")
        speak("Opening Google Maps.")


def open_email() -> None:
    """Opens the default mail app."""
    os.startfile("mailto:")
    speak("Opening email.")

# ── Email Sending ──────────────────────────────────────────────────
_EMAIL_CONFIG_PATH = os.path.join(os.path.expanduser("~"), "collin_email.json")

def _load_email_config():
    try:
        with open(_EMAIL_CONFIG_PATH) as f:
            return json.load(f)
    except:
        return {}

def _save_email_config(config):
    with open(_EMAIL_CONFIG_PATH, "w") as f:
        json.dump(config, f)

def setup_email():
    speak("Let me set up your email. What is your email address?")
    addr = takecommand()
    if not addr: return
    speak("What is your app password?")
    pwd = takecommand()
    if not pwd: return
    cfg = _load_email_config()
    cfg["email"] = addr.replace(" at ", "@").replace(" dot ", ".").replace(" ", "").lower()
    cfg["password"] = pwd.replace(" ", "")
    _save_email_config(cfg)
    speak("Email configured. To send, say send email.")

def send_email():
    cfg = _load_email_config()
    if not cfg.get("email") or not cfg.get("password"):
        speak("Please set up email first. Say set up email.")
        return
    import smtplib, email.message
    speak("Who should I send it to?")
    to_raw = takecommand()
    if not to_raw: return
    to = to_raw.replace(" at ", "@").replace(" dot ", ".").replace(" ", "").lower()
    speak("What is the subject?")
    subject = takecommand()
    if not subject: return
    speak("What should I say?")
    body = takecommand()
    if not body: return
    try:
        msg = email.message.EmailMessage()
        msg["From"] = cfg["email"]
        msg["To"] = to
        msg["Subject"] = subject
        msg.set_content(body)
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(cfg["email"], cfg["password"])
        server.send_message(msg)
        server.quit()
        speak(f"Email sent to {to}.")
    except Exception as e:
        speak(f"Could not send email. {e}")


def search_youtube(query: str) -> None:
    """Searches YouTube for a video."""
    wb.open(f"https://www.youtube.com/results?search_query={urllib.parse.quote(query)}")
    speak(f"Searching YouTube for {query}.")


def play_youtube(query: str) -> None:
    """Searches and autoplays a YouTube video using Selenium."""
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.chrome.options import Options
    opts = Options()
    opts.add_argument("--autoplay-policy=no-user-gesture-required")
    driver = webdriver.Chrome(options=opts)
    url = f"https://www.youtube.com/results?search_query={urllib.parse.quote(query)}"
    driver.get(url)
    time.sleep(3)
    try:
        video = driver.find_element(By.CSS_SELECTOR, "a#video-title")
        video.click()
    except Exception:
        pass
    speak(f"Playing {query} on YouTube.")


def open_github(repo: str = "") -> None:
    """Opens GitHub, optionally a specific repo."""
    if repo:
        wb.open(f"https://github.com/{repo}")
        speak(f"Opening {repo} on GitHub.")
    else:
        wb.open("https://github.com")
        speak("Opening GitHub.")


def toggle_night_light() -> None:
    """Toggles Windows night light."""
    os.system("start ms-settings:nightlight")
    speak("Opening night light settings.")


def open_network_settings() -> None:
    """Opens network settings."""
    os.system("start ms-settings:network")
    speak("Opening network settings.")


def open_sound_settings() -> None:
    """Opens sound settings."""
    os.system("start ms-settings:sound")
    speak("Opening sound settings.")


def open_printer_settings() -> None:
    """Opens printers and scanners settings."""
    os.system("start ms-settings:printers")
    speak("Opening printer settings.")


def open_display_settings() -> None:
    """Opens display settings."""
    os.system("start ms-settings:display")
    speak("Opening display settings.")


def check_mic() -> None:
    """Tests and speaks the microphone name."""
    try:
        mic = sr.Microphone()
        name = mic.device_index
        names = sr.Microphone.list_microphone_names()
        if name is not None and name < len(names):
            speak(f"Using microphone: {names[name]}")
        else:
            speak("Microphone found.")
    except Exception:
        speak("No microphone detected.")


def send_keys(text: str) -> None:
    """Types text and presses Enter."""
    pyautogui.write(text)
    pyautogui.press("enter")


def open_command(command: str) -> None:
    """Runs a Windows command or opens a URL."""
    if command.startswith("http"):
        wb.open(command)
    else:
        os.system(f"start {command}")


def take_selfie() -> None:
    """Captures a photo from the webcam."""
    try:
        import cv2
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            speak("Could not open camera.")
            return
        for _ in range(10):
            cap.read()
        ret, frame = cap.read()
        if ret:
            path = os.path.expanduser("~\\Pictures\\selfie.png")
            cv2.imwrite(path, frame)
            speak("Selfie saved to Pictures.")
        cap.release()
        cv2.destroyAllWindows()
    except ImportError:
        speak("OpenCV not installed for camera capture.")
    except Exception:
        speak("Could not take selfie.")

def open_word_and_type():
    """Opens MS Word, types content, saves with custom name."""
    try:
        speak("Opening Microsoft Word.")
        os.startfile("WINWORD")
        time.sleep(5)
        speak("What should I type?")
        content = takecommand()
        if not content:
            return
        pyautogui.write(content, interval=0.03)
        speak("What should I save the document as?")
        filename = takecommand()
        if not filename:
            return
        pyautogui.hotkey("ctrl", "s")
        time.sleep(2)
        pyautogui.hotkey("ctrl", "a")
        pyautogui.write(filename, interval=0.05)
        time.sleep(0.5)
        pyautogui.press("enter")
        time.sleep(1)
        speak(f"Document saved as {filename}.")
    except Exception as e:
        speak(f"Could not complete. {e}")

def write_in_word():
    """Types spoken text into the active Word document."""
    speak("What should I write?")
    content = takecommand()
    if content:
        pyautogui.write(content, interval=0.03)
        speak("Done.")

def save_word():
    """Saves the active Word document with a custom name."""
    speak("What should I save the document as?")
    filename = takecommand()
    if not filename:
        return
    pyautogui.hotkey("ctrl", "s")
    time.sleep(2)
    pyautogui.hotkey("ctrl", "a")
    pyautogui.write(filename, interval=0.05)
    time.sleep(0.5)
    pyautogui.press("enter")
    time.sleep(1)
    speak(f"Document saved as {filename}.")


# ── Vision Engine (blind_assistant as eyes) ──────────────────────────
_vision_engine = None

def _ensure_vision():
    global _vision_engine
    if _vision_engine is not None and _vision_engine.ready:
        return True
    try:
        if _vision_engine is None:
            _vision_engine = VisionEngine()
        if _vision_engine.start():
            print("[Vision engine running in background]")
            return True
        _vision_engine = None
        return False
    except Exception as e:
        print(f"[Vision init error: {e}]")
        _vision_engine = None
        return False

def use_eyes():
    if not _ensure_vision():
        speak("Camera not available.")
        return
    speak("Let me look.")
    desc = _vision_engine.describe_scene()
    speak(desc)
    print(f"[Scene] {desc}")

def read_text_from_camera():
    if not _ensure_vision():
        speak("Camera not available.")
        return
    speak("Reading text.")
    text = _vision_engine.read_text()
    speak(text)
    print(f"[OCR] {text}")

def init_vision_background():
    _ensure_vision()

# ── File Management ────────────────────────────────────────────────
def create_folder():
    speak("What should I name the folder?")
    name = takecommand()
    if name:
        try:
            path = os.path.expanduser(f"~\\Desktop\\{name}")
            os.makedirs(path, exist_ok=True)
            speak(f"Folder {name} created on desktop.")
        except Exception:
            speak("Could not create folder.")

def delete_file():
    speak("Which file should I delete?")
    name = takecommand()
    if name:
        speak(f"Are you sure you want to delete {name}?")
        confirm = takecommand()
        if confirm and ("yes" in confirm or "yeah" in confirm or "sure" in confirm):
            try:
                os.remove(os.path.expanduser(f"~\\Desktop\\{name}"))
                speak(f"Deleted {name}.")
            except Exception:
                speak("Could not delete that file.")
        else:
            speak("Delete cancelled.")

def move_file():
    speak("Which file should I move?")
    file = takecommand()
    if file:
        speak("Where should I move it?")
        dest = takecommand()
        if dest:
            try:
                src = os.path.expanduser(f"~\\Desktop\\{file}")
                dst = os.path.expanduser(f"~\\{dest}\\{file}")
                os.rename(src, dst)
                speak(f"Moved {file} to {dest}.")
            except Exception:
                speak("Could not move file.")

def copy_file():
    speak("Which file should I copy?")
    file = takecommand()
    if file:
        speak("Where should I copy it to?")
        dest = takecommand()
        if dest:
            try:
                import shutil
                src = os.path.expanduser(f"~\\Desktop\\{file}")
                dst = os.path.expanduser(f"~\\{dest}\\{file}")
                shutil.copy2(src, dst)
                speak(f"Copied {file} to {dest}.")
            except Exception:
                speak("Could not copy file.")

def find_files_by_type(ext, label):
    try:
        import glob
        files = glob.glob(os.path.expanduser(f"~\\**\\*.{ext}"), recursive=True)[:10]
        if files:
            names = [os.path.basename(f) for f in files]
            speak(f"Found {len(files)} {label}: {', '.join(names)}")
        else:
            speak(f"No {label} found.")
    except Exception:
        speak(f"Could not search for {label}.")

def compress_folder():
    speak("Which folder should I compress?")
    name = takecommand()
    if name:
        try:
            import shutil
            path = os.path.expanduser(f"~\\Desktop\\{name}")
            shutil.make_archive(path, 'zip', path)
            speak(f"Compressed {name}.")
        except Exception:
            speak("Could not compress folder.")

def extract_zip():
    speak("Which ZIP file should I extract?")
    name = takecommand()
    if name:
        try:
            import zipfile
            path = os.path.expanduser(f"~\\Desktop\\{name}")
            if not name.endswith('.zip'):
                path += '.zip'
            with zipfile.ZipFile(path, 'r') as zf:
                zf.extractall(os.path.dirname(path))
            speak(f"Extracted {name}.")
        except Exception:
            speak("Could not extract ZIP.")

# ── Desktop Control ────────────────────────────────────────────────
def refresh_desktop():
    pyautogui.hotkey("f5")
    speak("Desktop refreshed.")

def change_wallpaper():
    import random
    pics = [f for f in os.listdir(os.path.expanduser("~\\Pictures")) if f.lower().endswith(('.jpg','.png','.jpeg'))]
    if pics:
        path = os.path.expanduser(f"~\\Pictures\\{random.choice(pics)}")
        ctypes.windll.user32.SystemParametersInfoW(20, 0, path, 0)
        speak("Wallpaper changed.")
    else:
        speak("No pictures found.")

def open_device_manager():
    os.system("start devmgmt.msc")
    speak("Opening Device Manager.")

def open_registry():
    os.system("start regedit")
    speak("Opening Registry Editor.")

# ── Network & Internet ──────────────────────────────────────────────
def wifi_on():
    os.system("netsh interface set interface Wi-Fi enabled >nul 2>&1")
    speak("Wi-Fi turned on.")

def wifi_off():
    os.system("netsh interface set interface Wi-Fi disabled >nul 2>&1")
    speak("Wi-Fi turned off.")

def check_internet():
    try:
        requests.get("https://google.com", timeout=3)
        speak("Internet is connected.")
    except Exception:
        speak("No internet connection.")

def ping_google():
    os.system("ping -n 4 google.com")
    speak("Ping complete.")

def open_router():
    wb.open("http://192.168.1.1")
    speak("Opening router settings.")

def network_diagnostics():
    os.system("start ms-settings:network-diagnostics")
    speak("Running network diagnostics.")

# ── Browser Control ────────────────────────────────────────────────
def browser_new_tab():
    pyautogui.hotkey("ctrl", "t")
    speak("New tab opened.")

def browser_close_tab():
    pyautogui.hotkey("ctrl", "w")
    speak("Tab closed.")

def browser_reopen_tab():
    pyautogui.hotkey("ctrl", "shift", "t")
    speak("Tab restored.")

def browser_bookmark():
    pyautogui.hotkey("ctrl", "d")
    speak("Bookmark added.")

def browser_history():
    pyautogui.hotkey("ctrl", "h")
    speak("Opening history.")

# ── Development ────────────────────────────────────────────────────
def open_project():
    speak("Which project should I open?")
    name = takecommand()
    if name:
        path = os.path.expanduser(f"~\\Desktop\\{name}")
        if os.path.isdir(path):
            os.startfile(path)
            speak(f"Opening {name} project.")
        else:
            speak("Project not found.")

def run_npm_install():
    speak("Which project?")
    name = takecommand()
    if name:
        path = os.path.expanduser(f"~\\Desktop\\{name}")
        if os.path.isdir(path):
            os.chdir(path)
            os.system("start cmd /c npm install & pause")
            speak("Running npm install.")
        else:
            speak("Project not found.")

def start_dev_server():
    speak("Which project?")
    name = takecommand()
    if name:
        path = os.path.expanduser(f"~\\Desktop\\{name}")
        if os.path.isdir(path):
            os.chdir(path)
            os.system("start cmd /c npm start")
            speak("Starting dev server.")
        else:
            speak("Project not found.")

def run_python_script():
    speak("Which script should I run?")
    name = takecommand()
    if name:
        path = os.path.expanduser(f"~\\Desktop\\{name}")
        if not name.endswith('.py'):
            path += '.py'
        if os.path.isfile(path):
            os.system(f"start cmd /c python \"{path}\" & pause")
            speak(f"Running {name}.")
        else:
            speak("Script not found.")

def git_commit():
    pyautogui.hotkey("alt", "f9")
    speak("Opening commit dialog.")

def git_push():
    speak("Pushing code. Make sure your repository is open.")
    pyautogui.hotkey("ctrl", "shift", "g")
    speak("Opening source control.")

def open_terminal():
    os.system("start wt")
    speak("Opening terminal.")

# ── AI Assistant Commands ──────────────────────────────────────────
def ask_ai(prompt):
    wb.open(f"https://chat.openai.com/?q={urllib.parse.quote(prompt)}")
    speak("Opening ChatGPT with your request.")

def generate_content(topic, platform):
    wb.open(f"https://chat.openai.com/?q={urllib.parse.quote(f'Write {platform} content about {topic}')}")
    speak(f"Generating {platform} content about {topic}.")

# ── Personality ────────────────────────────────────────────────────
def motivate_me():
    quotes = [
        "You are capable of amazing things.",
        "Every day is a second chance.",
        "Believe you can and you are halfway there.",
        "The future belongs to those who believe in their dreams.",
        "Stay positive, work hard, make it happen.",
    ]
    import random
    speak(random.choice(quotes))

def good_morning():
    import random
    msgs = ["Good morning sir. Hope you slept well.", "Rise and shine. Ready to conquer the day?", "Morning. Coffee is waiting."]
    speak(random.choice(msgs))
    tell_time()
    date()

def good_night():
    import random
    msgs = ["Good night sir. Sweet dreams.", "Time to rest. See you tomorrow.", "Sleep well. I will be here when you wake."]
    speak(random.choice(msgs))

def how_are_you():
    import random
    msgs = ["I am functioning perfectly, sir.", "All systems operational.", "Ready to serve, as always."]
    speak(random.choice(msgs))

def give_quote():
    quotes = [
        "The only way to do great work is to love what you do. - Steve Jobs",
        "Innovation distinguishes between a leader and a follower. - Steve Jobs",
        "Stay hungry, stay foolish. - Steve Jobs",
        "The best time to plant a tree was 20 years ago. The second best time is now.",
        "Your limitation is only your imagination.",
    ]
    import random
    speak(random.choice(quotes))

# ── Security ───────────────────────────────────────────────────────
def lock_sensitive_files():
    speak("Locking sensitive files is available on Windows Pro. Opening BitLocker settings.")
    os.system("start ms-settings:bitlocker")

def check_security_status():
    speak("Running security check.")
    os.system("start ms-settings:windowsdefender")

# ── Advanced Blind Guy Commands ────────────────────────────────────
def who_is_in_front():
    if not _ensure_vision():
        speak("Camera not available.")
        return
    faces = _vision_engine.face_recognizer.current_faces
    names = [f["name"] for f in faces if f["name"] != "unknown"]
    if names:
        speak(f"I see {', '.join(names)}.")
    else:
        speak("I see people. Let me describe the scene.")
        use_eyes()

def how_many_people():
    if not _ensure_vision():
        speak("Camera not available.")
        return
    faces = _vision_engine.face_recognizer.current_faces
    count = len([f for f in faces if f["name"] != "unknown"])
    speak(f"I see {count} known people.")

def describe_surroundings():
    use_eyes()

# ── Modes ──────────────────────────────────────────────────────────
_work_mode_apps = {"vscode": "code", "chrome": "chrome", "spotify": "spotify", "terminal": "wt"}
_coding_mode_apps = {"vscode": "code", "terminal": "wt", "chrome": "chrome", "github": "https://github.com"}
_study_mode_apps = {"browser": "chrome", "notepad": "notepad", "spotify": "spotify"}
_business_mode_apps = {"outlook": "OUTLOOK", "whatsapp": "https://web.whatsapp.com", "chrome": "chrome", "excel": "EXCEL"}

def _launch_apps(apps_dict):
    for name, exe in apps_dict.items():
        try:
            if str(exe).startswith("http"):
                wb.open(exe)
            else:
                os.startfile(exe)
            time.sleep(0.3)
        except:
            pass

def activate_work_mode():
    speak("Activating work mode.")
    _launch_apps(_work_mode_apps)

def activate_coding_mode():
    speak("Activating coding mode. Opening your workspace.")
    _launch_apps(_coding_mode_apps)
    path = os.path.expanduser("~\\Desktop\\projects")
    if os.path.isdir(path):
        os.startfile(path)

def activate_study_mode():
    speak("Activating study mode. Minimizing distractions.")
    _launch_apps(_study_mode_apps)

def activate_focus_mode():
    speak("Activating focus mode. Closing distractions.")
    for proc in ["chrome.exe", "spotify.exe", "discord.exe"]:
        os.system(f"taskkill /f /im {proc} >nul 2>&1")
    pyautogui.hotkey("win", "a")
    time.sleep(0.5)
    pyautogui.press("tab")
    pyautogui.press("down")
    speak("Focus mode enabled.")

def activate_gaming_mode():
    speak("Activating gaming mode. Optimizing performance.")
    os.system("powercfg /setactive 8c5e7fda-e8bf-4a96-9a85-a6e23a8c635c >nul 2>&1")
    speak("High performance mode enabled.")

# ── SKYC Company Commands ──────────────────────────────────────────
def show_skyc_dashboard():
    wb.open("https://www.google.com")
    speak("Opening SKYC dashboard.")

def open_lead_management():
    speak("Opening lead management.")
    wb.open("https://www.google.com")

def generate_client_report():
    speak("Generating client report. Opening Excel.")
    os.startfile("EXCEL")

def whatsapp_business():
    os.startfile("WhatsApp")
    speak("Opening WhatsApp.")

def open_crm():
    wb.open("https://www.google.com")
    speak("Opening CRM.")

def analyze_ad_performance():
    wb.open("https://www.google.com")
    speak("Opening ad analytics.")

# ── Language ────────────────────────────────────────────────────────
def set_language(lang):
    global _LANG
    _LANG = lang
    if lang == "sw":
        speak("Nimebadilisha lugha hadi Kiswahili.")
    else:
        speak("Switched to English.")

# ── Misc ────────────────────────────────────────────────────────────
def daily_briefing():
    tell_time()
    date()
    battery_status()
    system_info()
    speak("That is your daily briefing, Collin.")

def system_optimize():
    os.system("cleanmgr /sageset:1 >nul 2>&1")
    speak("Opening disk cleanup.")

def launch_startup_apps():
    speak("Launching startup apps.")
    _launch_apps({"spotify": "spotify", "chrome": "chrome", "outlook": "OUTLOOK"})

# ── New Missing Features ──────────────────────────────────────────
def switch_window():
    pyautogui.keyDown("alt")
    pyautogui.press("tab")
    time.sleep(0.5)
    pyautogui.keyUp("alt")
    speak("Switching windows.")

def maximize_window():
    pyautogui.hotkey("win", "up")
    speak("Window maximized.")

def rename_file():
    speak("What should I rename?")
    old = takecommand()
    if not old: return
    speak("What is the new name?")
    new = takecommand()
    if not new: return
    try:
        src = os.path.expanduser(f"~\\Desktop\\{old}")
        dst = os.path.expanduser(f"~\\Desktop\\{new}")
        os.rename(src, dst)
        speak("Renamed.")
    except Exception:
        speak("Could not rename file.")

def organize_downloads():
    downloads = os.path.expanduser("~\\Downloads")
    try:
        count = 0
        for f in os.listdir(downloads):
            path = os.path.join(downloads, f)
            if os.path.isfile(path) and not f.startswith("."):
                ext = f.split(".")[-1] if "." in f else "misc"
                folder = os.path.join(downloads, ext.upper())
                os.makedirs(folder, exist_ok=True)
                dest = os.path.join(folder, f)
                if os.path.exists(dest):
                    base, ext2 = os.path.splitext(f)
                    dest = os.path.join(folder, f"{base}_{int(time.time())}{ext2}")
                os.rename(path, dest)
                count += 1
        speak(f"Organized {count} files in downloads.")
    except Exception:
        speak("Could not organize downloads.")

def create_powerpoint():
    try:
        os.startfile("POWERPNT")
        speak("Opening PowerPoint.")
    except Exception:
        speak("Could not open PowerPoint.")

def print_document():
    pyautogui.hotkey("ctrl", "p")
    time.sleep(0.5)
    pyautogui.press("enter")
    speak("Printing.")

def play_video():
    speak("Which video should I play?")
    name = takecommand()
    if not name: return
    try:
        path = os.path.expanduser(f"~\\Videos\\{name}")
        if not os.path.isfile(path):
            for f in os.listdir(os.path.expanduser("~\\Videos")):
                if name.lower() in f.lower():
                    path = os.path.expanduser(f"~\\Videos\\{f}")
                    break
        os.startfile(path)
        speak("Playing video.")
    except Exception:
        speak("Could not find that video.")

def cpu_ram_usage():
    cpu = psutil.cpu_percent(interval=0.5)
    ram = psutil.virtual_memory()
    msg = f"CPU is at {cpu} percent. RAM is at {ram.percent} percent of {ram.total // (1024**3)} gigabytes total."
    speak(msg)
    print(msg)

def disk_space():
    disk = psutil.disk_usage("/")
    free = disk.free // (1024**3)
    total = disk.total // (1024**3)
    used = disk.used // (1024**3)
    msg = f"Disk space: {free} gigabytes free of {total} total. {used} gigabytes used."
    speak(msg)
    print(msg)

def generate_boilerplate():
    speak("Which type? HTML, Python, or React?")
    lang = takecommand()
    if not lang: return
    path = os.path.expanduser("~\\Desktop\\boilerplate")
    os.makedirs(path, exist_ok=True)
    if "html" in lang:
        with open(os.path.join(path, "index.html"), "w") as f:
            f.write("<!DOCTYPE html><html><head><title>App</title></head><body><h1>Hello World</h1></body></html>")
    elif "python" in lang:
        with open(os.path.join(path, "main.py"), "w") as f:
            f.write("def main():\n    print('Hello World')\n\nif __name__ == '__main__':\n    main()")
    elif "react" in lang:
        os.system(f"start cmd /c cd /d \"{path}\" && npx create-react-app my-app & pause")
        speak("Generating boilerplate code.")
        return
    else:
        speak("I don't know that type.")
        return
    speak("Generating boilerplate code.")
    os.startfile(path)

def create_vite_project():
    speak("What should I name the project?")
    name = takecommand()
    if not name: return
    path = os.path.expanduser(f"~\\Desktop\\{name}")
    os.system(f"start cmd /c cd /d \"{os.path.dirname(path)}\" && npm create vite@latest {name} -- --template react & pause")
    speak("Creating Vite project.")

def backup_files():
    src = os.path.expanduser("~\\Documents")
    dst = os.path.expanduser("~\\Desktop\\Backup")
    try:
        import shutil
        os.makedirs(dst, exist_ok=True)
        files = [f for f in os.listdir(src) if os.path.isfile(os.path.join(src, f))]
        files.sort(key=lambda f: os.path.getmtime(os.path.join(src, f)), reverse=True)
        count = 0
        for f in files[:20]:
            shutil.copy2(os.path.join(src, f), os.path.join(dst, f))
            count += 1
        speak(f"Backed up {count} recent files.")
    except Exception:
        speak("Could not back up files.")

_REMINDER_CANCEL = threading.Event()

def set_reminder():
    _REMINDER_CANCEL.clear()
    speak("What should I remind you about?")
    msg = takecommand()
    if not msg: return
    speak("In how many minutes?")
    mins = takecommand()
    if not mins: return
    try:
        minutes = int("".join(c for c in mins if c.isdigit()))
        speak(f"Reminder set for {minutes} minutes.")
        def _remind():
            if _REMINDER_CANCEL.wait(timeout=minutes * 60):
                return  # cancelled
            speak(f"Reminder: {msg}")
        t = threading.Thread(target=_remind, daemon=True)
        t.start()
    except Exception:
        speak("Could not set reminder.")

def stop_reminder():
    _REMINDER_CANCEL.set()
    speak("Reminder cancelled.")

# ── Ollama AI Router ──────────────────────────────────────────────
_OLLAMA_URL = "http://localhost:11434/api/chat"
_OLLAMA_MODEL = "qwen2.5:1.5b"

_INTENT_MAP = {
    "tell_time": lambda p: tell_time(),
    "tell_date": lambda p: date(),
    "open_app": lambda p: open_app(p.get("name", "")),
    "close_app": lambda p: close_app(p.get("name", "")),
    "search_google": lambda p: search_google(p.get("query", "")),
    "search_wikipedia": lambda p: search_wikipedia(p.get("query", "")),
    "play_music": lambda p: play_music(p.get("song", "")),
    "play_youtube": lambda p: play_youtube(p.get("query", "")),
    "volume_up": lambda p: volume_up(),
    "volume_down": lambda p: volume_down(),
    "mute": lambda p: mute_volume(),
    "lock_pc": lambda p: lock_pc(),
    "screenshot": lambda p: screenshot(),
    "battery": lambda p: battery_status(),
    "system_info": lambda p: system_info(),
    "get_ip": lambda p: get_ip(),
    "take_note": lambda p: take_note(),
    "show_notes": lambda p: show_notes(),
    "joke": lambda p: [speak(pyjokes.get_joke())],
    "use_eyes": lambda p: use_eyes(),
    "read_text": lambda p: read_text_from_camera(),
    "calculate": lambda p: calculate(p.get("expression", "")),
    "do_calculation": lambda p: do_calculation(),
    "send_email": lambda p: send_email(),
    "setup_email": lambda p: setup_email(),
    "create_folder": lambda p: create_folder(),
    "delete_file": lambda p: delete_file(),
    "find_files": lambda p: find_files_by_type(p.get("ext", ""), p.get("label", "")),
    "compress_folder": lambda p: compress_folder(),
    "extract_zip": lambda p: extract_zip(),
    "wifi_on": lambda p: wifi_on(),
    "wifi_off": lambda p: wifi_off(),
    "check_internet": lambda p: check_internet(),
    "ping_google": lambda p: ping_google(),
    "open_terminal": lambda p: open_terminal(),
    "take_selfie": lambda p: take_selfie(),
    "good_morning": lambda p: good_morning(),
    "good_night": lambda p: good_night(),
    "motivate_me": lambda p: motivate_me(),
    "how_are_you": lambda p: how_are_you(),
    "give_quote": lambda p: give_quote(),
    "daily_briefing": lambda p: daily_briefing(),
    "generate_password": lambda p: generate_password(),
    "open_word": lambda p: open_word_and_type() if p.get("type", False) else open_app("word"),
    "write_in_word": lambda p: write_in_word(),
    "save_word": lambda p: save_word(),
    "minimize_all": lambda p: minimize_all(),
    "activate_work_mode": lambda p: activate_work_mode(),
    "activate_coding_mode": lambda p: activate_coding_mode(),
    "activate_study_mode": lambda p: activate_study_mode(),
    "activate_focus_mode": lambda p: activate_focus_mode(),
    "activate_gaming_mode": lambda p: activate_gaming_mode(),
    "list_open_apps": lambda p: list_open_apps(),
    "refresh_desktop": lambda p: refresh_desktop(),
    "change_wallpaper": lambda p: change_wallpaper(),
    "browser_new_tab": lambda p: browser_new_tab(),
    "browser_close_tab": lambda p: browser_close_tab(),
    "open_recent_files": lambda p: open_recent_files(),
    "news": lambda p: tell_news(),
    "set_timer": lambda p: set_timer(int(p.get("minutes", 5))),
    "weather": lambda p: get_weather(p.get("city", "your area")),
    "shutdown": lambda p: (speak("Shutting down."), os.system("shutdown /s /f /t 1")),
    "restart": lambda p: (speak("Restarting."), os.system("shutdown /r /f /t 1")),
    "goodbye": lambda p: speak("Goodbye Collin, I am always here for you."),
}

_INTENT_ALIASES = {
    # open_app
    "launchapp": "open_app", "openapp": "open_app", "launch": "open_app",
    "startapp": "open_app", "start": "open_app", "runapp": "open_app",
    # close_app
    "closeapp": "close_app", "killapp": "close_app", "stopapp": "close_app",
    "quitapp": "close_app", "exitapp": "close_app",
    # tell_time
    "get_time": "tell_time", "telltime": "tell_time", "currenttime": "tell_time",
    "whattimeisit": "tell_time", "clock": "tell_time", "time": "tell_time",
    # tell_date
    "get_date": "tell_date", "telldate": "tell_date", "currentdate": "tell_date",
    "todaydate": "tell_date", "date": "tell_date",
    # shutdown
    "computershutdown": "shutdown", "systemshutdown": "shutdown",
    "shutdowncomputer": "shutdown", "shutdownpc": "shutdown",
    "poweroff": "shutdown", "shut": "shutdown",
    # restart
    "reboot": "restart", "restartcomputer": "restart", "restartpc": "restart",
    # goodbye
    "farewell": "goodbye", "exit": "goodbye", "quit": "goodbye",
    "bye": "goodbye", "seeyou": "goodbye", "seeyoulater": "goodbye",
    "good_bye": "goodbye", "leaving": "goodbye",
    # joke
    "telljoke": "joke", "tellmeajoke": "joke", "makejoke": "joke",
    "tellajoke": "joke", "funny": "joke",
    # play_music
    "musicplayback": "play_music", "playmusic": "play_music",
    "playasong": "play_music", "playsong": "play_music",
    "song": "play_music", "music": "play_music",
    # play_youtube
    "youtubeplayback": "play_youtube", "playyoutube": "play_youtube",
    "youtube": "play_youtube", "watchvideo": "play_youtube",
    # use_eyes
    "visionintent": "use_eyes", "whatdoyousee": "use_eyes",
    "describe": "use_eyes", "vision": "use_eyes",
    # read_text
    "readtext": "read_text", "ocr": "read_text", "whatdoestextsay": "read_text",
    # search_google
    "searchintent": "search_google", "googlesearch": "search_google",
    "websearch": "search_google", "internetsearch": "search_google",
    "searchgoogle": "search_google", "searchtheweb": "search_google",
    # search_wikipedia
    "wikipediasearch": "search_wikipedia", "searchwiki": "search_wikipedia",
    "wikipedia": "search_wikipedia",
    # volume
    "volumeup": "volume_up", "raisevolume": "volume_up",
    "volumedown": "volume_down", "lowervolume": "volume_down",
    # mute
    "mutevolume": "mute", "silence": "mute",
    # screenshot
    "screenshot": "screenshot", "capturescreen": "screenshot",
    "screencapture": "screenshot", "screen": "screenshot",
    # lock
    "lockpc": "lock_pc", "lockcomputer": "lock_pc", "lock": "lock_pc",
    # calculate
    "math": "calculate", "computation": "calculate",
    "calculateexpression": "calculate", "dosum": "calculate",
    # weather
    "weather": "weather", "forecast": "weather",
    # news
    "news": "news", "headlines": "news", "breakingnews": "news",
    # set_timer
    "settime": "set_timer", "timer": "set_timer", "countdown": "set_timer",
    # email
    "sendmail": "send_email", "email": "send_email",
    "setupemail": "setup_email", "configureemail": "setup_email",
    # modes
    "workmode": "activate_work_mode",
    "codingmode": "activate_coding_mode",
    "studymode": "activate_study_mode",
    "focusmode": "activate_focus_mode",
    "gamingmode": "activate_gaming_mode",
    # system
    "battery": "battery", "batterystatus": "battery",
    "system": "system_info", "systeminfo": "system_info",
    "myip": "get_ip", "ipaddress": "get_ip",
    "internet": "check_internet", "checkinternet": "check_internet",
    # notes
    "note": "take_note", "takenote": "take_note",
    "showmynotes": "show_notes",
    # other
    "minimize": "minimize_all", "minimizeall": "minimize_all",
    "refresh": "refresh_desktop", "refreshdesktop": "refresh_desktop",
    "wallpaper": "change_wallpaper", "changewallpaper": "change_wallpaper",
    "motivate": "motivate_me", "motiviate": "motivate_me",
    "quote": "give_quote", "dailybrief": "daily_briefing",
    "password": "generate_password", "generatepassword": "generate_password",
    "selfie": "take_selfie", "takephoto": "take_selfie",
    "terminal": "open_terminal", "cmd": "open_terminal",
    "word": "open_word", "microsoftword": "open_word",
    "wifion": "wifi_on", "wifioff": "wifi_off",
    "folder": "create_folder", "createfolder": "create_folder",
    "zip": "compress_folder", "compress": "compress_folder",
    "unzip": "extract_zip", "extract": "extract_zip",
    # morning/night
    "goodmorning": "good_morning",
    "goodnight": "good_night",
}

_SYSTEM_PROMPT = """Map voice command to intent. Reply ONLY with JSON.
Intents: open_app, close_app, tell_time, tell_date, search_google, search_wikipedia, play_music, play_youtube, joke, use_eyes, read_text, shutdown, restart, goodbye, calculate, volume_up, volume_down, mute, screenshot, lock_pc, weather, news, set_timer, send_email, setup_email.

Examples:
"open Chrome" -> {"intent": "open_app", "params": {"name": "Chrome"}}
"what time is it" -> {"intent": "tell_time", "params": {}}
"tell me a joke" -> {"intent": "joke", "params": {}}
"shut down" -> {"intent": "shutdown", "params": {}}
"play Believer" -> {"intent": "play_music", "params": {"song": "Believer"}}
"search for Python" -> {"intent": "search_google", "params": {"query": "Python"}}
"goodbye" -> {"intent": "goodbye", "params": {}}
"what do you see" -> {"intent": "use_eyes", "params": {}}
"volume up" -> {"intent": "volume_up", "params": {}}
"calculate 5 plus 3" -> {"intent": "calculate", "params": {"expression": "5+3"}}

If unsure: {"intent": "unknown", "params": {}}"""

_OLLAMA_AVAILABLE = None

def _check_ollama():
    try:
        r = requests.get("http://localhost:11434", timeout=2)
        return r.status_code == 200
    except:
        return False

def _normalize_intent(raw_intent):
    key = raw_intent.lower().replace(" ", "").replace("_", "").replace("-", "")
    mapped = _INTENT_ALIASES.get(key)
    if mapped:
        return mapped
    if raw_intent in _INTENT_MAP:
        return raw_intent
    return raw_intent

def _ollama_understand(query):
    try:
        payload = {
            "model": _OLLAMA_MODEL,
            "messages": [
                {"role": "system", "content": _SYSTEM_PROMPT},
                {"role": "user", "content": query},
            ],
            "stream": False,
            "temperature": 0.1,
            "num_predict": 80,
        }
        resp = requests.post(_OLLAMA_URL, json=payload, timeout=15)
        if resp.status_code != 200:
            return None
        data = resp.json()
        content = data.get("message", {}).get("content", "").strip()
        if content.startswith("```"):
            content = content.split("\n", 1)[-1].rsplit("\n", 1)[0]
        result = json.loads(content)
        if result.get("intent"):
            result["intent"] = _normalize_intent(result["intent"])
        return result
    except:
        return None

def process_with_ollama(query):
    return False

# --- Fallback Keyword Handlers ---
def process_with_keywords(query):
    q = query.lower()
    if process_with_ollama(query):
        return
    if "time" in q and "timer" not in q and "remind" not in q:
        tell_time()
    elif "date" in q:
        date()
    elif "wikipedia" in q:
        search_wikipedia(q.replace("wikipedia", "").strip())
    elif "play music" in q:
        play_music(q.replace("play music", "").strip())
    elif " open " in f" {q} " or q.startswith("open "):
        words = q.lower().split()
        if "open" in words:
            idx = words.index("open")
            rest = [w for w in words[idx+1:] if w not in ("the", "this", "that", "up", "for", "me", "please", "can", "you", "could", "would")]
            if rest:
                app = rest[0]
                if app in ("youtube", "google", "youtube.com", "google.com"):
                    wb.open(f"https://www.{app}" if "." not in app else f"https://{app}")
                else:
                    open_app(app)
    elif "search for" in q or "search google" in q:
        sq = q.replace("search google for", "").replace("search for", "").replace("search google", "").replace("search", "").strip().lstrip("for ").lstrip("google ").strip()
        if sq: search_google(sq)
    elif " close " in f" {q} " or q.startswith("close "):
        words = q.lower().split()
        if "close" in words:
            idx = words.index("close")
            rest = [w for w in words[idx+1:] if w not in ("the", "this", "that", "down", "for", "me", "please")]
            if rest:
                close_app(rest[0])
    elif "volume up" in q:
        volume_up()
    elif "volume down" in q:
        volume_down()
    elif "mute" in q or "unmute" in q:
        mute_volume()
    elif "lock" in q and ("pc" in q or "computer" in q):
        lock_pc()
    elif "ip address" in q or "my ip" in q:
        get_ip()
    elif "remember that" in q or "take a note" in q:
        take_note()
    elif "show notes" in q or "what do you remember" in q:
        show_notes()
    elif "battery" in q:
        battery_status()
    elif "minimize all" in q or "show desktop" in q:
        minimize_all()
    elif "empty recycle bin" in q or "clean recycle bin" in q:
        empty_recycle_bin()
    elif "news" in q or "headlines" in q:
        tell_news()
    elif "change your name" in q:
        set_name()
    elif "screenshot" in q:
        screenshot()
    elif "joke" in q:
        joke = pyjokes.get_joke()
        speak(joke)
        print(joke)
    elif "scroll up" in q:
        scroll("up")
    elif "scroll down" in q or "scroll" in q:
        scroll("down")
    elif "click" in q and "right" not in q:
        mouse_click()
    elif "right click" in q:
        mouse_click("right")
    elif "open maps" in q:
        loc = q.replace("open maps", "").replace("maps", "").strip()
        open_maps(loc)
    elif "play video" in q or "play movie" in q:
        play_video()
    elif q.startswith("play ") and "youtube" in q:
        sq = q.replace("play ", "").replace(" on youtube", "").replace("youtube", "").strip()
        if sq: play_youtube(sq)
    elif q.startswith("play ") and "spotify" in q:
        sq = q.replace("play ", "").replace(" on spotify", "").replace("spotify", "").strip()
        if sq: play_music(sq)
    elif q.startswith("play "):
        sq = q.replace("play ", "").strip()
        if sq: play_music(sq)
    elif "search youtube" in q or "youtube" in q:
        sq = q.replace("search youtube", "").replace("youtube", "").strip()
        if sq: search_youtube(sq)
    elif "open github" in q:
        open_github()
    elif "open downloads" in q:
        open_folder_quick("downloads")
    elif "open documents" in q:
        open_folder_quick("documents")
    elif "open pictures" in q:
        open_folder_quick("pictures")
    elif "open desktop" in q:
        open_folder_quick("desktop")
    elif "open music" in q:
        open_folder_quick("music")
    elif "open videos" in q:
        open_folder_quick("videos")
    elif "open this pc" in q:
        open_folder_quick("this pc")
    elif "open email" in q or "open mail" in q:
        open_email()
    elif "display settings" in q:
        open_display_settings()
    elif "sound settings" in q:
        open_sound_settings()
    elif "network settings" in q:
        open_network_settings()
    elif "check mic" in q or "microphone" in q:
        check_mic()
    elif "take selfie" in q or "take photo" in q:
        take_selfie()
    # ── Vision ──
    elif "use ur eyes" in q or "use your eyes" in q or "what do you see" in q or "what is in front" in q or "describe scene" in q or "look around" in q or "tell me what" in q:
        use_eyes()
    elif "who is in front" in q or "who is near" in q or "who is there" in q or "identify person" in q:
        who_is_in_front()
    elif "how many people" in q or "how many person" in q:
        how_many_people()
    elif "describe surroundings" in q or "describe everything" in q:
        describe_surroundings()
    elif "read text" in q or "read the sign" in q or "what does it say" in q or "read what you see" in q:
        read_text_from_camera()
    # ── Math ──
    elif "let's do calculation" in q or "lets do calculation" in q or "do a calculation" in q or "start calculation" in q or "math problem" in q:
        do_calculation()
    elif "calculate" in q or "what is " in q[:9] or "what's " in q[:7]:
        if "calculate" in q:
            calc_q = q.replace("calculate", "").strip()
        else:
            calc_q = q
        if calc_q and calc_q != q:
            calculate(calc_q)
        else:
            do_calculation()
    # ── File Management ──
    elif "create folder" in q or "new folder" in q or "make folder" in q or "create directory" in q:
        create_folder()
    elif "delete file" in q or "remove file" in q:
        delete_file()
    elif "move file" in q:
        move_file()
    elif "copy file" in q:
        copy_file()
    elif "recent files" in q:
        open_recent_files()
    elif "find pdf" in q or "search pdf" in q:
        find_files_by_type("pdf", "PDF files")
    elif "find image" in q or "find images" in q or "find picture" in q or "find photos" in q:
        find_files_by_type("jpg", "images")
    elif "compress" in q or "zip folder" in q or "compress folder" in q:
        compress_folder()
    elif "extract zip" in q or "unzip" in q:
        extract_zip()
    # ── Desktop Control ──
    elif "show desktop" in q or "minimize all" in q:
        minimize_all()
    elif "refresh desktop" in q:
        refresh_desktop()
    elif "change wallpaper" in q or "change background" in q:
        change_wallpaper()
    elif "task manager" in q:
        open_app("task manager")
    elif "control panel" in q:
        open_app("control panel")
    elif "settings" in q and "display" not in q and "sound" not in q and "network" not in q and "printer" not in q:
        open_app("settings")
    elif "device manager" in q:
        open_device_manager()
    elif "registry editor" in q or "open registry" in q:
        open_registry()
    elif "command prompt" in q or "open cmd" in q:
        open_app("command prompt")
    # ── Network & Internet ──
    elif "turn on wifi" in q or "wifi on" in q or "enable wifi" in q:
        wifi_on()
    elif "turn off wifi" in q or "wifi off" in q or "disable wifi" in q:
        wifi_off()
    elif "network status" in q or "network info" in q:
        list_wifi()
    elif "check internet" in q or "internet connection" in q:
        check_internet()
    elif "show ip" in q or "ip address" in q:
        get_ip()
    elif "ping google" in q or "ping" in q:
        ping_google()
    elif "router settings" in q or "open router" in q:
        open_router()
    elif "network diagnostics" in q or "network diagnostic" in q:
        network_diagnostics()
    # ── Browser Control ──
    elif "new tab" in q or "open tab" in q:
        browser_new_tab()
    elif "close tab" in q:
        browser_close_tab()
    elif "reopen tab" in q or "restore tab" in q or "undo close tab" in q:
        browser_reopen_tab()
    elif "bookmark" in q or "add bookmark" in q:
        browser_bookmark()
    elif "history" in q or "browsing history" in q:
        browser_history()
    # ── Development ──
    elif "open word" in q or "open microsoft word" in q:
        if "type" in q or "write" in q:
            open_word_and_type()
        else:
            open_app("word")
    elif "type something" in q or "write something" in q or "type on word" in q:
        open_word_and_type()
    elif "write in word" in q or "write on word" in q:
        write_in_word()
    elif "save document" in q or "save in word" in q or "save this document" in q:
        save_word()
    elif "open vs code" in q or "open visual studio" in q:
        open_app("vscode")
    elif "open my project" in q or "open project" in q:
        open_project()
    elif "npm install" in q:
        run_npm_install()
    elif "start dev server" in q or "development server" in q or "start server" in q:
        start_dev_server()
    elif "run python" in q or "run script" in q:
        run_python_script()
    elif "commit" in q or "git commit" in q:
        git_commit()
    elif "push code" in q or "git push" in q:
        git_push()
    elif "create react" in q:
        speak("Creating React project. Opening terminal.")
        os.system("start cmd /c npx create-react-app my-app & pause")
    elif "open terminal" in q or "open command prompt" in q or "open powershell" in q:
        open_terminal()
    # ── Email ──
    elif "set up email" in q or "setup email" in q or "configure email" in q:
        setup_email()
    elif "send email" in q or "send an email" in q or "send a mail" in q:
        send_email()
    elif "compose email" in q or "write email" in q or "new email" in q:
        open_email()
    elif "check inbox" in q or "read latest email" in q or "read email" in q:
        speak("Opening email.")
        os.startfile("OUTLOOK")
    elif "delete email" in q:
        speak("Select the email you want to delete.")
    # ── AI Commands ──
    elif "generate business plan" in q or "write business plan" in q:
        ask_ai("Write a detailed business plan")
    elif "create logo" in q:
        wb.open("https://www.canva.com")
        speak("Opening Canva for logo design.")
    elif "write marketing" in q or "marketing content" in q:
        ask_ai("Write marketing content for my business")
    elif "generate social media" in q or "social media post" in q:
        ask_ai("Generate social media posts for my brand")
    elif "generate website code" in q or "create landing page" in q:
        ask_ai("Generate HTML/CSS code for a landing page")
    elif "suggest business name" in q or "business names" in q:
        ask_ai("Suggest creative business names")
    # ── Personality ──
    elif "motivate me" in q or "motivation" in q or "inspire me" in q:
        motivate_me()
    elif "good morning" in q or "morning sky" in q:
        good_morning()
    elif "good night" in q or "night sky" in q or "go to sleep" in q:
        good_night()
    elif "how are you" in q:
        how_are_you()
    elif "give me a quote" in q or "inspirational quote" in q or "quote" in q:
        give_quote()
    # ── Security ──
    elif "lock sensitive" in q or "lock files" in q:
        lock_sensitive_files()
    elif "generate password" in q or "strong password" in q:
        generate_password()
    elif "security status" in q or "check security" in q:
        check_security_status()
    # ── Modes ──
    elif "work mode" in q or "activate work" in q:
        activate_work_mode()
    elif "coding mode" in q or "code mode" in q or "developer mode" in q:
        activate_coding_mode()
    elif "study mode" in q or "study time" in q:
        activate_study_mode()
    elif "focus mode" in q or "do not disturb" in q:
        activate_focus_mode()
    elif "gaming mode" in q or "game mode" in q:
        activate_gaming_mode()
    # ── SKYC Company ──
    elif "skyc dashboard" in q or "show dashboard" in q:
        show_skyc_dashboard()
    elif "lead management" in q or "open leads" in q or "new leads" in q:
        open_lead_management()
    elif "client report" in q or "generate report" in q:
        generate_client_report()
    elif "whatsapp business" in q or "whatsapp" in q:
        whatsapp_business()
    elif "open crm" in q or "crm" in q:
        open_crm()
    elif "ad performance" in q or "ad analytics" in q:
        analyze_ad_performance()
    # ── System ──
    elif "what apps are open" in q or "open applications" in q or "open apps" in q or "what is running" in q:
        list_open_apps()
    elif "system info" in q or "system information" in q:
        system_info()
    elif "system health" in q or "system status" in q:
        system_info()
    elif "analyze" in q or "full analysis" in q or "pc analysis" in q or "system analysis" in q or "pc specs" in q or "specs" in q:
        full_pc_analysis()
    elif "uptime" in q or "system uptime" in q:
        system_uptime()
    elif "daily briefing" in q or "briefing" in q:
        daily_briefing()
    elif "optimize system" in q or "system performance" in q:
        system_optimize()
    elif "launch startup" in q or "startup apps" in q:
        launch_startup_apps()
    elif "emergency shutdown" in q:
        speak("Emergency shutdown initiated. Goodbye!")
        os.system("shutdown /s /f /t 5")
    # ── Language ──
    elif "speak swahili" in q or "swahili" in q:
        set_language("sw")
    elif "speak english" in q or "english" in q:
        set_language("en")
    # ── Type / Clipboard ──
    elif "type " in q[:6] and len(q) > 5:
        send_keys(q[5:])
    elif "clipboard" in q or "copy" in q:
        clipboard_get()
    elif "clear clipboard" in q or "empty clipboard" in q:
        empty_clipboard()
    # ── Weather ──
    elif "weather" in q or "temperature" in q:
        city = q.replace("weather", "").replace("temperature", "").replace("in", "").replace("for", "").strip()
        get_weather(city if city else "your area")
    # ── Missing New Features ──
    elif "switch window" in q or "alt tab" in q or "switch app" in q:
        switch_window()
    elif "maximize" in q or "full screen" in q or "fullscreen" in q:
        maximize_window()
    elif "rename file" in q or "rename" in q:
        rename_file()
    elif "organize download" in q or "sort download" in q or "clean download" in q:
        organize_downloads()
    elif "powerpoint" in q or "power point" in q:
        create_powerpoint()
    elif "print" in q and "screen" not in q:
        print_document()
    elif "cpu usage" in q or "cpu percent" in q or "cpu" in q:
        cpu_ram_usage()
    elif "ram usage" in q or "memory usage" in q or "ram" in q:
        cpu_ram_usage()
    elif "disk space" in q or "free space" in q or "storage" in q:
        disk_space()
    elif "boilerplate" in q or "boiler plate" in q or "generate template" in q:
        generate_boilerplate()
    elif "vite" in q or "create vite" in q or "vite project" in q:
        create_vite_project()
    elif "backup" in q and ("file" in q or "document" in q or "data" in q):
        backup_files()
    elif "set reminder" in q or "remind me" in q or "create reminder" in q:
        set_reminder()
    elif "set timer" in q or "timer" in q or "countdown" in q:
        mins = [int(s) for s in q.split() if s.isdigit()]
        set_timer(mins[0] if mins else 5)
    elif "next track" in q or "skip" in q or "next song" in q:
        media_next()
    elif "previous track" in q or "go back" in q or "previous song" in q:
        media_previous()
    elif "pause" in q or "play pause" in q or "resume" in q:
        media_play_pause()
    elif "brightness up" in q or "increase brightness" in q:
        brightness_up()
    elif "brightness down" in q or "decrease brightness" in q:
        brightness_down()
    elif "toggle night light" in q or "night light" in q:
        toggle_night_light()
    elif "printer settings" in q or "printers" in q:
        open_printer_settings()
    elif "list processes" in q or "running processes" in q:
        list_processes()
    elif q.startswith("kill "):
        kill_process(q.replace("kill ", "").strip())
    # ── Stop / Cancel ──
    elif "stop music" in q or "stop playing" in q or "stop the music" in q:
        media_stop()
    elif "stop timer" in q or "cancel timer" in q or "remove timer" in q:
        stop_timer()
    elif "stop reminder" in q or "cancel reminder" in q or "remove reminder" in q:
        stop_reminder()
    elif (" stop " in f" {q} " or q.startswith("stop ") or q.endswith(" stop") or q.strip() in ("stop", "cancel", "never mind", "forget it", "cancel that", "stop that", "stop it")):
        stop_timer()
        stop_reminder()
        media_stop()
        speak("Everything stopped.")
    else:
        speak("Sorry Collin, I didn't understand that command.")


# ── Web UI Server ──────────────────────────────────────────────
def _start_ui_server():
    import http.server
    import socketserver
    import json as _json

    UI_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ui")
    os.makedirs(UI_DIR, exist_ok=True)

    class UIHandler(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *a, **kw):
            super().__init__(*a, directory=UI_DIR, **kw)

        def do_GET(self):
            if self.path == "/status":
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Access-Control-Allow-Origin", "*")
                self.end_headers()
                self.wfile.write(_json.dumps({"state": _SKY_STATUS, "last_command": _LAST_COMMAND}).encode())
                return
            return super().do_GET()

        def log_message(self, *a):
            pass  # suppress logs

    try:
        server = socketserver.ThreadingTCPServer(("127.0.0.1", 8765), UIHandler)
        server.serve_forever()
    except:
        pass

def _open_ui():
    import webbrowser as _wb
    time.sleep(1)
    _wb.open("http://127.0.0.1:8765")

if __name__ == "__main__":
    # Start web UI
    ui_thread = threading.Thread(target=_start_ui_server, daemon=True)
    ui_thread.start()
    threading.Thread(target=_open_ui, daemon=True).start()

    wishme()

    vision_thread = threading.Thread(target=init_vision_background, daemon=True)
    vision_thread.start()

    quiet = False

    while True:
        query = takecommand()
        if not query:
            continue

        if quiet and "sky" not in query:
            continue
        quiet = False

        if "quiet" in query or "keep quiet" in query or "stay quiet" in query:
            quiet = True
            speak("Okay, I am here for you.")
            print("[Quiet mode on]")
            continue

        if "shutdown" in query or "shut down" in query or "power off" in query:
            speak("Are you sure you want to shutdown? Say yes to confirm.")
            confirm = takecommand()
            if confirm and ("yes" in confirm or "yeah" in confirm or "sure" in confirm):
                speak("Shutting down the system, goodbye!")
                os.system("shutdown /s /f /t 1")
                break
            else:
                speak("Shutdown cancelled.")

        if "restart" in query or "reboot" in query:
            speak("Are you sure you want to restart? Say yes to confirm.")
            confirm = takecommand()
            if confirm and ("yes" in confirm or "yeah" in confirm or "sure" in confirm):
                speak("Restarting the system, please wait!")
                os.system("shutdown /r /f /t 1")
                break
            else:
                speak("Restart cancelled.")

        if "goodbye" in query or "bye" in query:
            speak("Goodbye Collin, I am always here for you.")
            break

        if "offline" in query or "exit" in query:
            speak("Going offline. Have a good day!")
            break

        try:
            process_with_keywords(query)
        except Exception as e:
            print(f"[Error: {e}]")
            speak("I encountered an error. Please try again.")
