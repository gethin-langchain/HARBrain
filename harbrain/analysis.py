# Imports the urlparse module to help parse the URLs in the HAR entries for the grouping by domain and endpoint functions
from urllib.parse import urlparse

# Function to analyse the requests in the HAR entries to identify performance issues specifically the latency
def backend_latency_stats(entries):
    # Validates to make sure there are requests to analyse if there are no entries then it will set the values to 0 and return
    if not entries:
        return {
            "total_requests": 0,
            "avg_time_ms": 0,
            "min_time_ms": 0,
            "max_time_ms": 0
        }

    # This will iterate and collect each of the requests time in milliseconds
    times = [entry.get("time_ms", 0) for entry in entries]

    # Then it will return the calculated results for the total request time take, average across all requests, and then the minimum and maximum time taken for a single request
    return {
        "total_requests": len(times),
        "avg_time_ms": sum(times) / len(times),
        "min_time_ms": min(times),
        "max_time_ms": max(times),
    }

# Function to analyse each of the requests in the HAR to idendify if there was any errors and calculate the error rate
def error_rate(entries):
    # Validates to make sure there are requests to analyse if there are no requests then it will set the values to 0 and return
    if not entries:
        return {"error_count": 0, "total": 0, "error_rate": 0}

    # This will filter out any requests have a status code of more than or equal to 400 (This indicates a client or server error i.e 401 unauthorised creds, 403 incorrect permissions, 413 payload too large, etc)
    errors = [entry for entry in entries if entry.get("status", 200) >= 400]

    #  Now we will return a count of the errors found, the total number of requests analysed, and then calculate the error rate.
    return {
        "error_count": len(errors),
        "total": len(entries),
        "error_rate": len(errors) / len(entries)
    }

# Function to identify any slow requests based on a threshold value of more than 300ms
def slow_requests(entries, threshold_ms=300):
    # Returns a list of requests that took longer than the 300ms threshold and returns the list
    return [entry for entry in entries if entry.get("time_ms", 0) > threshold_ms]

# Function to group the request by the domain names
def group_by_domain(entries):
    # Initialises an empty dictionary
    groups = {}
    # Loops over each of the entries
    for entry in entries:
        # Extracts the domain from the URL
        domain = urlparse(entry.get("url", "")).netloc
        # Adds the entry to the dictionary under the domain key identified
        groups.setdefault(domain, []).append(entry)
    # Returns the dictionary of grouped domains
    return groups

# Function to group the requests by the endpoint paths
def group_by_endpoint(entries):
    # Initialises an empty dictionary
    groups = {}
    # Loops over each of the entries
    for entry in entries:
        # Extracts the path from the URL
        path = urlparse(entry.get("url", "")).path
        # Adds the entry to the dictionary under the path key identified
        groups.setdefault(path, []).append(entry)
    # Returns the dictionary of grouped endpoints
    return groups