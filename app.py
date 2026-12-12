"""Projectile Lab: a procedural Tkinter learning simulator."""
import tkinter as tk
from tkinter import ttk
import random
import math
from physics import GRAVITY, DT, simulate, results

# Colours and animation state.
BG, PANEL, INK = '#101a2b', '#19273b', '#e6edf6'
CYAN, MUTED, GOLD = '#55d9ed', '#a8b8cc', '#ffc575'
points, ideal = [], []
index, target = 0, 45
running, job = False, None


def draw(event=None):
    if not points:
        return
    canvas.delete('all')
    w, h = max(canvas.winfo_width(), 300), max(canvas.winfo_height(), 250)
    left, right, top, bottom = 58, w - 22, 60, h - 46
    distance, highest, duration = results(points)
    ideal_distance, ideal_height, ideal_time = results(ideal)
    xmax = max(distance, ideal_distance, 5) * 1.08
    if challenge.get():
        xmax = max(xmax, target + 5)
    ymax = max(highest, ideal_height, 2) * 1.15
    sx = (right - left) / xmax
    sy = (bottom - top) / ymax

    # Draw the graph grid and convert metres to canvas pixels.
    for i in range(6):
        px = left + (right - left) * i / 5
        canvas.create_line(px, top, px, bottom, fill='#30445a')
        canvas.create_text(px, bottom + 13, text=f'{xmax*i/5:.1f}', fill=MUTED)
    for i in range(5):
        py = bottom - (bottom - top) * i / 4
        canvas.create_line(left, py, right, py, fill='#30445a')
        canvas.create_text(left - 7, py, text=f'{ymax*i/4:.1f}', fill=MUTED, anchor='e')
    canvas.create_text(16, 17, text='FLIGHT PATH', anchor='w', fill=INK,
                       font=('Arial', 14, 'bold'))
    canvas.create_text(16, 39, text='Cyan: flight | Dashed: prediction | Grey: no drag', anchor='w', fill=MUTED)
    canvas.create_text((left + right)/2, h-10, text='Horizontal distance (m)', fill=MUTED)
    canvas.create_text(left, top-9, text='Height (m)', anchor='sw', fill=MUTED)

    if preview.get():
        if drag_on.get():
            draw_path(ideal, left, bottom, sx, sy, '#8497ad', (5, 5))
        draw_path(points, left, bottom, sx, sy, '#3c899d', (4, 4))
    draw_path(points[:index+1], left, bottom, sx, sy, CYAN)
    if challenge.get():
        canvas.create_rectangle(left+(target-2.5)*sx, bottom-8,
                                left+(target+2.5)*sx, bottom, fill=GOLD, outline='')
        canvas.create_text(left+target*sx, bottom-16, text='TARGET', fill=GOLD)
    t, x, y, vx, vy = points[index]
    px, py = left + x*sx, bottom - y*sy
    canvas.create_oval(px-6, py-6, px+6, py+6, fill=CYAN, outline=INK)
    dx, dy = vx*sx, -vy*sy
    length = math.sqrt(dx**2 + dy**2)
    if length > 0 and index < len(points)-1:
        canvas.create_line(px, py, px+27*dx/length, py+27*dy/length,
                           fill='#77dfad', width=2, arrow='last')
    live.config(text=f'Time: {t:.2f} s   |   x: {x:.2f} m   |   y: {y:.2f} m\n'
                     f'vx: {vx:.2f} m/s   |   vy: {vy:.2f} m/s')


def draw_path(path, left, bottom, sx, sy, colour, dash=()):
    coordinates = []
    for t, x, y, vx, vy in path:
        coordinates.append(left + x*sx)
        coordinates.append(bottom - y*sy)
    if len(coordinates) >= 4:
        canvas.create_line(coordinates, fill=colour, width=2, dash=dash)


def stop():
    global running, job
    running = False
    if job is not None:
        root.after_cancel(job)
        job = None
    pause_button.config(text='Pause')


def reset(event=None):
    global points, ideal, index
    stop()
    index = 0
    gravity = GRAVITY[planet.get()]
    drag = 0
    if drag_on.get():
        drag = coefficient.get()
    points = simulate(speed.get(), angle.get(), gravity, drag, height.get())
    ideal = simulate(speed.get(), angle.get(), gravity, 0, height.get())
    distance, highest, duration = results(points)
    metrics.config(text=f'RANGE: {distance:.2f} m     MAX HEIGHT: {highest:.2f} m     TIME: {duration:.2f} s')
    gravity_label.config(text=f'Gravity: {gravity:.2f} m/s²')
    target_label.config(text=f'Target: {target:.1f} m (±2.5 m)')
    status.config(text='Predicted results • Ready to launch')
    draw()


