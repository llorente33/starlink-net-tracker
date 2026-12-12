from schedule import every, repeat, run_pending, CancelJob
import time, asyncio
from datetime import datetime, timedelta
from .weather_csv_exporter import store_weather_metrics
from .network_csv_exporter import store_network_metrics
from .weather_model import Weather
from .ping import ping
from .iperf3_server_selection import select_iperf3_server
from .iperf3_tests import extract_tcp_metrics, extract_udp_metrics
from .sat_track import satellite_tracking
from .sat_csv_exporter import store_satellite_metrics

current_time_plus_2 = datetime.now() + timedelta(minutes=3)
current_time = current_time_plus_2.strftime("%H:%M")

GOOGLE_DNS_SERVER = "8.8.8.8"

URL = "https://api.open-meteo.com/v1/forecast?latitude=41.339279&longitude=-4.58006&current=temperature_2m,relative_humidity_2m,precipitation,wind_speed_10m,rain,snowfall&timezone=Europe%2FBerlin"

# List of candidate servers compatible with TCP and UDP traffic
CANDIDATE_SERVERS = [
    ("148.230.45.213", 30000), # ES
    ("185.93.3.50", 5201), # ES
    ("ping.online.net", 5200), # FR
    ("ping6.online.net", 5200), # FR
    ("ping-90ms.online.net", 5200), # FR
    ("ping6-90ms.online.net", 5200), # FR
    ("speedtest.milkywan.fr", 9200), # FR
    ("iperf.online.net", 5200) # FR
    ]

MAX_ATTEMPTS = 5


network_metrics = {
    "server": None,
    "port": None,
    "rtt_ms": None,
    "throughput_mbps": None,
    "jitter_ms": None, 
    "lost_packets": None
}

satellites = {
    "total": None, 
    "monthly_deployments": None 
}

@repeat(every().day.at(current_time))
def satellite_track_once_job():
    for attempt in range(MAX_ATTEMPTS):
        satellite_data = satellite_tracking()
        if isinstance(satellite_data, tuple):
            satellites["total"] = satellite_data[0]
            satellites["monthly_deployments"] = satellite_data[1]
            store_satellite_metrics(satellites)
            print("🛰️  Satellite data was successfully captured")
            return CancelJob
        else:
            if attempt == MAX_ATTEMPTS-1:
                print("Maximum attempts were exhausted, failed satellite data extraction")
            else:
                print(f'Satellite data extraction attempt {attempt+1} failed, retrying...')

@repeat(every(3).minutes)
def ping_job():
    for attempt in range(MAX_ATTEMPTS):
        rtt_ms = ping(GOOGLE_DNS_SERVER)
        if isinstance(rtt_ms, float):
            print(f'⏱️  Ping test was successful')
            network_metrics["rtt_ms"] = rtt_ms
            break
        else:
            if attempt == MAX_ATTEMPTS-1:
                print('Maximum attempts were exhausted, failed ping')
            else:
                print(f'Ping test attempt {attempt+1} failed, retrying...')


def build_cmd(host, port):
    return ["iperf3", "-c", host, "-p", str(port), "-t", "5", "-J"]


def iperf3_job():
    for attempt in range(1, MAX_ATTEMPTS + 1):
        selected_server = select_iperf3_server(CANDIDATE_SERVERS)
        if not selected_server:
            print(f'Attempt {attempt}/{MAX_ATTEMPTS}: no server available, retrying...')
            continue

        host, port = selected_server[0], selected_server[1]
        print(f'Server {host}:{port} selected')

        tcp_stats = extract_tcp_metrics(build_cmd(host, port))
        udp_stats = extract_udp_metrics(build_cmd(host, port))

        if tcp_stats and udp_stats:
            print("🌐 TCP and UDP statistics successfully collected")
            network_metrics["server"] = host
            network_metrics["port"] = port
            network_metrics["throughput_mbps"] = tcp_stats
            network_metrics["jitter_ms"] = udp_stats[0]
            network_metrics["lost_packets"] = udp_stats[1]
            print(f'{network_metrics}')
            return network_metrics

        print(f'Attempt {attempt}/{MAX_ATTEMPTS}: '
            f'TCP {"ok" if tcp_stats else "failed"}, '
            f'UDP {"ok" if udp_stats else "failed"}, retrying...')

    print('Maximum attempts exhausted, failed TCP and UDP test')
    return None


@repeat(every(3).minutes)
def iperf3_test_and_populate_csv():
    network_metrics_dict = iperf3_job()
    if network_metrics_dict:
        store_network_metrics(network_metrics_dict)

@repeat(every(15).minutes)
def weather_job():
    for attempt in range(MAX_ATTEMPTS):
        weather_data = asyncio.run(Weather.obtain_current_weather(URL))
        if isinstance(weather_data, Weather):
            store_weather_metrics(weather_data)
            print('Weather data was successfully captured')
            break
        else:
            if attempt == MAX_ATTEMPTS-1:
                print('Maximum attempts were exhausted, failed weather request')
            else:
                print(f'Weather job attempt {attempt+1} failed, retrying...')

def run_scheduler():
    while True:
        try:
            run_pending()
            time.sleep(1)
        except KeyboardInterrupt:
            raise KeyboardInterrupt('User stopped the program')

