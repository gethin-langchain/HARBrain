# Using the built function in the utils.py to load and extract data from a HAR file.
from harbrain.utils import load_har_file, extract_entries

# Using the built functions in the analysis.py to manipulate the data identified from the HAR
# and provide key data to the user regarding latency, error stats, request speeds, and group the data by domain and endpoints.
from harbrain.analysis import (
    backend_latency_stats,
    error_rate,
    slow_requests,
    group_by_domain,
    group_by_endpoint
)

# import the json module for pretty printing results
import json

# Specifying path to sample HAR file to test agains
HAR_PATH = "dataset/sample2.har"

# Helps the data to be displayed in a pretty readable format by indenting the output
def pretty(obj):
    print(json.dumps(obj, indent=2))

# Loads HAR and extract entries
har_json = load_har_file(HAR_PATH)
entries = extract_entries(har_json)
print(f"Loaded {len(entries)} entries.\n")

# Displays the backend latency stats outcome
print("=== Backend Latency Stats ===")
pretty(backend_latency_stats(entries))
print()

# Displays the error rate found in the HAR
print("=== Error Rate ===")
pretty(error_rate(entries))
print()

# Outlines any slow requests (>300ms)
print("=== Slow Requests (>300ms) ===")
slow = slow_requests(entries, threshold_ms=300)
pretty(slow)
print(f"Slow request count: {len(slow)}\n")

# Displays the requests by domain
print("=== Group by Domain ===")
pretty(group_by_domain(entries))
print()

# Displays the requests by endpoint
print("=== Group by Endpoint ===")
pretty(group_by_endpoint(entries))
print()
