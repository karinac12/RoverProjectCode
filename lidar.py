import math
import random

# ── Config ──
PIPE_DIAMETER_MM = 1066  # 42 inches in mm (minimum pipe size for this project)
PIPE_RADIUS_MM = PIPE_DIAMETER_MM / 2
TOLERANCE_MM = 5  # max allowed deformation (from your project goals)

def get_scan():
    scan = []
    for angle in range(0, 360, 2):
        deformation = random.uniform(-2, 2)
        distance = PIPE_RADIUS_MM + deformation
        scan.append((angle, round(distance, 2)))
    return scan

def analyze_scan(scan):
    distances = [d for _, d in scan]

    diameters = []
    for i in range(len(scan) // 2):
        angle, d1 = scan[i]
        _, d2 = scan[i + 90]
        diameter = d1 + d2
        diameters.append((angle, round(diameter, 2)))

    measured_diameters = [d for _, d in diameters]
    avg_diameter = round(sum(measured_diameters) / len(measured_diameters), 2)
    max_diameter = max(measured_diameters)
    min_diameter = min(measured_diameters)
    deformation  = round(max_diameter - min_diameter, 2)
    passed_qc    = deformation <= (TOLERANCE_MM * 2)

    return {
        'avg_diameter_mm': avg_diameter,
        'max_diameter_mm': max_diameter,
        'min_diameter_mm': min_diameter,
        'deformation_mm': deformation,
        'passed_qc': passed_qc
    }

def scan_station(station_id, distance_m):
    scan = get_scan()
    result = analyze_scan(scan)
    status = "✓ PASS" if result['passed_qc'] else "✗ FAIL"
    return {
        'station_id': station_id,
        'distance_m': distance_m,
        'status': status,
        **result
    }

# ── Test ──
if __name__ == "__main__":
    print("--- LiDAR Pipe Scan Test ---\n")
    print(f"Nominal pipe diameter : {PIPE_DIAMETER_MM}mm ({PIPE_DIAMETER_MM/25.4:.1f} inches)")
    print(f"Tolerance             : ±{TOLERANCE_MM}mm\n")

    test_distances = [0.0, 0.5, 1.0, 1.5, 2.0]
    for i, dist in enumerate(test_distances):
        result = scan_station(station_id=i+1, distance_m=dist)
        print(f"Station {result['station_id']} @ {result['distance_m']}m  [{result['status']}]")
        print(f"  Avg diameter  : {result['avg_diameter_mm']}mm")
        print(f"  Min/Max       : {result['min_diameter_mm']} / {result['max_diameter_mm']}mm")
        print(f"  Deformation   : {result['deformation_mm']}mm")
        print()

    print("--- Test Complete ---")