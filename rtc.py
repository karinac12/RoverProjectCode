import time
import datetime

def get_time():
    # On the Pi this reads from the DS3231 hardware clock
    # On Mac it just uses your computer's clock — same format
    return datetime.datetime.now()

def get_timestamp():
    return get_time().isoformat()

# ── Test ──
if __name__ == "__main__":
    print("--- RTC Time Module Test ---\n")
    print("Reading 5 timestamps...\n")
    for i in range(5):
        ts = get_timestamp()
        print(f"Sample {i+1}: {ts}")
        time.sleep(1)
    print("\n--- Test Complete ---")