"""Local render panel for AR-ISO on Windows."""
import json
import os
from pathlib import Path
import queue
import re
import subprocess
import sys
import threading
import tkinter as tk
from tkinter import ttk, filedialog
from datetime import datetime

ROOT = Path(__file__).resolve().parent
events = queue.Queue()
output = None


def render(args):
    try:
        process = subprocess.Popen([sys.executable, "-X", "utf8", "core/motion_pipeline.py", *args],
                                   cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                   encoding="utf8", errors="replace",
                                   creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        lines = []
        for line in process.stdout:
            if line.startswith("Rendering "):
                events.put(("progress", line.strip()))
            else:
                lines.append(line)
        code = process.wait()
        raw = "".join(lines)
        try:
            info = json.loads(raw)
        except ValueError:
            events.put(("error", raw[-280:] or "No report was returned"))
            return
        if code or not info["qa_passed"]:
            events.put(("error", " / ".join(info["issues"]) + " · " + info["output"]))
        else:
            events.put(("done", (info["output"], info["narration"])))
    except Exception as exc:
        events.put(("error", str(exc)))


def main():
    root = tk.Tk()
    root.title("AR-ISO   /   Render studio")
    root.geometry("610x725")
    root.minsize(540, 660)
    root.configure(bg="#192e3c")
    tk.Label(root, text="AR-ISO    /    Render studio", font=("Segoe UI", 19, "bold"),
             bg="#192e3c", fg="#ffe6b5", anchor="w", padx=26, pady=18).pack(fill="x")
    box = ttk.Frame(root, padding=24)
    box.pack(fill="both", expand=True)
    box.columnconfigure(1, weight=1)
    fields = {}

    def field(row, label, key, default, options=None, browse=False):
        var = fields[key] = tk.StringVar(value=default)
        ttk.Label(box, text=label).grid(row=row, column=0, sticky="w", padx=(0,16), pady=7)
        widget = (ttk.Combobox(box, textvariable=var, values=options, state="readonly")
                  if options else ttk.Entry(box, textvariable=var))
        widget.grid(row=row, column=1, sticky="ew", columnspan=1 if browse else 2)
        if browse:
            def pick():
                path = filedialog.askopenfilename()
                if path:
                    var.set(path)
            ttk.Button(box, text="Browse", command=pick).grid(row=row, column=2, padx=(6,0))

    field(0, "Project ID", "project-id", "Edit_" + datetime.now().strftime("%Y%m%d_%H%M%S"))
    field(1, "Template", "mode", "bangla-explainer", ["bangla-explainer","saas-ui","dark-tech","vector-documentary"])
    field(2, "Aspect ratio", "format", "9:16", ["9:16","16:9"])
    field(3, "Resolution", "size", "540p", ["360p","540p","720p","1080p"])
    field(4, "Frames / second", "fps", "30", ["12","24","25","30","60"])
    field(5, "Duration (seconds)", "duration", "12")
    field(6, "Caption style", "caption-style", "dock_pill", ["default","dock_pill","clean_inline","kinetic_replace","seam_pill"])
    field(7, "Voice file", "audio", "", browse=True)
    field(8, "Timed words JSON", "transcript", "", browse=True)
    field(9, "Trusted HTML", "template", "", browse=True)
    field(10, "Script .txt / plan.json", "script", "", browse=True)
    cache = tk.BooleanVar(value=False)
    ttk.Checkbutton(box, text="Reuse saved frames for bundled templates (uses disk space)", variable=cache).grid(row=11,column=0,columnspan=3,sticky="w",pady=6)
    ttk.Label(box, text="Voice file wins. Scripts use ElevenLabs → Gemini → offline. Configured cloud APIs receive the script and may charge for each render.",
              wraplength=485).grid(row=12,column=0,columnspan=3,sticky="w")
    progress = ttk.Progressbar(box, maximum=100)
    progress.grid(row=14,column=0,columnspan=3,sticky="ew",pady=8)
    status = tk.StringVar(value="Choose Preview for a local draft or Export for final delivery.")
    ttk.Label(box, textvariable=status, wraplength=490).grid(row=15,column=0,columnspan=3,sticky="w")
    buttons = ttk.Frame(box)
    buttons.grid(row=13,column=0,columnspan=3,sticky="w",pady=(14,3))

    def start(preview):
        data = {key:var.get().strip() for key,var in fields.items()}
        if not re.fullmatch(r"[\w-]{1,90}",data["project-id"]):
            status.set("Use letters, numbers, hyphens or underscores for the project ID.")
            return
        if preview:
            data["project-id"] += "_preview"
        size = data.pop("size")
        if size != "1080p":
            data["format"] += "-" + size
        args = [item for key,val in data.items() if val for item in ("--"+key,val)]
        if preview:
            args.append("--preview")
        if cache.get() and not data["template"]:
            args.append("--resume")
        for button in buttons.winfo_children():
            button.configure(state="disabled")
        progress["value"] = 0
        status.set("Preparing render…")
        threading.Thread(target=render, args=(args,), daemon=False).start()

    for label, preview in [("Preview",True),("Export",False)]:
        ttk.Button(buttons, text=label, command=lambda v=preview:start(v)).pack(side="left",padx=(0,8))
    play = ttk.Button(buttons, text="Play video", state="disabled", command=lambda:os.startfile(output))
    play.pack(side="left")
    def poll():
        global output
        while not events.empty():
            tag, msg = events.get()
            if tag == "progress":
                progress["value"] = int(re.search(r"(\d+)%",msg)[1])
                status.set(msg)
            else:
                for button in buttons.winfo_children():
                    button.configure(state="normal")
                if tag == "done":
                    msg, narration = msg
                    output = ROOT / msg
                    progress["value"] = 100
                    status.set("QA passed · " + msg + " · " + narration["engine"] + " · " + narration.get("timing", "no captions"))
                else:
                    play.configure(state="disabled")
                    status.set("Stopped · " + msg)
        root.after(200,poll)
    poll()
    if "--check" in sys.argv:
        root.withdraw()
        root.after(100,root.destroy)
    root.mainloop()


if __name__ == "__main__":
    main()
