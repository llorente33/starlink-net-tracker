import subprocess
import json

def extract_tcp_metrics(command: list):
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=15, check=True)
        tcp_results = json.loads(result.stdout)
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired, json.JSONDecodeError) as e:
        print('TCP data could not be extracted')
        print(e)
        return
    return round(tcp_results["end"]["sum_received"]["bits_per_second"] / 1000000, 2)

def extract_udp_metrics(command: list):
    command.append("-u")
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=15, check=True)
        udp_results = json.loads(result.stdout)
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired, json.JSONDecodeError) as e:
        print('UDP data could not be extracted')
        print(e)
        return
    jitter_ms = round(udp_results["end"]["sum"]["jitter_ms"], 2)
    lost_packets = round(udp_results["end"]["sum"]["lost_packets"], 2)

    return (jitter_ms, lost_packets)