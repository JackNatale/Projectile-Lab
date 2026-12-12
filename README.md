**Demo video:** [https://youtu.be/CUb2gedF2xU]

# Projectile Lab

Projectile Lab is an interactive Python application for exploring two-dimensional projectile motion. Change the launch conditions and observe how gravity, initial velocity, launch angle, launch height, and air resistance affect the flight.

## Features

- Sliders for launch speed, angle, height, and drag coefficient.
- Earth, Moon, and Mars gravity presets.
- Optional air resistance and a drag-free comparison path.
- Animated flight, velocity direction arrow, and live measurements.
- Launch, pause/resume, reset, and playback speed controls.
- Random target challenge with feedback on the landing position.

## Installation and running

Requires Python 3.10 or newer with Tkinter. No third-party packages are needed.

1. Download or clone the project and open its entire folder in PyCharm.
2. Configure a local Python interpreter if PyCharm says `<No interpreter>`.
3. Right-click `app.py` and select **Run 'app'**.

Alternatively, open a terminal in the project folder and run:

```bash
python3 app.py
```

On Windows, use `python app.py` if necessary. To check Tkinter support, run `python3 -m tkinter`. If this does not open a small test window, select or install a Python distribution with Tkinter support.

## How to use

1. Select speed, angle, height, and a planet.
2. Enable air resistance to compare the two predicted paths. The drag coefficient controls the strength of the resistance.
3. Press Launch and observe the flight. Pause or change playback speed as needed.
4. Select Target challenge or press New target. Try to land within 2.5 m of the target.
5. Changing launch conditions resets the flight. Reset flight keeps the selected settings.

## How the program works

`physics.py` uses functions, arithmetic, a dictionary of gravitational accelerations, a list of tuples, a loop, and conditional statements. Each tuple contains time, horizontal position, height, horizontal velocity, and vertical velocity.

The initial velocity is split into `vx = speed * cos(angle)` and `vy = speed * sin(angle)`. Every 0.02 seconds, the program calculates acceleration and applies `x = x + vx*dt + 0.5*ax*dt**2` and `vx = vx + ax*dt` (and the equivalent vertical equations). It assumes constant acceleration within each small interval. When drag is enabled, acceleration also depends on the current velocity: `ax = -k*|v|*vx` and `ay = -g - k*|v|*vy`. This is an approximate numerical model with drag. The landing point is estimated between the last two steps, and maximum height is estimated from the stored points.

`app.py` creates the Tkinter interface and uses named functions to respond to buttons and sliders. The animation advances through the stored trajectory using Tkinter's `after()` method, which allows the interface to remain responsive. The graph axes scale independently to fit each experiment; use the axis values to compare distances and heights. The planet selector changes gravity only; drag on the Moon is a hypothetical experiment.

## Project files

- `app.py`: GUI, canvas drawing, animation, and target challenge.
- `physics.py`: physics calculations and trajectory storage.
- `README.md`: documentation and reflection.

## Manual testing

| Test | Expected result |
| --- | --- |
| Earth, 25 m/s, 45°, zero height, no drag | Range 63.71 m, height 15.93 m, time 3.60 s |
| Same conditions on the Moon | Longer flight and range |
| Enable drag | Shorter range than the no-drag path |
| Pause and resume | Flight stops and continues |
| Reset during flight | Projectile returns to launch position |
| New target | Random target appears, with landing feedback after flight |

## Lessons learned

While working on the project, I gained a better understanding of how Python can be used in creating interactive  applications, instead of just programs that run in the console alone. I found out the ways in which different tools such as functions, loops, conditional statements, lists, and dictionaries can combine to create a real world simulation.  The assignment also gave me a chance to merge some of the topics I had studied from my physics class with those from computer science. I was able to learn more about the translation of different mathematical expressions into codes and then into calculating different states of an object.
I learned about graphical user interfaces through Tkinter and how buttons, sliders, and other inputs can allow users to interact with a program.


## Opportunities

There where many possible features that could have been implemented within the application to improve it in the future. For example, one improvement could be introducing wind speed and direction to represent the other two variables that affect the projectile motion. Another feature might involve showing graphs for projectile motion velocity, projectile motion acceleration, and energy. The target challenge could also be improved by allowing difficulty level, moving targets, and having a scoring system.

## Wins

What I am most proud of in this project is the merging of physics and computer science to make an engaging learning tool that helps people visualize the impact of different variables on projectile motion through an application that goes beyond numbers and calculations.
I find it especially happy to give users the ability to compare different gravitational environments, observe the effects of air resistance, and apply projectile motion concepts through the target challenge. These features make the application both educational and interactive.

