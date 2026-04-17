import time

LED_PIN = 18

def led_on():
    print("LED ON")

def led_off():
    print("LED OFF")

def blink(times=3, delay=0.5):
    for i in range(times):
        led_on()
        time.sleep(delay)
        led_off()
        time.sleep(delay)

# ── Test ──
if __name__ == "__main__":
    print("--- LED Test ---")
    blink(times=5, delay=0.3)
    print("--- Test Complete ---")