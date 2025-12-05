"""
HARBrain Analysis Module
Functions to analyze HAR entries by latency, timing ratios, error patterns,
and request segmentation.
"""

def backend_latency_stats(entries):
    """
    Compute basic latency statistics for all HAR entries.

    Returns:
        dict: {
            "total_requests": int,
            "avg_time_ms": float,
            "min_time_ms": float,
            "max_time_ms": float
        }
    """
    if not entries:
        return {
            "total_requests": 0,
            "avg_time_ms": 0,
            "min_time_ms": 0,
            "max_time_ms": 0
        }

    times = [entry.get("time_ms", 0) for entry in entries]

    return {
        "total_requests": len(times),
        "avg_time_ms": sum(times) / len(times),
        "min_time_ms": min(times),
        "max_time_ms": max(times),
    }

def error_rate(entries):
    """
    Count number of non-200 responses.

    Returns:
        dict: {
            "error_count": int,
            "total": int,
            "error_rate": float
        }
    """
    if not entries:
        return {"error_count": 0, "total": 0, "error_rate": 0}

    errors = [entry for entry in entries if entry.get("status", 200) >= 400]

    return {
        "error_count": len(errors),
        "total": len(entries),
        "error_rate": len(errors) / len(entries)
    }

def slow_requests(entries, threshold_ms=300):
    """
    Find all requests slower than a threshold.

    Returns:
        list[dict]: Slow entries
    """
    return [entry for entry in entries if entry.get("time_ms", 0) > threshold_ms]

def group_by_domain(entries):
    """
    Group entries by top-level domain.

    Returns:
        dict[str, list[entries]]
    """
    from urllib.parse import urlparse

    groups = {}
    for entry in entries:
        domain = urlparse(entry.get("url", "")).netloc
        groups.setdefault(domain, []).append(entry)

    return groups

def group_by_endpoint(entries):
    """
    Group entries by URL path (without domain).

    Returns:
        dict[str, list[entries]]
    """
    from urllib.parse import urlparse

    groups = {}
    for entry in entries:
        path = urlparse(entry.get("url", "")).path
        groups.setdefault(path, []).append(entry)

    return groups