import dearpygui.dearpygui as dpg
import csv
import os

past_missions = []
loaded_data = []

def load_csv(file_path):
    """Reads rover_log.csv and returns list of rows"""
    rows = []
    try:
        with open(file_path, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                rows.append(row)
    except Exception as e:
        print(f"Error loading CSV: {e}")
    return rows

def display_data(rows, file_path):
    """Updates the main viewport with loaded mission data"""
    global loaded_data, past_missions
    loaded_data = rows

    # Add to past missions list
    mission_name = os.path.basename(file_path)
    if mission_name not in past_missions:
        past_missions.append(mission_name)
        dpg.configure_item("missions_combo", items=past_missions, default_value=mission_name)

    # Hide empty state
    if dpg.does_item_exist("EmptyState"):
        dpg.hide_item("EmptyState")

    # Clear previous results
    if dpg.does_item_exist("DataDisplay"):
        dpg.delete_item("DataDisplay")

    # Build data display
    with dpg.group(tag="DataDisplay", parent="ViewportContainer"):
        dpg.add_spacer(height=10)
        dpg.add_text(f"MISSION: {mission_name}", color=(0, 180, 216))
        dpg.add_text(f"Total readings: {len(rows)}", color=(150, 150, 150))
        dpg.add_separator()
        dpg.add_spacer(height=10)

        # Summary stats
        distances = [float(r['distance_m']) for r in rows]
        max_dist = round(max(distances), 4)

        accel_z = [float(r['accel_z']) for r in rows]
        avg_z = round(sum(accel_z) / len(accel_z), 3)

        with dpg.group(horizontal=True):
            # Stat card 1
            with dpg.child_window(width=180, height=80, border=True):
                dpg.add_text("TOTAL DISTANCE", color=(0, 180, 216))
                dpg.add_text(f"{max_dist} m", color=(255, 255, 255))

            dpg.add_spacer(width=10)

            # Stat card 2
            with dpg.child_window(width=180, height=80, border=True):
                dpg.add_text("READINGS", color=(0, 180, 216))
                dpg.add_text(f"{len(rows)}", color=(255, 255, 255))

            dpg.add_spacer(width=10)

            # Stat card 3
            with dpg.child_window(width=180, height=80, border=True):
                dpg.add_text("AVG ACCEL Z", color=(0, 180, 216))
                dpg.add_text(f"{avg_z} m/s²", color=(255, 255, 255))

        dpg.add_spacer(height=20)
        dpg.add_text("SENSOR LOG", color=(0, 180, 216))
        dpg.add_separator()
        dpg.add_spacer(height=8)

        # Table header
        with dpg.group(horizontal=True):
            dpg.add_text(f"{'TIME':<28}", color=(0, 180, 216))
            dpg.add_text(f"{'LAT':<14}", color=(0, 180, 216))
            dpg.add_text(f"{'LON':<14}", color=(0, 180, 216))
            dpg.add_text(f"{'DIST (m)':<12}", color=(0, 180, 216))
            dpg.add_text(f"{'ACCEL Z':<10}", color=(0, 180, 216))

        dpg.add_separator()

        # Table rows
        for i, row in enumerate(rows):
            color = (200, 200, 200) if i % 2 == 0 else (150, 150, 150)
            with dpg.group(horizontal=True):
                dpg.add_text(f"{row['timestamp']:<28}", color=color)
                dpg.add_text(f"{float(row['lat']):<14.6f}", color=color)
                dpg.add_text(f"{float(row['lon']):<14.6f}", color=color)
                dpg.add_text(f"{float(row['distance_m']):<12.4f}", color=color)
                dpg.add_text(f"{float(row['accel_z']):<10.3f}", color=color)

def open_file_dialog():
    """Opens a file picker dialog"""
    dpg.show_item("file_dialog")

def create_dashboard_screen(on_upload_callback):
    # File dialog
    with dpg.file_dialog(
        tag="file_dialog",
        directory_selector=False,
        show=False,
        callback=lambda s, a: on_file_selected(a),
        width=600, height=400
    ):
        dpg.add_file_extension(".csv", color=(0, 180, 216))
        dpg.add_file_extension(".*")

    # Theme
    with dpg.theme(tag="dashboard_theme"):
        with dpg.theme_component(dpg.mvAll):
            dpg.add_theme_color(dpg.mvThemeCol_WindowBg, (10, 10, 12))
            dpg.add_theme_color(dpg.mvThemeCol_ChildBg, (16, 16, 20))
            dpg.add_theme_color(dpg.mvThemeCol_Border, (0, 180, 216, 40))
            dpg.add_theme_style(dpg.mvStyleVar_ChildRounding, 8)
            dpg.add_theme_style(dpg.mvStyleVar_FrameRounding, 4)
            dpg.add_theme_style(dpg.mvStyleVar_ItemSpacing, 12, 12)

    with dpg.window(tag="DashboardWindow", show=False, no_title_bar=True):
        if dpg.does_alias_exist("dash_font"):
            dpg.bind_item_font("DashboardWindow", "dash_font")
        dpg.bind_item_theme("DashboardWindow", "dashboard_theme")

        # TOP BAR
        with dpg.group(horizontal=True):
            dpg.add_text("ROVISCOPE", color=(0, 180, 216))
            dpg.add_text("| MISSION CONTROL", color=(80, 80, 80))
            dpg.add_spacer(width=750)
            dpg.add_text("v1.0.2", color=(40, 40, 40))

        dpg.add_separator()
        dpg.add_spacer(height=10)

        with dpg.group(horizontal=True):
            # LEFT SIDEBAR
            with dpg.child_window(width=300, border=True):
                dpg.add_text("DATA INPUT", color=(0, 180, 216))
                dpg.add_button(
                    label="UPLOAD NEW MISSION LOGS",
                    width=-1, height=40,
                    callback=lambda: open_file_dialog()
                )

                dpg.add_spacer(height=20)
                dpg.add_text("PAST EXPEDITIONS", color=(0, 180, 216))
                items = past_missions if past_missions else ["No mission data found"]
                dpg.add_combo(
                    tag="missions_combo",
                    items=items,
                    default_value=items[0],
                    width=-1
                )

                dpg.add_spacer(height=20)
                dpg.add_button(label="INITIALIZE 3D VIEW", width=-1, height=45)

            # MAIN VIEWPORT
            with dpg.child_window(width=-1, border=True, tag="ViewportContainer"):
                with dpg.group(tag="EmptyState"):
                    dpg.add_spacer(height=280)
                    with dpg.group(horizontal=True):
                        dpg.add_spacer(width=220)
                        with dpg.group():
                            dpg.add_text("NO DATA SELECTED", color=(100, 100, 100))
                            dpg.add_text(
                                "Please upload Lidar logs to begin reconstruction",
                                color=(50, 50, 50)
                            )
                            dpg.add_spacer(height=10)
                            dpg.add_button(
                                label="QUICK UPLOAD",
                                width=200,
                                callback=lambda: open_file_dialog()
                            )

def on_file_selected(app_data):
    """Called when user picks a file"""
    file_path = app_data.get("file_path_name", "")
    if file_path and os.path.exists(file_path):
        print(f"Loading: {file_path}")
        rows = load_csv(file_path)
        if rows:
            display_data(rows, file_path)
        else:
            print("No data found in file")