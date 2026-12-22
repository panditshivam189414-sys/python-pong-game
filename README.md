# Python Pong Game

A classic two-player Pong arcade game built from scratch in Python using the built-in `turtle` module.

## Features
- Dark 800×600 arcade arena with a dashed center court line
- Two controllable neon paddles (**W / S** for Left, **Up / Down** Arrows for Right) with screen boundary limits
- Smooth bouncing ball physics with X/Y velocity (`dx`, `dy`)
- Paddle and top/bottom wall collision detection
- Live scoreboard tracking with automatic ball reset on score

## How to Run
Make sure you have Python 3 installed, then run:

```bash
python3 pong.py
```

*(On Linux, if you see a missing `tkinter` error, install it once with `sudo apt install python3-tk -y`.)*

## Planned Upgrades
- Ball speed-up slightly on every paddle hit
- First-to-7 win screen with replay toggle (**R** key)
- Optional single-player AI paddle toggle
