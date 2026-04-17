import time
import random

def get_gps_data():
    # Simulating GPS coordinates near a job site
    # On the Pi this will read real NMEA data from the NEO-6M module
    return {
        'latitude': round(38.8951 + random.uniform(-0.0001, 0.0001), 6),
        'longitude': round(-77.0364 + random.uniform(-0.0001, 0.0001), 6),
        'speed_knots': round(random.uniform(0.1, 0.5), 2),
        'fix': True
    }

# ── Test ──
if __name__ == "__main__":
    print("--- GPS Test ---")
    print("Reading 5 samples...\n")
    for i in range(5):
        gps = get_gps_data()
        status = "✓ FIX" if gps['fix'] else "✗ NO FIX"
        print(f"Sample {i+1}: [{status}]")
        print(f"  Lat: {gps['latitude']}  Lon: {gps['longitude']}")
        print(f"  Speed: {gps['speed_knots']} knots")
        time.sleep(0.5)
    print("\n--- Test Complete ---")