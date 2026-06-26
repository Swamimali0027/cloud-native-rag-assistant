# Observability Basics

Observability is the ability to understand the internal state of a system from the data it produces. It is commonly described through three signals: metrics, logs, and traces.

## Metrics
Metrics are numeric measurements collected over time, such as request rate, error rate, and latency. They are cheap to store and ideal for dashboards and alerting. Prometheus is a widely used system that scrapes metrics from targets and stores them as time series.

## Prometheus and PromQL
Prometheus pulls metrics from instrumented targets at regular intervals. Its query language, PromQL, lets you aggregate and transform time series, for example to calculate the rate of HTTP errors over the last five minutes.

## Grafana
Grafana is a visualisation tool that connects to data sources such as Prometheus and renders dashboards. Teams use Grafana to watch system health in real time and to investigate incidents.

## Golden Signals
A common starting point for monitoring is the four golden signals: latency, traffic, errors, and saturation. Tracking these gives a strong baseline view of whether a service is healthy and where problems are emerging.
