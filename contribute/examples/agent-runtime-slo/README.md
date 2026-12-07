# Agent runtime SLO dashboard

Import dashboard.json in a disposable Grafana instance and select a Prometheus data source through the dashboard variable. The four time-series panels show per-service tool-call rate, tool-error ratio, p95 tool latency from classic histogram buckets and token throughput. Instrument agent_tool_calls_total{service,outcome}, agent_tool_duration_seconds_bucket{service,le}, and agent_tokens_total{service} as counters; outcome=error identifies failed calls. The ratio handles absent error series when total traffic exists and excludes zero-traffic series. Missing telemetry is not a healthy signal.

Use stable bounded service labels and avoid prompts, tenant identifiers or run IDs in metric labels. Set appropriate data-source permissions. Histogram quantiles are estimates based on configured buckets; token throughput is not monetary cost. This dashboard is read-only, not an alert or automated remediation system. Adjust scrape windows for actual deployment. The schema version is an import target and requires a real Grafana import check.

Run python3 test_dashboard.py for static JSON contract checks. Also verify live PromQL against test telemetry and inspect rendering in Grafana before upstream submission. No runtime change or new dependency.
