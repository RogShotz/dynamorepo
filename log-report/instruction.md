There is an Apache-style access log at `/app/access.log`. Parse it and write a
summary report to `/app/report.json`.

The report must be a single JSON object with exactly these keys:

1. `total_requests` — the total number of log lines (requests) in the file.
2. `unique_ips` — the number of distinct client IP addresses that made requests.
3. `top_path` — the request path (e.g. `/index.html`) that was requested more
   often than any other path.

Example output shape (values are illustrative, not the answer):

```json
{"total_requests": 42, "unique_ips": 5, "top_path": "/home"}
```

Save the file at `/app/report.json` when you are done.
