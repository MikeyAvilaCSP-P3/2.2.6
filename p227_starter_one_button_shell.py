import tkinter as tk
import tkinter.scrolledtext as tksc
import subprocess
from tkinter.filedialog import asksaveasfilename

def mSave():
    filename = asksaveasfilename(defaultextension='.txt',
                                 filetypes=[('Text files', '*.txt'),
                                            ('Python files', '*.py *.pyw'),
                                            ('All files', '*.*')])
    if filename is None:
        return
    file = open(filename, mode='w')
    text_to_save = command_textbox.get("1.0", tk.END)
    file.write(text_to_save)
    file.close()

def do_command(command):
    global command_textbox, url_entry

    url_val = url_entry.get()
    if len(url_val) == 0:
        url_val = "::1"

    command_textbox.delete(1.0, tk.END)
    command_textbox.insert(tk.END, command + " working....\n")
    command_textbox.update()

    with subprocess.Popen(command + ' ' + url_val, stdout=subprocess.PIPE,
                          bufsize=1, universal_newlines=True) as p:
        for line in p.stdout:
            command_textbox.insert(tk.END, line)
            command_textbox.update()

# Color palette
BG_ROOT     = "#1a1a2e"   # deep navy
BG_FRAME    = "#16213e"   # dark blue
BG_ENTRY    = "#0f3460"   # medium blue
FG_LABEL    = "#e94560"   # vivid pink-red
FG_TEXT     = "#a8dadc"   # soft cyan
BTN_BG      = "#e94560"   # vivid pink-red
BTN_FG      = "#ffffff"   # white
BTN_ACTIVE  = "#c73652"   # darker pink-red
TEXTBOX_BG  = "#0f3460"   # medium blue
TEXTBOX_FG  = "#57cc99"   # bright green
SAVE_BTN_BG = "#57cc99"   # bright green
SAVE_BTN_FG = "#1a1a2e"   # dark navy

root = tk.Tk()
root.title("Mikey's GUI for ping")
root.configure(bg=BG_ROOT)

frame = tk.Frame(root, bg=BG_FRAME, padx=12, pady=12)
frame.pack(fill=tk.BOTH, expand=True)

url_label = tk.Label(
    frame,
    text="Enter a URL or IP Address:",
    bg=BG_FRAME,
    fg=FG_LABEL,
    font=("Helvetica", 11, "bold")
)
url_label.pack(pady=(4, 2))

url_entry = tk.Entry(
    frame,
    width=60,
    bg=BG_ENTRY,
    fg=FG_TEXT,
    insertbackground=FG_TEXT,
    relief=tk.FLAT,
    font=("Courier", 11)
)
url_entry.pack(pady=4, ipady=4)

btn_style = dict(
    bg=BTN_BG,
    fg=BTN_FG,
    activebackground=BTN_ACTIVE,
    activeforeground=BTN_FG,
    relief=tk.FLAT,
    font=("Helvetica", 10, "bold"),
    cursor="hand2",
    padx=8,
    pady=4
)

ping_btn = tk.Button(frame, text="Check if a URL is up (ping)",
                     command=lambda: do_command("ping"), **btn_style)
ping_btn.pack(fill=tk.X, pady=3)

tracert_btn = tk.Button(frame, text="Trace the route to a URL (tracert)",
                        command=lambda: do_command("tracert"), **btn_style)
tracert_btn.pack(fill=tk.X, pady=3)

nslookup_btn = tk.Button(frame, text="Look up DNS info for a URL (nslookup)",
                         command=lambda: do_command("nslookup"), **btn_style)
nslookup_btn.pack(fill=tk.X, pady=3)

command_textbox = tksc.ScrolledText(
    frame,
    height=20,
    width=100,
    bg=TEXTBOX_BG,
    fg=TEXTBOX_FG,
    insertbackground=TEXTBOX_FG,
    relief=tk.FLAT,
    font=("Courier", 10)
)
command_textbox.pack(pady=6)

save_btn = tk.Button(
    frame,
    text="Save Output",
    command=mSave,
    bg=SAVE_BTN_BG,
    fg=SAVE_BTN_FG,
    activebackground="#3db87a",
    activeforeground=SAVE_BTN_FG,
    relief=tk.FLAT,
    font=("Helvetica", 10, "bold"),
    cursor="hand2",
    padx=8,
    pady=4
)
save_btn.pack(fill=tk.X, pady=3)

root.mainloop()