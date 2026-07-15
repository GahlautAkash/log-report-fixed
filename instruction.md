There is an Apache-style access log located at /app/access.log.

Analyze the log and write a JSON report to /app/report.json.

Success criteria:

1. Create the report at /app/report.json.
2. The report must be valid JSON.
3. Include a field named "total_requests" containing the total number of log entries.
4. Include a field named "unique_ips" containing the number of unique client IP addresses.
5. Include a field named "top_path" containing the most frequently requested path.