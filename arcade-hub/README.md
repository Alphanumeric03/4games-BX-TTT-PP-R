# 🕹️ ARCADE HUB — 4 Games in 1

A retro-styled 2-player arcade collection built with **Python/Pygame** and plain **HTML/JS**.  
Pick a game from the hub, play, and jump back — no restarts needed.

---

## Games

| # | Game | Players | Win Condition |
|---|------|---------|---------------|
| 01 | 🏓 Ping Pong | 2 | First to 7 points |
| 02 | 🥊 Boxing | 2 | Drain opponent's HP |
| 03 | 🏎️ Racing | 2 | Complete 3 laps first |
| 04 | ⭕ Tic Tac Toe | 2 | Three in a row |

---

## Controls

### 🏓 Ping Pong
| Player | Move Up | Move Down |
|--------|---------|-----------|
| P1 (Cyan) | `W` | `S` |
| P2 (Red) | `↑` | `↓` |

### 🥊 Boxing
| Player | Move | Punch | Block |
|--------|------|-------|-------|
| Red | `A` / `D` | `Space` | `S` |
| Blue | `←` / `→` | `Enter` | `↓` |

### 🏎️ Racing
| Player | Gas | Brake | Steer |
|--------|-----|-------|-------|
| Red | `W` | `S` | `A` / `D` |
| Blue | `↑` | `↓` | `←` / `→` |

### ⭕ Tic Tac Toe
- Click any empty cell to place your mark
- X always goes first

> **Universal:** `R` = restart current game · `ESC` = return to hub

---

## Setup & Run

### Python (Pygame)

```bash
# 1. Clone the repo
git clone https://github.com/your-username/arcade-hub.git
cd arcade-hub

# 2. Install dependency
pip install -r requirements.txt

# 3. Launch the hub
python main.py
```

**Requirements:** Python 3.8+, pygame 2.1+

---

### Browser (HTML)

Just open `html/arcade-hub.html` in any modern browser — no install needed.

```bash
# macOS
open html/arcade-hub.html

# Linux
xdg-open html/arcade-hub.html

# Windows
start html/arcade-hub.html
```

---

## Project Structure

```
arcade-hub/
├── main.py              # Hub launcher (Python)
├── requirements.txt
├── games/
│   ├── __init__.py
│   ├── ping_pong.py
│   ├── boxing.py
│   ├── racing.py
│   └── tic_tac_toe.py
└── html/
    └── arcade-hub.html  # Self-contained browser version
```

---

## Screenshots

> _Run the app to see the retro neon arcade aesthetic in action!_

---

## License

MIT — free to use, modify, and share.
