import os
import csv
from datetime import datetime


timestamp = datetime.now().strftime("%Y%m%d")
filename = 'satellite_metrics.csv'

BASE_DIR_PATH = os.path.abspath('.')
LOG_DIR_PATH = os.path.join(BASE_DIR_PATH, 'logs')
DATA_FILE_PATH = os.path.join(LOG_DIR_PATH, filename)


def store_satellite_metrics(one_satellite_dict):
    file_exists = os.path.isfile(DATA_FILE_PATH)

    if file_exists:
        with open(DATA_FILE_PATH, 'r', encoding='utf-8') as prev:
            sat_reader = csv.DictReader(prev)
            sat_list = list(sat_reader)

            prev_sats = int(sat_list[-1]["total_satellites_deployments"])

    with  open(DATA_FILE_PATH, 'a', encoding='utf-8') as sat_csv:
        sat_writer = csv.writer(sat_csv)   

        if not file_exists:
            sat_writer.writerow(["time", "total_satellites_deployments", "current_month_satellites_deployments", "diff_since_last_measurement"])
            
            sat_writer.writerow([datetime.now().strftime("%Y-%m-%d %H:%M:%S"), one_satellite_dict["total"], one_satellite_dict["monthly_deployments"], 0])

        sat_writer.writerow([datetime.now().strftime("%Y-%m-%d %H:%M:%S"), one_satellite_dict["total"], one_satellite_dict["monthly_deployments"], one_satellite_dict["total"]-prev_sats])