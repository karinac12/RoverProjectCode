import time

# ── Pin numbers (BCM numbering) ──
IN1 = 17
IN2 = 27
IN3 = 22
IN4 = 23
ENA = 12
ENB = 13

def forward(speed=75):
    print(f"Moving FORWARD at {speed}% speed")

def backward(speed=75):
    print(f"Moving BACKWARD at {speed}% speed")

def turn_left(speed=75):
    print(f"Turning LEFT at {speed}% speed")

def turn_right(speed=75):
    print(f"Turning RIGHT at {speed}% speed")

def stop():
    print("STOPPED")

# ── Test sequence ──
if __name__ == "__main__":
    print("--- Motor Test ---")
    forward(75)
    time.sleep(2)
    stop()
    time.sleep(1)
    backward(75)
    time.sleep(2)
    stop()
    time.sleep(1)
    turn_left(50)
    time.sleep(1)
    stop()
    print("--- Test Complete ---")