# 🎮 Breakout — Code in Place CIP6 Final Project

A classic **Breakout arcade game** built in Python as a final project for [Stanford's Code in Place 2026](https://codeinplace.stanford.edu/) (CIP6).

Move the paddle, bounce the ball, and destroy every brick. Survive all levels to win!

---

## 🕹️ Demo

![Breakout gameplay](assets/demo.gif)
<!-- Replace with a real screen-recording GIF if you have one -->

---

## 🚀 How to Run

### On Code in Place (recommended)
1. Open the [Code in Place editor](https://codeinplace.stanford.edu/)
2. Upload `breakout.py`
3. Click **Run**

### Locally
```bash
# 1. Clone the repo
git clone https://github.com/<your-username>/cip6-breakout.git
cd cip6-breakout

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the game
python breakout.py
```

> **Note:** The `graphics` library used here is Stanford's custom CIP library.  
> If running locally outside Code in Place, install it with:
> ```bash
> pip install codeInPlace
> ```

---

## 🎯 How to Play

| Action | Control |
|--------|---------|
| Move paddle | Move your mouse left / right |
| Launch ball | Click anywhere on the canvas |
| Lose a life | Ball falls past the paddle |
| Win a level | Destroy all bricks |

- You start with **3 lives**
- Each level is faster than the last
- Score **10 × level** points per brick destroyed

---

## 🗂️ Project Structure

```
cip6-breakout/
├── breakout.py        # Main game — all code lives here
├── requirements.txt   # Python dependencies
├── assets/
│   └── demo.gif       # (optional) gameplay recording
└── README.md          # This file
```

---

## 📚 Concepts from CIP6

| Concept | Where it appears |
|---------|-----------------|
| **Functions** | `make_bricks()`, `collides_with()`, `play_game()` |
| **Lists** | Brick grid stored and modified at runtime |
| **For loops** | Building and checking bricks |
| **While loop** | Main game loop |
| **Conditionals** | Collision detection, lives, level logic |
| **Graphics** | Canvas, rectangles, ovals, labels, mouse events |
| **Randomness** | Ball launch angle via `random.uniform()` |

---

## 🛠️ Built With

- **Python 3**
- [Stanford Code in Place `graphics` library](https://codeinplace.stanford.edu/)

---

## 👤 Author

**[Your Name]**  
Code in Place 2026 — Section: [Your Section]  
GitHub: [@your-username](https://github.com/your-username)

---

## 📄 License

This project is open source under the [MIT License](LICENSE).
