import time
import math

# ── Config ──
PULSES_PER_REV = 20        # update this when you know your encoder's spec
WHEEL_DIAMETER_M = 0.08    # 80mm wheel — update to match your actual wheel
CIRCUMFERENCE = math.pi * WHEEL_DIAMETER_M

pulse_count = 0

def simulate_pulse(distance_m):
    # Simulates how many pulses would be generated for a given distance
    global pulse_count
    pulses = int((distance_m / CIRCUMFERENCE) * PULSES_PER_REV)
    pulse_count += pulses
    return pulses

def get_distance():
    return round((pulse_count / PULSES_PER_REV) * CIRCUMFERENCE, 4)

def reset():
    global pulse_count
    pulse_count = 0
    print("Encoder reset to 0")

# ── Test ──
if __name__ == "__main__":
    print("--- Rotary Encoder Test ---\n")
    reset()

    distances = [0.5, 1.0, 0.75, 2.0]
    for d in distances:
        simulate_pulse(d)
        print(f"Simulated {d}m of travel")
        print(f"  Pulse count : {pulse_count}")
        print(f"  Distance    : {get_distance()}m")
        time.sleep(0.5)

    print(f"\nTotal distance traveled: {get_distance()}m")
    print("\n--- Test Complete ---")