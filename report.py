import csv
import datetime
from lidar import scan_station

# ── Config ──
REPORT_FILE = 'qc_report.txt'
PIPE_DIAMETER_MM = 1066
TOLERANCE_MM = 5

def generate_report(num_stations=10, pipe_length_m=2.0):
    print("Generating QC report...\n")

    stations = []
    interval = pipe_length_m / (num_stations - 1)

    for i in range(num_stations):
        distance = round(i * interval, 2)
        result = scan_station(station_id=i+1, distance_m=distance)
        stations.append(result)

    # ── Summary stats ──
    total    = len(stations)
    passed   = sum(1 for s in stations if s['status'] == '✓ PASS')
    failed   = total - passed
    avg_def  = round(sum(s['deformation_mm'] for s in stations) / total, 2)
    max_def  = max(s['deformation_mm'] for s in stations)
    max_def_station = next(s for s in stations if s['deformation_mm'] == max_def)

    # ── Build report text ──
    lines = []
    lines.append("=" * 55)
    lines.append("       PIPE INSPECTION QC REPORT")
    lines.append("=" * 55)
    lines.append(f"  Date         : {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append(f"  Pipe length  : {pipe_length_m}m")
    lines.append(f"  Nominal dia  : {PIPE_DIAMETER_MM}mm ({PIPE_DIAMETER_MM/25.4:.1f} inches)")
    lines.append(f"  Tolerance    : ±{TOLERANCE_MM}mm")
    lines.append(f"  Stations     : {total}")
    lines.append("=" * 55)
    lines.append("")
    lines.append("  STATION RESULTS")
    lines.append("  " + "-" * 51)
    lines.append(f"  {'Stn':>3}  {'Dist':>6}  {'Status':>8}  {'Avg Dia':>9}  {'Deform':>8}")
    lines.append("  " + "-" * 51)

    for s in stations:
        lines.append(
            f"  {s['station_id']:>3}  "
            f"{s['distance_m']:>5}m  "
            f"{s['status']:>8}  "
            f"{s['avg_diameter_mm']:>7}mm  "
            f"{s['deformation_mm']:>6}mm"
        )

    lines.append("  " + "-" * 51)
    lines.append("")
    lines.append("  SUMMARY")
    lines.append("  " + "-" * 51)
    lines.append(f"  Passed          : {passed}/{total}")
    lines.append(f"  Failed          : {failed}/{total}")
    lines.append(f"  Avg deformation : {avg_def}mm")
    lines.append(f"  Max deformation : {max_def}mm @ Station {max_def_station['station_id']} ({max_def_station['distance_m']}m)")
    lines.append("")

    if failed == 0:
        lines.append("  OVERALL RESULT  : ✓ PIPE ACCEPTED")
    else:
        lines.append("  OVERALL RESULT  : ✗ PIPE REJECTED")
        lines.append("")
        lines.append("  FAILED STATIONS:")
        for s in stations:
            if s['status'] == '✗ FAIL':
                lines.append(f"    → Station {s['station_id']} @ {s['distance_m']}m  (deformation: {s['deformation_mm']}mm)")

    lines.append("")
    lines.append("=" * 55)

    report_text = "\n".join(lines)

    # ── Print to terminal ──
    print(report_text)

    # ── Save to file ──
    with open(REPORT_FILE, 'w') as f:
        f.write(report_text)

    print(f"\nReport saved to: {REPORT_FILE}")

if __name__ == "__main__":
    generate_report(num_stations=10, pipe_length_m=2.0)