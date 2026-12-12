"""Projectile calculations using ordinary functions, loops and tuples."""
import math

GRAVITY = {'Earth': 9.81, 'Moon': 1.62, 'Mars': 3.71}
DT = 0.02


def simulate(speed, angle, gravity, drag=0, height=0):
    if speed <= 0 or not 0 < angle < 90 or gravity <= 0 or drag < 0 or height < 0:
        raise ValueError("Invalid launch conditions")

    # Each point stores (time, x, y, vx, vy), in SI units.
    angle = math.radians(angle)
    vx = speed * math.cos(angle)
    vy = speed * math.sin(angle)
    t, x, y = 0, 0, height
    points = [(t, x, y, vx, vy)]

    while True:
        # Acceleration from gravity and optional quadratic air resistance.
        magnitude = math.sqrt(vx**2 + vy**2)
        ax = -drag * magnitude * vx
        ay = -gravity - drag * magnitude * vy

        # Assume acceleration stays constant for this short interval.
        next_x = x + vx * DT + 0.5 * ax * DT**2
        next_y = y + vy * DT + 0.5 * ay * DT**2
        next_vx = vx + ax * DT
        next_vy = vy + ay * DT

        if next_y <= 0:
            # Estimate the point where the projectile crosses the ground.
            fraction = y / (y - next_y)
            t = t + fraction * DT
            x = x + fraction * (next_x - x)
            vx = vx + fraction * (next_vx - vx)
            vy = vy + fraction * (next_vy - vy)
            points.append((t, x, 0, vx, vy))
            break

        t = t + DT
        x, y = next_x, next_y
        vx, vy = next_vx, next_vy
        points.append((t, x, y, vx, vy))

    return points


def results(points):
    max_height = 0
    for point in points:
        if point[2] > max_height:
            max_height = point[2]
    return points[-1][1], max_height, points[-1][0]