def tick():
    global index, running, job
    job = None
    if not running:
        return
    index = min(index + 1, len(points)-1)
    draw()
    if index == len(points)-1:
        running = False
        pause_button.config(text='Pause')
        message = 'Landed • Final results'
        if challenge.get():
            error = points[-1][1] - target
            if abs(error) <= 2.5:
                message = 'Target hit!'
            elif error < 0:
                message = f'Fell short by {-error:.1f} m. Try again!'
            else:
                message = f'Overshot by {error:.1f} m. Try again!'
        status.config(text=message)
    else:
        job = root.after(int(DT*1000/playback.get()), tick)


def launch():
    global running
    reset()
    running = True
    status.config(text='In flight')
    tick()


def pause():
    global running
    if running:
        stop()
        pause_button.config(text='Resume')
        status.config(text='Paused')
    elif 0 < index < len(points)-1:
        running = True
        pause_button.config(text='Pause')
        status.config(text='In flight')
        tick()


def new_target():
    global target
    target = random.randint(15, 100)
    challenge.set(True)
    reset()


def label(parent, text, colour=INK):
    widget = tk.Label(parent, text=text, bg=PANEL, fg=colour, anchor='w')
    widget.pack(fill='x', pady=(5, 1))
    return widget


def slider(text, variable, low, high, step):
    label(controls, text)
    tk.Scale(controls, variable=variable, from_=low, to=high, resolution=step,
             orient='horizontal', length=210, bg=PANEL, fg=INK, highlightthickness=0,
             troughcolor='#354760', command=reset).pack(fill='x')


# Create the window and controls. All callbacks are ordinary named functions.
root = tk.Tk()
root.title('Projectile Lab | Interactive Physics Simulator')
root.geometry('1040x740')
root.minsize(800, 640)
root.configure(bg=BG)
speed, angle, height = tk.DoubleVar(value=25), tk.DoubleVar(value=45), tk.DoubleVar(value=0)
planet, coefficient = tk.StringVar(value='Earth'), tk.DoubleVar(value=0.015)
drag_on, challenge, preview = tk.BooleanVar(), tk.BooleanVar(), tk.BooleanVar(value=True)
playback = tk.DoubleVar(value=1)

tk.Label(root, text='PROJECTILE LAB', bg=BG, fg=INK, font=('Arial', 24, 'bold')).pack(anchor='w', padx=16, pady=12)
controls = tk.Frame(root, bg=PANEL, padx=12, pady=8)
controls.pack(side='left', fill='y', padx=(16, 10), pady=(0, 12))
right = tk.Frame(root, bg=BG)
right.pack(side='right', fill='both', expand=True, padx=(0, 16), pady=(0, 12))

label(controls, '01  LAUNCH CONDITIONS', CYAN)
slider('Initial speed (m/s)', speed, 5, 60, 1)
slider('Launch angle (degrees)', angle, 5, 85, 1)
slider('Launch height (m)', height, 0, 25, 1)
label(controls, '02  ENVIRONMENT', CYAN)
combo = ttk.Combobox(controls, textvariable=planet, values=list(GRAVITY), state='readonly', width=15)
combo.pack(fill='x')
combo.bind('<<ComboboxSelected>>', reset)
gravity_label = label(controls, '')
ttk.Checkbutton(controls, text='Air resistance', variable=drag_on, command=reset).pack(anchor='w')
slider('Drag coefficient (1/m)', coefficient, 0.001, 0.04, 0.001)
label(controls, '03  EXPERIMENT', CYAN)
ttk.Checkbutton(controls, text='Target challenge', variable=challenge, command=reset).pack(anchor='w')
ttk.Button(controls, text='New target', command=new_target).pack(fill='x')
target_label = label(controls, '')
ttk.Checkbutton(controls, text='Show predicted trajectory', variable=preview, command=draw).pack(anchor='w')

canvas = tk.Canvas(right, bg='#101f32', highlightthickness=0)
canvas.pack(fill='both', expand=True)
canvas.bind('<Configure>', draw)
metrics = tk.Label(right, bg=PANEL, fg=CYAN, font=('Arial', 11, 'bold'), pady=10)
metrics.pack(fill='x', pady=(8, 0))
live = tk.Label(right, bg=BG, fg=INK, justify='left', anchor='w')
live.pack(fill='x', pady=5)
status = tk.Label(right, bg=BG, fg=GOLD, anchor='w')
status.pack(fill='x', pady=(0, 6))
buttons = tk.Frame(right, bg=BG)
buttons.pack(fill='x')
ttk.Button(buttons, text='Launch', command=launch).pack(side='left', fill='x', expand=True)
pause_button = ttk.Button(buttons, text='Pause', command=pause)
pause_button.pack(side='left', padx=4)
ttk.Button(buttons, text='Reset flight', command=reset).pack(side='left')
tk.Label(buttons, text=' Playback', bg=BG, fg=INK).pack(side='left')
ttk.Combobox(buttons, textvariable=playback, values=[0.5, 1, 2], state='readonly', width=4).pack(side='left')
reset()
root.mainloop()
