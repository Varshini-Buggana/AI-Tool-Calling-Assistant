
from prometheus_client import Counter, Histogram


# Counts the total number of API requests
REQUEST_COUNT = Counter(
    "app_requests_total",
    "Total number of API requests",
    ["endpoint"]
)


# Measures API response time
REQUEST_LATENCY = Histogram(
    "app_request_latency_seconds",
    "API request response time",
    ["endpoint"]
)
