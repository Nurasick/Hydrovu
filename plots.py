from pressure_utils import convert_pressure_from_kPa,convert_pressure_from_mbar, pressure_label, convert_pressure_from_psi
from queries import get_drillhole_info, get_temp_measurements, get_pressure_measurements, get_depth_to_water_measurements, get_elevation_measurements
import matplotlib.pyplot as plt
from io import BytesIO






# Plot the pressure and temerature data for each channel

def plot_pressure(conn,name, drillhole_id, from_ts, to_ts, pressure_type='kPa'):
    data = get_pressure_measurements(conn, drillhole_id, from_ts, to_ts)
    timestamps = [row[0] for row in data]
    values = convert_pressure_from_psi([row[1] for row in data], pressure_type)

    plt.figure(figsize=(14, 8))
    plt.plot(timestamps, values, label='Pressure')
    plt.xlabel('Время')
    plt.ylabel(pressure_label(pressure_type))
    plt.title(f'{pressure_label(pressure_type)} для скважины {name}')
    plt.grid(True)
    plt.tight_layout()
    buffer = BytesIO()
    plt.savefig(buffer, format='png')
    buffer.seek(0)
    plt.close()

    return buffer

def plot_temperature(conn,name, drillhole_id, from_ts, to_ts):
    data = get_temp_measurements(conn, drillhole_id, from_ts, to_ts)
    timestamps = [row[0] for row in data]
    values = [row[1] for row in data]

    plt.figure(figsize=(14, 8))
    plt.plot(timestamps, values, label='Temperature')
    plt.xlabel('Время')
    plt.ylabel('Температура (°C)')
    plt.title(f'Температура для скважины {name}')
    plt.grid(True)
    plt.tight_layout()
    buffer = BytesIO()
    plt.savefig(buffer, format='png')
    buffer.seek(0)
    plt.close()
    return buffer


def plot_depth_to_water(conn, name, drillhole_id, from_ts, to_ts):
    data = get_depth_to_water_measurements(conn, drillhole_id, from_ts, to_ts)
    timestamps = [row[0] for row in data]
    values = [row[1] for row in data]
    if not data or all(row[1] == 0 for row in data):
        return None

    plt.figure(figsize=(14, 8))
    plt.plot(timestamps, values, label='Depth to Water')
    plt.xlabel('Время')
    plt.ylabel('м')
    plt.title(f'Глубина до воды для скважины {name}')
    plt.grid(True)
    plt.tight_layout()
    buffer = BytesIO()
    plt.savefig(buffer, format='png')
    buffer.seek(0)
    plt.close()
    return buffer

def plot_elevation(conn, name, drillhole_id, from_ts, to_ts):
    data = get_elevation_measurements(conn, drillhole_id, from_ts, to_ts)
    if not data or all(row[1] == 0 for row in data):
        return None
    timestamps = [row[0] for row in data]
    values = [row[1] for row in data]

    plt.figure(figsize=(14, 8))
    plt.plot(timestamps, values, label='Elevation')
    plt.xlabel('Время')
    plt.ylabel('м')
    plt.title(f'Уровень (отметка) для скважины {name}')
    plt.grid(True)
    plt.tight_layout()
    buffer = BytesIO()
    plt.savefig(buffer, format='png')
    buffer.seek(0)
    plt.close()
    return buffer