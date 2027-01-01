#!/usr/bin/env python3
"""Independent mathematical regression check for PathFollower Acceleration.

This does not compile or execute Unity/C# code. It compares the current
frame-based formula with the proposed deltaTime-scaled integration.
"""
def current_distance(fps, duration=1.0, acceleration=1.0, max_speed=60.0):
    speed = position = 0.0
    for _ in range(round(duration * fps)):
        position += min(max_speed, speed)
        speed = min(max_speed, speed + acceleration)
    return position

def proposed_distance(fps, duration=1.0, acceleration=1.0, max_speed=60.0):
    dt = 1.0 / fps
    speed = position = 0.0
    for _ in range(round(duration * fps)):
        speed = min(max_speed, speed + max(0.0, acceleration) * dt)
        position += speed * dt
    return position

def main():
    rates = (30, 60, 120)
    old = {fps: current_distance(fps) for fps in rates}
    new = {fps: proposed_distance(fps) for fps in rates}
    assert old[120] > old[30] * 10, old
    assert max(new.values()) - min(new.values()) < 0.02, new
    print("FPS | current distance | proposed distance")
    for fps in rates:
        print(f"{fps:>3} | {old[fps]:>16.6f} | {new[fps]:>17.6f}")
    print("PASS: model-level frame-rate sensitivity and stability checks")

if __name__ == "__main__":
    main()
