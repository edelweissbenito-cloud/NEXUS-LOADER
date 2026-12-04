import os
import sys
import json
import shutil
import subprocess
import urllib.request
import urllib.error
from pathlib import Path
import tkinter as tk
from tkinter import messagebox, filedialog

APP_NAME = "NEXUS LOADER"
VERSION = "1.0.0"
STEAM_APP_ID = "4262460"
GITHUB_OWNER = "YOUR_GITHUB_USERNAME"
GITHUB_REPO = "NEXUS-LOADER"
BG = "#111114"
PANEL = "#17171c"
CARD = "#1d1d23"
BORDER = "#2b2b34"
TEXT = "#f3f3f7"
MUTED = "#92929e"
PURPLE = "#6658df"
GREEN = "#48c98a"

APP_DIR = Path(os.getenv("APPDATA", str(Path.home()))) / "NexusLoader"
CONFIG_PATH = APP_DIR / "config.json"

def load_config():
    APP_DIR.mkdir(parents=True, exist_ok=True)
    try:
        return json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    except Exception:
        return {}

def save_config(data):
    APP_DIR.mkdir(parents=True, exist_ok=True)
    CONFIG_PATH.write_text(json.dumps(data, indent=2), encoding="utf-8")

def candidate_fivem_paths():
    local = Path(os.getenv("LOCALAPPDATA", ""))
    roaming = Path(os.getenv("APPDATA", ""))
    program_files = Path(os.getenv("ProgramFiles", r"C:\Program Files"))
    candidates = [
        local / "FiveM" / "FiveM.exe",
        local / "FiveM" / "FiveM.app" / "FiveM.exe",
        roaming / "CitizenFX" / "FiveM.exe",
        program_files / "FiveM" / "FiveM.exe",
    ]
    return [p for p in candidates if str(p) and p.is_file()]

