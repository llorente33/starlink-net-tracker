import subprocess, re

def ping(server: str):
    cmd = ["ping", server, "-n", str(5)]
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=10, check=True)
        patt = r'Media = (\d+)\w*'
        found_rtt = re.search(patt, result.stdout)
        if found_rtt:
            rtt_ms = float(found_rtt.group(1))
            return rtt_ms
    except (subprocess.TimeoutExpired, subprocess.CalledProcessError):
        pass

