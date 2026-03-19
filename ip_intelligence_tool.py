import requests
import json
import logging

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

file_handler = logging.FileHandler("ip_report.log", mode="w")
terminal_handler = logging.StreamHandler()

formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
file_handler.setFormatter(formatter)
terminal_handler.setFormatter(formatter)

logger.addHandler(file_handler)
logger.addHandler(terminal_handler)

suspicious_ips = ["8.8.8.8", "1.1.1.1", "9.9.9.9"]
results = []

for ip in suspicious_ips:
    logger.info("Querying %s...", ip)
    response = requests.get(f"https://ipapi.co/{ip}/json")

    if response.status_code == 200:
        data = response.json() # convert raw json string into python dictionary which is called parsing
        ip_data = {
            "ip": data.get("ip", "Not Found."), 
            "city": data.get("city", "Not Found."),
            "country": data.get("country", "Not Found."),
            "country_name": data.get("country_name", "Not Found"), 
            "org": data.get("org", "Not Found.")
        }
        results.append(ip_data)
        logger.info(f"{ip_data['ip']} -> {ip_data['city']}, {ip_data['country_name']}, {ip_data['org']}")

    else:
        logger.warning(f"Failed to query {ip} - status {response.status_code}")

with open("ip_report.json", 'w') as file:
    json.dump(results, file, indent=4)

logger.info("Report saved to ip_report.json")