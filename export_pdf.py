import os

from db import get_db_connection
from queries import get_drillhole_info
from plots import plot_pressure, plot_temperature, plot_depth_to_water, plot_elevation
from pdf_builder import create_pdf
import argparse
from datetime import datetime

def main():
    parser = argparse.ArgumentParser(description='Generate PDF for drillholes')
    parser.add_argument('--drillholes', nargs='+', required=True, help='List of drillhole IDs')
    parser.add_argument('--deposit',required=True, help='Name of the deposit')
    parser.add_argument('--from', dest='from_ts', required=True, help='Start timestamp (YYYY-MM-DD HH:MM:SS)')
    parser.add_argument('--to', dest='to_ts', required=True, help='End timestamp (YYYY-MM-DD HH:MM:SS)')
    parser.add_argument('--pressure_type', choices = ['kPa','mbar','mH2O'], default='kPa', help='Pressure unit for plots (default: kPa)')
    parser.add_argument('--output',required=True, help='Output PDF file name')

    args = parser.parse_args()

    drillholes = args.drillholes
    deposit_id = args.deposit
    from_ts = args.from_ts
    to_ts = args.to_ts
    pressure_type = args.pressure_type
    base, ext = os.path.splitext(args.output)
    output_file = f"{base}_{pressure_type}_{from_ts[:10]}_{to_ts[:10]}{ext}"
    

    conn = get_db_connection()

    drillhole_sections = []

    for dh_id in drillholes:
        info_row = get_drillhole_info(conn, dh_id)
        if not info_row:
            print(f"Drillhole ID {dh_id} not found in the database.")
            continue
        drillhole_info = {
            'drillhole_id' : info_row[0],
            'name' : info_row[1],
            'deposit_id' : deposit_id,
            'latitude' : info_row[2],
            'longitude' : info_row[3]
        }

        pressure_img = plot_pressure(conn,info_row[1], dh_id, from_ts, to_ts, pressure_type)
        temperature_img = plot_temperature(conn,info_row[1], dh_id, from_ts, to_ts)
        depth_img = plot_depth_to_water(conn,info_row[1], dh_id, from_ts, to_ts)
        elevation_img = plot_elevation(conn,info_row[1], dh_id, from_ts, to_ts)


        drillhole_sections.append({
            'drillhole_info' : drillhole_info,
            'pressure_img' : pressure_img,
            'temperature_img' : temperature_img,
            'depth_img' : depth_img,
            'elevation_img' : elevation_img
        })

    title_info = {
        'title' : 'Отчет по скважинам',
        'from' : from_ts,
        'to' : to_ts,
        'drillholes' : [f"{section['drillhole_info']['name']} ({section['drillhole_info']['drillhole_id']})" for section in drillhole_sections]
    }


    create_pdf(title_info,drillhole_sections, output_file)
    print(f"PDF report generated: {output_file}")

    conn.close()

if __name__ =="__main__":
    main()


