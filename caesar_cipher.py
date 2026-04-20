import tkinter as tk
from tkinter import ttk, messagebox

from constants import (BG, CARD, DIVIDER, TEXT_LT, TEXT_DIM,
                       HDR_TOP, HDR_BOT, ACCENT_LT,
                       BTN_ENC, BTN_DEC, BTN_SEC, BTN_CLR, BTN_EXT,
                       FONT_LBL, FONT_TXT, FONT_BTN, FONT_BTNL)
from cipher import caesar_cipher
from widgets import GlossyButton, _adjust
from help_window import show_help
from splash import show_entry_dialogue



SHIFT_MIN, SHIFT_MAX = -94, 94


def get_shift():
    """
    Read and validate the shift key. Returns the integer shift, or None
    if invalid, displaying an appropriate error to the user.
    """
    try:
        shift = int(shift_var.get())
    except ValueError:
        messagebox.showerror("Invalid Key", "Shift key must be a whole number.")
        return None
    if not (SHIFT_MIN <= shift <= SHIFT_MAX):
        messagebox.showerror(
            "Shift Key Out of Range",
            f"The Shift Key must be between {SHIFT_MIN} and {SHIFT_MAX}.\n"
            f"You entered: {shift}"
        )
        return None
    return shift

# ── Actions ───────────────────────────────────────────────────────────────────
def do_encrypt():
    message = input_text.get("1.0", tk.END).strip()
    if not message:
        messagebox.showwarning("No Message", "Please enter a message to encrypt.")
        return
    shift = get_shift()
    if shift is None:
        return
    result = caesar_cipher(message, shift, encrypt=True)
    output_text.config(state="normal")
    output_text.delete("1.0", tk.END)
    output_text.insert("1.0", result)
    output_text.config(state="disabled")


def do_decrypt():
    message = output_text.get("1.0", tk.END).strip()
    if not message:
        messagebox.showwarning("No Message", "Please enter or encrypt some cypher text first.")
        return
    shift = get_shift()
    if shift is None:
        return
    result = caesar_cipher(message, shift, encrypt=False)
    input_text.delete("1.0", tk.END)
    input_text.insert("1.0", result)


def copy_encrypted():
    content = output_text.get("1.0", tk.END).strip()
    if content:
        root.clipboard_clear()
        root.clipboard_append(content)
        copy_btn.set_text("✓  Copied!")
        root.after(1500, lambda: copy_btn.set_text("📋  Copy"))
    else:
        messagebox.showinfo("Nothing to Copy", "Encrypt a message first.")


def paste_message():
    try:
        text = root.clipboard_get()
    except tk.TclError:
        messagebox.showinfo("Nothing to Paste", "The clipboard is empty.")
        return
    output_text.config(state="normal")
    output_text.delete("1.0", tk.END)
    output_text.insert("1.0", text)


def clear_all():
    input_text.delete("1.0", tk.END)
    output_text.config(state="normal")
    output_text.delete("1.0", tk.END)
    shift_var.set("3")


def exit_app():
    root.destroy()


def focus_for_mode(mode):
    """Place the cursor in the correct text box for the chosen mode."""
    if mode == "encrypt":
        input_text.focus_set()
    else:
        output_text.config(state="normal")
        output_text.update_idletasks()
        output_text.focus_set()
        output_text.mark_set("insert", "1.0")


# ── Window ────────────────────────────────────────────────────────────────────
root = tk.Tk()
root.title("Caesar Cipher")
root.resizable(True, True)
root.minsize(720, 520)
root.protocol("WM_DELETE_WINDOW", exit_app)
root.configure(bg=BG)
root.withdraw()   # hide until splash is dismissed

# ── ttk style ─────────────────────────────────────────────────────────────────
style = ttk.Style()
style.theme_use("clam")
style.configure("Dark.TSpinbox",
                fieldbackground=CARD, background=CARD,
                foreground=ACCENT_LT, insertcolor=TEXT_LT,
                relief="flat", font=("Segoe UI", 18, "bold"),
                arrowcolor=ACCENT_LT, arrowsize=16,
                borderwidth=0, padding=4)
style.map("Dark.TSpinbox", fieldbackground=[("readonly", CARD)])

# ── Entry dialogue ────────────────────────────────────────────────────────────
start_mode = show_entry_dialogue(root)

if start_mode in ("exit", ""):
    root.destroy()
    raise SystemExit

root.deiconify()

# ── Glossy header ─────────────────────────────────────────────────────────────
hdr_canvas = tk.Canvas(root, height=68, bg=BG, highlightthickness=0)
hdr_canvas.pack(fill="x")

def draw_header(e=None):
    hdr_canvas.delete("all")
    cw = hdr_canvas.winfo_width() or 720
    hdr_canvas.create_rectangle(0,  0, cw, 34, fill=HDR_TOP, outline="")
    hdr_canvas.create_rectangle(0, 34, cw, 68, fill=HDR_BOT, outline="")
    hdr_canvas.create_line(0, 34, cw, 34, fill=_adjust(HDR_TOP, +30), width=1)
    hdr_canvas.create_text(cw//2, 22, text="CAESAR CIPHER",
                           fill="white", font=("Segoe UI", 20, "bold"), anchor="center")
    hdr_canvas.create_text(cw//2, 52, text="encrypt  ·  send  ·  decrypt",
                           fill=_adjust(HDR_TOP, +60), font=("Segoe UI", 9, "italic"),
                           anchor="center")

hdr_canvas.bind("<Configure>", draw_header)
root.after(50, draw_header)

