from src.starlink_net_tracker.iperf3_server_selection import select_iperf3_server
from src.starlink_net_tracker.iperf3_tests import extract_tcp_metrics, extract_udp_metrics
import pytest, subprocess

CANDIDATE_SERVERS = [
    ("148.230.45.213", 30000), # ES
    ("ping.online.net", 5200), # FR
    ]

server = select_iperf3_server(CANDIDATE_SERVERS)
plausible_cmd = ["iperf3", "-c", server[0], "-p", str(server[1]), "-t", "5", "-J"]
timeout_cmd = ["iperf3", "-c", server[0], "-p", str(server[1]), "-t", "17", "-J"]
incorrect_port_cmd = ["iperf3", "-c", server[0], "-p", "1989", "-t", "8", "-J"]

def test_tcp_metrics_success():
    if server:
        throughput_mbps = extract_tcp_metrics(plausible_cmd)
        assert isinstance(throughput_mbps, float)

def test_tcp_metrics_timeout():
    if server:
        throughput_mbps = extract_tcp_metrics(timeout_cmd)
        assert throughput_mbps == None

def test_udp_metrics_success():
    if server:
        plausible_cmd.append("-u")
        udp_metrics = extract_udp_metrics(plausible_cmd)
        assert isinstance(udp_metrics, tuple)

def test_udp_metrics_port_as_int_err():
    if server:
        incorrect_port_cmd.append("-u")
        udp_metrics = extract_udp_metrics(incorrect_port_cmd)
        assert udp_metrics == None
