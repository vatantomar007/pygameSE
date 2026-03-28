#  Pac-Man: Stable CSE Edition

A simple Pac-Man style game built using **Python** and **Pygame**.
This project demonstrates game development basics like movement, collision detection, and AI behavior.

---

##  Features

* Player-controlled Pac-Man
* Randomly moving ghosts
* Maze-based gameplay
* Score tracking system
* Game Over and Restart functionality
* Smooth movement with collision detection

---

## Tech Stack

* **Python**
* **Pygame**

---

##  Project Structure

```
pacman-game/
│── main.py          # Main game file
│── README.md        # Project documentation
```

---

##  How to Run

1. Install Dependencies

Make sure Python is installed, then install Pygame:

```bash
pip install pygame
```

 2. Run the Game

```bash
python main.py
```

---

Controls

| Key     | Action       |
| ------- | ------------ |
| ↑ Arrow | Move Up      |
| ↓ Arrow | Move Down    |
| ← Arrow | Move Left    |
| → Arrow | Move Right   |
| R       | Restart Game |

---

Game Logic

* `Pacman` moves based on player input.
* `Ghosts` move randomly and change direction occasionally.
* Collision with a ghost → **Game Over**
* Eating dots increases score by **10 points**.

Game Reset

After Game Over:

* Press **R** to restart the game.


Future Improvements

* Add sound effects 🎵
* Add levels & difficulty scaling
* Smarter ghost AI (pathfinding)
* Power-ups (like classic Pac-Man)
* Better UI and animations

Preview
<img width="698" height="871" alt="image" src="https://github.com/user-attachments/assets/59580989-5a7e-45a3-a94b-a2facc5e04e3" />

Author

Developed by Vatan Tomar

Support

If you like this project, consider giving it a ⭐ on GitHub!

---
