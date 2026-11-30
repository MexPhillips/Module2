# Star Catcher

## Overview

Star Catcher is a small 2D arcade game built with Python and the Arcade library. Move a basket along the bottom of the screen, catch falling stars to earn points, and avoid letting too many stars fall past you.

The project is an opportunity to practice event-driven programming, object-oriented design, collision detection, input handling, and game-state management.

## Technologies

- Python 3.13
- Arcade 3.3.3
- Visual Studio Code

## Installation

Install Python 3.13, then open a terminal in the project folder and create a virtual environment:

```powershell
py -3.13 -m venv .venv
```

Activate it in PowerShell and install the project dependencies:

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

In VS Code, select `.venv\Scripts\python.exe` as the Python interpreter if it is not already selected.

## How to Run

From the project folder, run:

```powershell
python main.py
```

Or, without activating the virtual environment:

```powershell
.\.venv\Scripts\python.exe main.py
```

## Controls

- **Left arrow / A:** Move left
- **Right arrow / D:** Move right
- **Enter / Space:** Start or restart
- **1:** Start on Easy difficulty
- **2:** Start on Normal difficulty
- **3:** Start on Hard difficulty

## Features

- Start screen, active gameplay, and game-over screen
- Basket movement with keyboard controls and screen-edge limits
- Randomly positioned falling stars and collision detection
- Score, three lives, and a level indicator
- Falling speed and spawn rate increase as the score rises
- Additional stars per wave at higher levels
- Restart resets the score, lives, basket, and falling stars

## Tests

Run the unit tests from the project folder:

```powershell
python -m unittest discover -s tests -v
```

The tests cover basket movement and boundaries, catching stars, falling-star removal, scoring, lives, difficulty progression, and restart state.

## Screenshots

Add a screenshot of the running game here before publishing the project.

## Video Demonstration

[Software Demo Video](https://youtu.be/xPQTi2TEBu8)

Record a 4–5 minute demonstration showing the game running and walking through the important code. Include a talking-head image of yourself in the video.

## Developer

- **Name:** Phllip Kaluba
- **GitHub:** Add your GitHub profile or project repository link
