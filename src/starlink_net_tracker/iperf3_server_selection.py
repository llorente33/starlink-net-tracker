import subprocess
import json

def select_iperf3_server(servers):
    selected_server = None
    max_throughput = 0

    for server, port in servers:
        cmd = ["iperf3", "-c", server, "-p", str(port), "-t", "2", "-J"]
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=5, check=True)
        except (subprocess.CalledProcessError, subprocess.TimeoutExpired):
            continue

        json_output = json.loads(result.stdout)
        # The result is divided by a thousand because throuhgput is expressed in Mbps
        throughput = json_output["end"]["sum_received"]["bits_per_second"] / 1000000

        if throughput > max_throughput:
            max_throughput = throughput
            selected_server = (server, port)

    return selected_server