class NexusLoader:
    def __init__(self, root):
        self.root = root
        self.config = load_config()
        self.root.title(f"{APP_NAME}  |  v{VERSION}")
        self.root.geometry("1040x650")
        self.root.minsize(900, 580)
        self.root.configure(bg=BG)
        self.build_ui()
        self.root.after(900, self.check_updates_silent)

    def label(self, parent, text, size=10, color=TEXT, bold=False, **kwargs):
        return tk.Label(parent, text=text, bg=kwargs.pop("bg", parent.cget("bg")),
                        fg=color, font=("Segoe UI", size, "bold" if bold else "normal"),
                        **kwargs)

    def build_ui(self):
        shell = tk.Frame(self.root, bg=BG)
        shell.pack(fill="both", expand=True, padx=14, pady=14)

        sidebar = tk.Frame(shell, bg="#101013", width=220, highlightbackground=BORDER, highlightthickness=1)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        self.label(sidebar, "◉ NEXUS", 22, TEXT, True, anchor="w").pack(fill="x", padx=25, pady=(28, 35))
        self.nav_item(sidebar, "⌂   Home", True)
        self.label(sidebar, "PRODUCTS", 9, "#686875", True, anchor="w").pack(fill="x", padx=25, pady=(34, 12))
        self.nav_item(sidebar, "FiveM Full")
        self.nav_item(sidebar, "Rob Run")
        self.label(sidebar, " ", 9).pack(expand=True, fill="both")
        self.label(sidebar, f"VERSION  {VERSION}", 9, "#666671", anchor="w").pack(fill="x", padx=25, pady=(0, 8))
        self.label(sidebar, "NEXUS GAMING", 9, "#666671", anchor="w").pack(fill="x", padx=25, pady=(0, 22))

        main = tk.Frame(shell, bg=BG, highlightbackground=BORDER, highlightthickness=1)
        main.pack(side="left", fill="both", expand=True)

        hero = tk.Frame(main, bg="#20202a", height=270)
        hero.pack(fill="x")
        hero.pack_propagate(False)
        # Decorative skyline-style hero built from native canvas shapes.
        canvas = tk.Canvas(hero, bg="#20202a", height=270, highlightthickness=0)
        canvas.place(x=0, y=0, relwidth=1, relheight=1)
        w, h = 820, 270
        canvas.create_rectangle(0, 0, w, h, fill="#20202a", outline="")
        canvas.create_rectangle(0, 150, w, h, fill="#17171d", outline="")
        buildings = [(20,85,80,180),(95,50,145,180),(160,105,205,180),(230,35,285,180),
                     (310,75,355,180),(380,25,440,180),(465,90,515,180),(540,48,600,180),
                     (630,78,680,180),(710,38,765,180)]
        for x1,y1,x2,y2 in buildings:
            canvas.create_rectangle(x1,y1,x2,y2,fill="#151923",outline="#30313d")
            for wx in range(x1+9, x2-5, 15):
                for wy in range(y1+14, y2-8, 20):
                    canvas.create_rectangle(wx,wy,wx+4,wy+7,fill="#5d5861",outline="")
        canvas.create_rectangle(0, 0, w, h, fill="#111114", stipple="gray50", outline="")
        self.label(hero, "HOME", 9, "white", True, bg=PURPLE, padx=12, pady=5).place(x=38, y=48)
        self.label(hero, "Welcome back", 23, TEXT, True, bg="#17171d").place(x=38, y=83)
        self.label(hero, "Choose a game below to launch it.", 11, "#b0b0ba", bg="#17171d").place(x=38, y=127)

        content = tk.Frame(main, bg=BG)
        content.pack(fill="both", expand=True, padx=38, pady=(24, 24))
        self.label(content, "AVAILABLE GAMES", 9, "#777783", True, anchor="w").pack(fill="x", pady=(0, 14))

        cards = tk.Frame(content, bg=BG)
        cards.pack(fill="x")
        self.game_card(cards, "FiveM Full", "Launch FiveM on this PC", self.launch_fivem, 0)
        self.game_card(cards, "Rob Run", "Launch ROB RUN through Steam", self.launch_rob_run, 1)

        bottom = tk.Frame(content, bg=BG)
        bottom.pack(fill="x", side="bottom", pady=(22, 0))
        self.status = self.label(bottom, "Ready when you are.", 9, MUTED, anchor="w")
        self.status.pack(side="left")
        tk.Button(bottom, text="CHECK FOR UPDATES", command=self.check_updates,
                  bg="#24232e", fg=TEXT, activebackground="#343244", activeforeground=TEXT,
                  relief="flat", bd=0, padx=16, pady=9, cursor="hand2",
                  font=("Segoe UI", 9, "bold")).pack(side="right")

    def nav_item(self, parent, text, active=False):
        bg = "#242332" if active else "#101013"
        fg = TEXT if active else "#a0a0aa"
        f = tk.Frame(parent, bg=bg, height=40)
        f.pack(fill="x", padx=9, pady=3)
        f.pack_propagate(False)
        if active:
            tk.Frame(f, bg=PURPLE, width=3).pack(side="left", fill="y")
        self.label(f, text, 10, fg, bg=bg, anchor="w").pack(fill="both", padx=14)

    def game_card(self, parent, name, description, command, col):
        card = tk.Frame(parent, bg=CARD, highlightbackground=BORDER, highlightthickness=1)
        card.grid(row=0, column=col, sticky="nsew", padx=(0 if col == 0 else 12, 0), ipadx=0)
        parent.grid_columnconfigure(col, weight=1, uniform="game")
        art = tk.Canvas(card, height=105, bg="#242536", highlightthickness=0)
        art.pack(fill="x")
        art.create_rectangle(0, 68, 420, 105, fill="#171820", outline="")
        for x, height in [(15,48),(48,66),(85,40),(122,76),(165,55),(210,68),(255,45),(300,72)]:
            art.create_rectangle(x, 100-height, x+23, 100, fill="#171b27", outline="#303442")
        art.create_text(18, 18, text="NEXUS  /  GAME", fill="#b7b4d8", anchor="nw",
                        font=("Segoe UI", 8, "bold"))
        details = tk.Frame(card, bg=CARD)
        details.pack(fill="x", padx=15, pady=12)
        self.label(details, name, 12, TEXT, True, anchor="w").pack(fill="x")
        self.label(details, "●  READY", 9, GREEN, anchor="w").pack(fill="x", pady=(5, 10))
        self.label(details, description, 8, MUTED, anchor="w").pack(fill="x", pady=(0, 12))
        tk.Button(details, text="LAUNCH", command=command, bg=PURPLE, fg="white",
                  activebackground="#786be9", activeforeground="white", relief="flat",
                  bd=0, padx=15, pady=9, cursor="hand2",
                  font=("Segoe UI", 9, "bold")).pack(fill="x")

    def set_status(self, text):
        self.status.config(text=text)

    def launch_rob_run(self):
        try:
            os.startfile(f"steam://run/{STEAM_APP_ID}")
            self.set_status("Opening ROB RUN in Steam…")
        except Exception as e:
            messagebox.showerror("NEXUS LOADER", f"Could not open Steam.\nInstall Steam and sign in first.\n\n{e}")

    def launch_fivem(self):
        saved = self.config.get("fivem_path")
        path = Path(saved) if saved else None
        if not path or not path.is_file():
            found = candidate_fivem_paths()
            if found:
                path = found[0]
            else:
                selected = filedialog.askopenfilename(
                    title="Locate FiveM.exe",
                    filetypes=[("FiveM application", "FiveM.exe"), ("Applications", "*.exe")]
                )
                if not selected:
                    self.set_status("FiveM location not selected.")
                    return
                path = Path(selected)
            self.config["fivem_path"] = str(path)
            save_config(self.config)
        try:
            subprocess.Popen([str(path)], cwd=str(path.parent))
            self.set_status("FiveM launched.")
        except Exception as e:
            messagebox.showerror("NEXUS LOADER", f"Could not launch FiveM.\n\n{e}")

    def check_updates_silent(self):
        # Automatic check on startup; user confirms before installing.
        self.check_updates(show_current=False)

    def check_updates(self, show_current=True):
        if GITHUB_OWNER == "YOUR_GITHUB_USERNAME" or GITHUB_REPO == "NEXUS-LOADER":
            if show_current:
                messagebox.showinfo("NEXUS UPDATER", "Updater is ready to configure.\n\nSet GITHUB_OWNER and GITHUB_REPO in launcher.py after creating your public GitHub repository.")
            return
        self.set_status("Checking for updates…")
        url = f"https://api.github.com/repos/{GITHUB_OWNER}/{GITHUB_REPO}/releases/latest"
        req = urllib.request.Request(url, headers={"User-Agent": "NexusLoader-Updater"})
        try:
            with urllib.request.urlopen(req, timeout=8) as response:
                release = json.loads(response.read().decode("utf-8"))
            latest = release.get("tag_name", "").lstrip("v")
            if latest and self.version_tuple(latest) > self.version_tuple(VERSION):
                assets = release.get("assets", [])
                installer = next((a for a in assets if a.get("name", "").lower() == "nexusloader-setup.exe"), None)
                if not installer:
                    messagebox.showwarning("NEXUS UPDATE", "A new version is available, but the release has no NexusLoader-Setup.exe asset.")
                    return
                if messagebox.askyesno("NEW UPDATE AVAILABLE",
                                       f"Version {latest} is available.\n\nUpdate NEXUS LOADER now?"):
                    self.download_and_run(installer["browser_download_url"])
            elif show_current:
                messagebox.showinfo("NEXUS UPDATER", "You are using the latest version.")
            self.set_status("Ready when you are.")
        except Exception as e:
            self.set_status("Could not check for updates.")
            if show_current:
                messagebox.showwarning("NEXUS UPDATER", f"Update check failed.\nCheck your internet connection and GitHub release settings.\n\n{e}")

    @staticmethod
    def version_tuple(value):
        try:
            return tuple(int(part) for part in value.split(".")[:3])
        except Exception:
            return (0, 0, 0)

    def download_and_run(self, url):
        import tempfile
        target = Path(tempfile.gettempdir()) / "NexusLoader-Setup.exe"
        try:
            self.set_status("Downloading update…")
            urllib.request.urlretrieve(url, target)
            subprocess.Popen([str(target)])
            self.root.destroy()
        except Exception as e:
            messagebox.showerror("NEXUS UPDATE", f"Could not download or start update.\n\n{e}")

if __name__ == "__main__":
    if os.name != "nt":
        print("NEXUS LOADER is designed for Windows 10/11.")
    root = tk.Tk()
    app = NexusLoader(root)
    root.mainloop()
