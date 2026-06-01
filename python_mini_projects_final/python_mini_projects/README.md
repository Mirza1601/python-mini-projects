# 🐍 Python Mini Projects

A collection of beginner-to-intermediate Python projects demonstrating core concepts: file I/O, encryption, enums, input validation, and terminal UX.

## Projects

| Project | Concepts | Dependencies |
|---|---|---|
| [⏰ Alarm Clock](./alarm_clock/) | `time`, terminal escape codes, input validation | `playsound` |
| [🔐 Password Manager](./password_manager/) | Fernet encryption, file I/O, key management | `cryptography` |
| [✊ Rock Paper Scissors](./rock_paper_scissors/) | `Enum`, game logic, score tracking | None |

## Getting Started

```bash
git clone https://github.com/YOUR_USERNAME/python-mini-projects.git
cd python-mini-projects
pip install -r requirements.txt
```

Then navigate into any project folder and run:

```bash
python <script_name>.py
```

## Requirements

```bash
pip install playsound cryptography
```

Or use the root `requirements.txt`:

```bash
pip install -r requirements.txt
```

## What I Learned

- Structuring small Python scripts as proper modules with `if __name__ == "__main__"` guards
- Using `pathlib.Path` for portable file handling
- Symmetric encryption with `cryptography.fernet`
- Clean game logic with Python `Enum` and dictionaries instead of long `if/elif` chains
- Terminal output control with ANSI escape codes
