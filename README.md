# Caesar Cipher

A desktop Caesar Cipher tool built with Python and tkinter. Encrypt and decrypt messages using a classic letter-shift cipher, extended to cover the full printable ASCII character set — including symbols, digits, and spaces.

---

## Features

- Encrypts and decrypts letters, symbols, digits, punctuation and spaces
- Web 2.0 dark-mode UI with glossy custom buttons
- Mode-selection splash screen on launch
- Editable help file (`help.txt`) — no Python knowledge needed to update it
- Fully modular codebase — easy to extend or maintain

---

## Requirements

- Python 3.8 or later
- No third-party packages — uses the Python standard library only

---

## How to Run

1. Place all files in the same folder (see structure below)
2. Run the entry point:

```bash
python caesar_cipher.py
```

3. Choose **Encrypt** or **Decrypt** from the splash screen
4. Type or paste your message, set the Shift Key, and click the action button

---

## Project Structure

```
caesar_cipher/
│
├── caesar_cipher.py   ← Entry point — run this to launch the app
├── splash.py          ← Mode-selection splash screen
├── help_window.py     ← Help popup and help.txt loader
├── widgets.py         ← GlossyButton widget and colour helper
├── cipher.py          ← Encryption / decryption logic
├── constants.py       ← Colours and fonts
│
├── help.txt           ← Help content (edit freely)
├── requirements.txt   ← Dependencies (stdlib only)
└── README.md          ← This file
```

---

## Editing the Help Content

Open `help.txt` in any text editor. The format is:

- The **first block** (before any `[SECTION]`) is the intro paragraph shown at the top of the help window
- `[SECTION] Title` starts a new section with that heading
- `[EXAMPLE] Some text` renders in dimmed italic style
- Any other line in a section renders as normal body text

Changes are picked up immediately the next time the Help window is opened — no restart needed.

---

## How the Cipher Works

Each character is shifted by the Shift Key value:

- **Letters** shift within their own alphabet (a–z or A–Z), preserving case
- **Symbols, digits and spaces** shift within the full printable ASCII pool
- The Shift Key can be any integer from -25 to 25
- Both sender and recipient must use the same Shift Key to communicate

---

## File Dependencies

```
caesar_cipher.py  →  constants, cipher, widgets, help_window, splash
splash.py         →  constants, widgets, help_window
help_window.py    →  constants, widgets
widgets.py        →  (none — only tkinter)
cipher.py         →  (none — pure Python)
constants.py      →  (none — pure Python)
```
