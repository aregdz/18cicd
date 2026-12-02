"""Deterministic differential-drive robot motion model for SITL checks."""
import math


def drive_square(side=0.25, dt=0.01):
    """Simulate four equal sides and four quarter-turns, return measurements."""
    if side <= 0 or dt <= 0:
        raise ValueError("side and dt must be positive")
    x = y = theta = elapsed = distance = 0.0
    points = [(elapsed, x, y)]
    for _ in range(4):
        for speed, turn, duration in (
            (0.082, 0.0, side / 0.082),
            (0.0, 1.5, (math.pi / 2) / 1.5),
        ):
            steps = math.ceil(duration / dt)
            step = duration / steps
            for _ in range(steps):
                x += speed * math.cos(theta + turn * step / 2) * step
                y += speed * math.sin(theta + turn * step / 2) * step
                theta += turn * step
                elapsed += step
                distance += abs(speed * step)
                points.append((elapsed, x, y))
    return {
        "sides": 4,
        "duration": round(elapsed, 3),
        "distance": round(distance, 4),
        "return_error": round(math.hypot(x, y), 6),
        "points": points,
    }
