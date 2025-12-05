# This script is handling the reading, parsing and extraction of data needed from the HAR files that will be passed in.
# Importing json module as HAR files are in JSON format making the data handling easier
import json

# This function will read the HAR file and parse it into a dictionary and return it.
def load_har_file(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)

# This function will extract relevant information from HAR entries specifically URL, method, status, response time, and response size by looping over each entry.
def extract_entries(har_json):
    entries = har_json.get("log", {}).get("entries", [])
    extracted = []
    for entry in entries:
        extracted.append({
            "url": entry["request"]["url"],
            "method": entry["request"]["method"],
            "status": entry["response"]["status"],
            "time_ms": entry.get("time", 0),
            "size_bytes": entry["response"].get("content", {}).get("size"),
        })
    return extracted