# ── Toolbar ───────────────────────────────────────────────────────────────────
key_bar = tk.Frame(root, bg=DIVIDER, pady=9)
key_bar.pack(fill="x")

tk.Label(key_bar, text="SHIFT KEY:", bg=DIVIDER, fg=TEXT_LT,
         font=("Segoe UI", 11, "bold")).pack(side="left", padx=(16, 8))

shift_var = tk.StringVar(value="3")
spinbox = ttk.Spinbox(key_bar, from_=-94, to=94, textvariable=shift_var,
                      width=5, style="Dark.TSpinbox", wrap=True)
spinbox.pack(side="left", ipady=4)

tk.Label(key_bar, text="  ← share this number with your recipient",
         bg=DIVIDER, fg=TEXT_DIM, font=("Segoe UI", 9)).pack(side="left", padx=(8, 0))

GlossyButton(key_bar, text="⏻  Exit",  command=exit_app,
             base_color=BTN_EXT, width=88, height=30, font=FONT_BTN
             ).pack(side="right", padx=(4, 14))

GlossyButton(key_bar, text="✕  Clear", command=clear_all,
             base_color=BTN_CLR, width=88, height=30, font=FONT_BTN
             ).pack(side="right", padx=4)

GlossyButton(key_bar, text="?  Help",  command=lambda: show_help(root),
             base_color=BTN_SEC, width=88, height=30, font=FONT_BTN
             ).pack(side="right", padx=4)

# ── Body ──────────────────────────────────────────────────────────────────────
body = tk.Frame(root, bg=BG)
body.pack(fill="both", expand=True, padx=14, pady=12)
body.columnconfigure(0, weight=1)
body.columnconfigure(2, weight=1)
body.rowconfigure(0, weight=1)

def card(parent):
    return tk.Frame(parent, bg=CARD,
                    highlightbackground=DIVIDER, highlightthickness=1)

# LEFT — Plain Text ────────────────────────────────────────────────────────────
lw = tk.Frame(body, bg=BG)
lw.grid(row=0, column=0, sticky="nsew")
lw.rowconfigure(1, weight=1)
lw.columnconfigure(0, weight=1)

tk.Label(lw, text="🔤  PLAIN TEXT", bg=BG, fg=TEXT_DIM,
         font=FONT_LBL).grid(row=0, column=0, sticky="w", pady=(0, 4))

lc = card(lw)
lc.grid(row=1, column=0, sticky="nsew")
lc.rowconfigure(0, weight=1)
lc.columnconfigure(0, weight=1)

input_text = tk.Text(lc, font=FONT_TXT, bg=CARD, fg=TEXT_LT,
                     insertbackground=ACCENT_LT, relief="flat", bd=0,
                     wrap="word", padx=10, pady=8)
input_text.grid(row=0, column=0, sticky="nsew")

lbr = tk.Frame(lw, bg=BG)
lbr.grid(row=2, column=0, sticky="ew", pady=(10, 0))
lbr.columnconfigure(0, weight=1)

encrypt_btn = GlossyButton(lbr, text="🔒  ENCRYPT →", command=do_encrypt,
                           base_color=BTN_ENC, width=175, height=40, font=FONT_BTNL)
encrypt_btn.grid(row=0, column=0, sticky="ew", padx=(0, 6))

copy_btn = GlossyButton(lbr, text="📋  Copy", command=copy_encrypted,
                        base_color=BTN_SEC, width=100, height=40, font=FONT_BTN)
copy_btn.grid(row=0, column=1)

# DIVIDER ──────────────────────────────────────────────────────────────────────
tk.Frame(body, bg=DIVIDER, width=2).grid(row=0, column=1, sticky="ns", padx=8)

# RIGHT — Cypher Text ──────────────────────────────────────────────────────────
rw = tk.Frame(body, bg=BG)
rw.grid(row=0, column=2, sticky="nsew")
rw.rowconfigure(1, weight=1)
rw.columnconfigure(0, weight=1)

tk.Label(rw, text="🔐  CYPHER TEXT", bg=BG, fg=TEXT_DIM,
         font=FONT_LBL).grid(row=0, column=0, sticky="w", pady=(0, 4))

rc = card(rw)
rc.grid(row=1, column=0, sticky="nsew")
rc.rowconfigure(0, weight=1)
rc.columnconfigure(0, weight=1)

output_text = tk.Text(rc, font=FONT_TXT, bg=CARD, fg=ACCENT_LT,
                      relief="flat", bd=0, wrap="word", padx=10, pady=8,
                      state="disabled", insertwidth=2)
output_text.grid(row=0, column=0, sticky="nsew")

rbr = tk.Frame(rw, bg=BG)
rbr.grid(row=2, column=0, sticky="ew", pady=(10, 0))
rbr.columnconfigure(1, weight=1)

paste_btn = GlossyButton(rbr, text="📄  Paste", command=paste_message,
                         base_color=BTN_SEC, width=100, height=40, font=FONT_BTN)
paste_btn.grid(row=0, column=0, padx=(0, 6))

decrypt_btn = GlossyButton(rbr, text="← DECRYPT 🔓", command=do_decrypt,
                           base_color=BTN_DEC, width=175, height=40, font=FONT_BTNL)
decrypt_btn.grid(row=0, column=1, sticky="ew")

# ── Footer ────────────────────────────────────────────────────────────────────
tk.Label(root, text="Letters, symbols, digits & spaces are all shifted by the key.",
         bg=BG, fg=TEXT_DIM, font=("Segoe UI", 8)).pack(pady=(2, 8))

# ── Set initial focus based on chosen mode ────────────────────────────────────
root.after(100, lambda: focus_for_mode(start_mode))

root.mainloop()
