import time
import random  # simulating sensor data on Mac for now

def get_accel_data():
    # On the Pi this will read real values from MPU-6050
    # For now we simulate realistic-looking data
    return {
        'x': round(random.uniform(-1.5, 1.5), 3),
        'y': round(random.uniform(-1.5, 1.5), 3),
        'z': round(random.uniform(9.5, 10.0), 3)  # z ≈ 9.8 when flat (gravity)
    }

def get_gyro_data():
    return {
        'x': round(random.uniform(-0.5, 0.5), 3),
        'y': round(random.uniform(-0.5, 0.5), 3),
        'z': round(random.uniform(-0.5, 0.5), 3)
    }

# ── Test ──
if __name__ == "__main__":
    print("--- Accelerometer Test ---")
    print("Reading 5 samples...\n")
    for i in range(5):
        accel = get_accel_data()
        gyro = get_gyro_data()
        print(f"Sample {i+1}:")
        print(f"  Accel → x:{accel['x']:>7}  y:{accel['y']:>7}  z:{accel['z']:>7}")
        print(f"  Gyro  → x:{gyro['x']:>7}  y:{gyro['y']:>7}  z:{gyro['z']:>7}")
        time.sleep(0.5)
    print("\n--- Test Complete ---")