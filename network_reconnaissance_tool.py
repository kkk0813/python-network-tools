import logging
import subprocess
import socket
import requests
import json
import time

# create logger object
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

# create handler objects
file_handler = logging.FileHandler("recon_report.log", mode='w')
console_handler = logging.StreamHandler()

# assign format to both handler objects
formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
file_handler.setFormatter(formatter)
console_handler.setFormatter(formatter)

# add handlers
logger.addHandler(file_handler)
logger.addHandler(console_handler)

targets = ["8.8.8.8", "1.1.1.1", "9.9.9.9"]
ports = [22, 80, 443, 3389]
results = []

for target in targets:
    logger.info(f"Start recon on {target}")
    ping_check = subprocess.run(["ping", "-n", "2", target], capture_output=True, text=True, timeout=10)

    if ping_check.returncode == 0:
        logger.info("%s is reachable", target)
    else:
        logger.warning("%s is unreachable", target)

    open_ports = []

    for port in ports:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(1)
            socket_closed = s.connect_ex((target, port))

            if socket_closed == 0:
                open_ports.append(port)

    if open_ports:        
        logger.info("%s open ports: %s", target, open_ports)
    else:
        logger.info("No open ports found on %s", target)

    response = requests.get(f"https://ipapi.co/{target}/json/")

    if response.status_code == 200:
        data = response.json()
        ip = data.get("ip", "Not Found")
        city = data.get("city", "Not Found")
        country_name = data.get("country_name", "Not found")
        org = data.get("org", "Not found")

        logger.info("%s -> %s, %s, %s", target, city, country_name, org)

    else:
        logger.warning("Geolocation failed for %s - status %d", target, response.status_code)
        ip, city, country_name, org = target, "Unavailable", "Unavailable", "Unavailable"

    target_result = {
        "ip": ip,
        "reachable": (ping_check.returncode == 0),
        "open_ports": open_ports,
        "city": city,
        "country_name":  country_name,
        "org": org
    }
    results.append(target_result)

    time.sleep(2)

with open("recon_report.json", "w") as file:
    json.dump(results, file, indent=4)

logger.info("Recon complete. Report saved to recon_report.json")