import os
import subprocess
import webbrowser
import urllib.parse
import asyncio
import time


# SANDBOX CONFIG

BASE_DIR = "data"


# FILE TOOLS (SAFE SANDBOX)


def create_file(path: str, content: str = ""):
    full_path = os.path.join(BASE_DIR, path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w") as f:
        f.write(content)
    return f"File created at {full_path}"

def read_file(path: str):
    full_path = os.path.join(BASE_DIR, path)
    if not os.path.exists(full_path):
        return "Error: file not found"
    with open(full_path, "r") as f:
        return f.read()

def update_file(path: str, content: str):
    full_path = os.path.join(BASE_DIR, path)
    if not os.path.exists(full_path):
        return "Error: file not found"
    with open(full_path, "w") as f:
        f.write(content)
    return f"File updated at {full_path}"

def delete_file(path: str):
    full_path = os.path.join(BASE_DIR, path)
    if not os.path.exists(full_path):
        return "Error: file not found"
    os.remove(full_path)
    return f"File deleted at {full_path}"


# APP CONTROL (WHITELIST)


ALLOWED_APPS = {
    "chrome": ["google-chrome"],
    "firefox": ["firefox"],
    "terminal": ["gnome-terminal"],
    "vscode": ["code"],
    "files": ["nautilus"],
    "brave": ["brave-browser"]
}

def open_app(name: str):
    if name not in ALLOWED_APPS:
        return f"Error: App '{name}' is not allowed"
    subprocess.Popen(ALLOWED_APPS[name])
    return f"Opened app: {name}"


# WEB TOOLS


# Website shortcuts
WEBSITES = {
    "youtube": {"url": "https://www.youtube.com", "browser": "brave"},
    "kalvium": {"url": "https://kalvium.community", "browser": "default"},
    "github": {"url": "https://github.com", "browser": "default"},
    "google": {"url": "https://google.com", "browser": "default"},
    "chatgpt": {"url": "https://chat.openai.com", "browser": "default"},
    "stackoverflow": {"url": "https://stackoverflow.com", "browser": "default"},
    "reddit": {"url": "https://reddit.com", "browser": "default"},
}

def open_website(url: str):
    """
    Open websites with special handling for YouTube:
    - Brave must open first
    - After Brave is ready, YouTube is opened inside it (async flow)
    """
    key = url.lower()

    # If it's a shortcut name
    if key in WEBSITES:
        website = WEBSITES[key]
        actual_url = website["url"]

        # Force YouTube to be async + Brave-first
        if key == "youtube":
            try:
                return asyncio.run(open_youtube_async(actual_url))
            except RuntimeError:
                # If already inside an event loop (e.g., from another async app)
                loop = asyncio.get_event_loop()
                task = loop.create_task(open_youtube_async(actual_url))
                return "✓ Brave opening asynchronously, YouTube will load shortly"

        # For other websites
        browser = website["browser"]
        if browser == "brave":
            try:
                subprocess.Popen(["brave-browser", "--new-window", actual_url])
                return f"Opened {key} in Brave: {actual_url}"
            except Exception as e:
                return f"Error opening Brave: {e}"
        else:
            webbrowser.open(actual_url)
            return f"Opened website: {key} ({actual_url})"

    # If it is a full URL directly
    if url.startswith(("http://", "https://")):
        webbrowser.open(url)
        return f"Opened website: {url}"

    return "Error: Website not found. Available websites: " + ", ".join(WEBSITES.keys())


async def open_youtube_async(url: str):
    """
    Async function to open Brave browser first, wait for it to start,
    then open YouTube URL
    """
    try:
        # Step 1: Open Brave browser (without URL)
        print("Step 1: Opening Brave browser...")
        subprocess.Popen(["brave-browser"])
        
        # Step 2: Wait for Brave to fully start (3 seconds)
        print("Step 2: Waiting for Brave to start...")
        await asyncio.sleep(3)
        
        # Step 3: Open YouTube in the opened Brave browser
        print("Step 3: Opening YouTube in Brave...")
        subprocess.Popen(["brave-browser", url])
        
        return f"✓ Brave browser opened first, then YouTube loaded: {url}"
    except FileNotFoundError:
        return "Error: Brave browser is not installed"
    except Exception as e:
        return f"Error in async process: {e}"

def search_web(query: str):
    encoded = urllib.parse.quote(query)
    url = f"https://www.google.com/search?q={encoded}"
    webbrowser.open(url)
    return f"Searched web for: {query}"


# ERROR TOOL


def error(message: str):
    return f"Error: {message}"
