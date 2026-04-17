import time
import csv
import datetime
from motors import forward, stop, backward, turn_left, turn_right
from accelerometer import get_accel_data, get_gyro_data
from gps import get_gps_data
from encoder import get_distance, simulate_pulse, reset
from rtc import get_timestamp

# ── Data log setup ──
LOG_FILE = 'rover_log.csv'

def setup_log():
    with open(LOG_FILE, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([
            'timestamp',
            'lat', 'lon', 'speed_knots',
            'accel_x', 'accel_y', 'accel_z',
            'gyro_x', 'gyro_y', 'gyro_z',
            'distance_m'
        ])
    print(f"Log file created: {LOG_FILE}")

def log_data():
    gps   = get_gps_data()
    accel = get_accel_data()
    gyro  = get_gyro_data()
    dist  = get_distance()
    ts    = get_timestamp()

    with open(LOG_FILE, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([
            ts,
            gps['latitude'], gps['longitude'], gps['speed_knots'],
            accel['x'], accel['y'], accel['z'],
            gyro['x'], gyro['y'], gyro['z'],
            dist
        ])

# ── Main rover loop ──
def run_rover(duration_seconds=10):
    print("\n=== ROVER STARTING ===\n")
    setup_log()
    reset()

    start = time.time()
    while time.time() - start < duration_seconds:
        forward(75)
        simulate_pulse(0.1)  # simulate 10cm of travel per loop
        log_data()
        elapsed = round(time.time() - start, 1)
        dist = get_distance()
        print(f"  [{elapsed}s] Distance: {dist}m")
        time.sleep(0.5)

    stop()
    print(f"\n=== ROVER STOPPED ===")
    print(f"Total distance: {get_distance()}m")
    print(f"Data saved to: {LOG_FILE}\n")

if __name__ == "__main__":
    run_rover(duration_seconds=5)