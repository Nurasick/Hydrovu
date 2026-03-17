#creating query functions to get need info
def get_drillhole_info(conn, drillhole_id):
    cursor = conn.cursor()
    query = "SELECT id, name,latitude,longitude " \
    "FROM locations " \
    "WHERE id = %s;"
    cursor.execute(query, (drillhole_id,))
    result = cursor.fetchone()
    cursor.close()
    return result

def get_temp_measurements(conn,drillhole_id,from_ts, to_ts):
    cursor = conn.cursor()
    query = "SELECT timestamp, value,parameter_id " \
    "FROM sensor_readings " \
    "WHERE location_id = %s " \
    "AND timestamp BETWEEN %s AND %s " \
    "AND parameter_id = (SELECT parameter_id FROM parameters WHERE parameter_name = 'Temperature') " \
    "ORDER BY timestamp;"

    cursor.execute(query,(drillhole_id, from_ts,to_ts))
    results = cursor.fetchall()
    cursor.close()
    return results

def get_pressure_measurements(conn,drillhole_id,from_ts, to_ts):
    cursor = conn.cursor()
    query = "SELECT timestamp, value,parameter_id " \
    "FROM sensor_readings " \
    "WHERE location_id = %s " \
    "AND timestamp BETWEEN %s AND %s " \
    "AND parameter_id = (SELECT parameter_id FROM parameters WHERE parameter_name = 'Pressure') " \
    "ORDER BY timestamp;"

    cursor.execute(query,(drillhole_id, from_ts,to_ts))
    results = cursor.fetchall()
    cursor.close()
    return results

def get_depth_to_water_measurements(conn,drillhole_id,from_ts, to_ts):
    cursor = conn.cursor()
    query = "SELECT timestamp, value,parameter_id " \
    "FROM sensor_readings " \
    "WHERE location_id = %s " \
    "AND timestamp BETWEEN %s AND %s " \
    "AND parameter_id = (SELECT parameter_id FROM parameters WHERE parameter_name = 'Level: Depth to Water') " \
    "ORDER BY timestamp;"

    cursor.execute(query,(drillhole_id, from_ts,to_ts))
    results = cursor.fetchall()
    cursor.close()
    return results

def get_elevation_measurements(conn,drillhole_id,from_ts, to_ts):
    cursor = conn.cursor()
    query = "SELECT timestamp, value,parameter_id " \
    "FROM sensor_readings " \
    "WHERE location_id = %s " \
    "AND timestamp BETWEEN %s AND %s " \
    "AND parameter_id = (SELECT parameter_id FROM parameters WHERE parameter_name = 'Level: Elevation') " \
    "ORDER BY timestamp;"

    cursor.execute(query,(drillhole_id, from_ts,to_ts))
    results = cursor.fetchall()
    cursor.close()
    return results