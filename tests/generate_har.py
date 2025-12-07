# Import JSON to handle HAR file formatting
import json

# Import random to generate random values used throughout the script
import random

# Import datetime and timedelta to generate realistic times
from datetime import datetime, timedelta

# Path to save the HAR file - Change the file name as needed
output_path = "dataset/sample5.har"

# Sample fake domains and example endpoints
domains = ["api.example.com", "cdn.example.com", "static.example.com"]
endpoints = {
    "api.example.com": ["/users", "/login", "/data/items", "/cart", "/checkout", "/orders"],
    "cdn.example.com": ["/assets/style.css", "/assets/main.js", "/assets/logo.png", "/assets/banner.png"],
    "static.example.com": ["/images/bg.jpg", "/images/fg.jpg"]
}

# HTTP methods and status codes
# To increase the chances of successful requests more 200 status codes are included in here
methods = ["GET", "POST"]
status_codes = [200, 200, 200, 200, 401, 401, 403, 404, 500, 500, 503, 504]  

# This functions will generate timings based on total time
# But the timings are split into different real word phases like blocked, dns, connect, send, wait, receive
# Using different ratios to try and simulate different network scenarios and appear more randomised
def generate_timings(total_time_ms):
    blocked = random.randint(0, int(total_time_ms*0.05))
    dns = random.randint(0, int(total_time_ms*0.05))
    connect = random.randint(0, int(total_time_ms*0.1))
    send = random.randint(1, int(total_time_ms*0.05))
    # wait + receive should add to roughly to remaining time
    remaining = total_time_ms - (blocked + dns + connect + send)
    wait = int(remaining * random.uniform(0.6, 0.8))
    receive = remaining - wait
    return {
        "blocked": blocked,
        "dns": dns,
        "connect": connect,
        "send": send,
        "wait": wait,
        "receive": receive
    }

# Defining a array to hold all the HAR entries
entries = []
# Specifying a start time for the requests to be generated from for convenience
start_time = datetime(2025, 12, 6, 10, 0, 0)
# Now the total entries can be specified below to generate HAR entries
# Using the loop to generate each request data randomised
for i in range(200):
    domain = random.choice(domains)
    path = random.choice(endpoints[domain])
    method = random.choices(methods, weights=[0.7, 0.3])[0]
    status = random.choice(status_codes)
    time_ms = random.randint(50, 500)
    size = random.randint(16, 8192)
    timings = generate_timings(time_ms)
    
    entry = {
        "startedDateTime": (start_time + timedelta(seconds=i)).isoformat() + "Z",
        "time": time_ms,
        "request": {
            "method": method,
            "url": f"https://{domain}{path}",
            "httpVersion": "HTTP/1.1"
        },
        "response": {
            "status": status,
            "content": { "size": size }
        },
        "timings": timings
    }
    
    entries.append(entry)

# Defining the overall HAR structure to comply with the usual HAR format
# Hardcoding the log version and creator info for ease
har_data = {
    "log": {
        "version": "1.2",
        "creator": {
            "name": "HARBrain Sample Data",
            "version": "1.0"
        },
        "entries": entries
    }
}

# Once completed save the HAR file to the specified path at the top
with open(output_path, "w", encoding="utf-8") as f:
    json.dump(har_data, f, indent=2)

# Outputting the path and number of entries generated for confirmation of completion
print(f"Sample HAR generated at {output_path} with {len(entries)} entries")
