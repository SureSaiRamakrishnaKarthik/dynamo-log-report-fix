There is an Apache-style access log at /app/access.log. Parse it and write a summary
report as JSON to /app/report.json.

The report must be a single JSON object with exactly these three fields:

1. "total_requests" — the total number of log lines (requests) in the file.
2. "unique_ips" — the number of distinct client IP addresses that appear in the file.
3. "top_path" — the request path (e.g. "/index.html") that appears most often across all requests.

Write the file to /app/report.json and nothing else is required.
