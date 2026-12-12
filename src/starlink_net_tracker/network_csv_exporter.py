import os
import csv
from datetime import datetime

timestamp = datetime.now().strftime("%Y%m%d")
filename = 'network_metrics.csv'

BASE_DIR_PATH = os.path.abspath('.')
LOG_DIR_PATH = os.path.join(BASE_DIR_PATH, 'logs')
DATA_FILE_PATH = os.path.join(LOG_DIR_PATH, filename)


def store_network_metrics(one_network_dict):
    file_exists = os.path.isfile(DATA_FILE_PATH)

    with open(DATA_FILE_PATH, 'a', encoding='utf-8') as network_csv:
        network_writer = csv.writer(network_csv)

        if not file_exists:
            network_writer.writerow([
                "time",
                "server",
                "port",
                "rtt_ms",
                "throughput_mbps", 
                "jitter_ms", 
                "lost_packets"
            ])

        network_writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            one_network_dict["server"],
            one_network_dict["port"],
            one_network_dict["rtt_ms"],
            one_network_dict["throughput_mbps"],
            one_network_dict["jitter_ms"],
            one_network_dict["lost_packets"]
        ])