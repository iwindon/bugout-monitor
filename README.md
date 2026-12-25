# BugOut Monitor

> **Early development:** A public, learning-driven Python project for configurable, self-hosted situational awareness and household preparedness.

## Ultimate goal

Build a modular application that lets anyone deploy their own monitoring system, select a location and alert radius, connect supported public data sources using their own credentials where required, and choose how to receive notifications. The system will consolidate relevant official alerts and other verified observations, show data freshness and source health, maintain alert history, and provide a usable dashboard for reviewing conditions and preparedness status.

**Safety:** BugOut Monitor is supplemental information, not an official warning service. It will never represent calculated risk as an official evacuation order. Missing, delayed, or failed feeds must be marked **unknown/degraded**, never silently treated as safe. Always follow official emergency authorities.

## Why this project exists

This is a from-scratch Python learning and portfolio project. The maintainer writes the Python application, data processing, API adapters, and tests independently. Microsoft/GitHub Copilot may assist with the visual UI. The repository will document its evolution openly, including architectural decisions and lessons learned.

## Planned capabilities (not implemented yet)

- Configurable household region, coordinates, monitoring radius, refresh intervals, and enabled sources.
- Modular adapters for official weather, wildfire, earthquake, road and infrastructure information, subject to source availability and terms.
- Source timestamps, freshness checks, and explicit unavailable/unknown states.
- Configurable severity thresholds, deduplication, acknowledgment, and opt-in notification destinations.
- Local event history, responsive dashboard, Docker Compose deployment, and optional Kubernetes deployment.
- Automated tests, GitHub Actions CI, and documentation for self-hosters.

## Current status

**Milestone 0: Repository foundation.** No live monitoring, notification, or emergency decision functionality is available yet.

## Configuration design

The future application will use `config.example.json` as a documented template. Users will create their own ignored `config.json` for location and preferences, and provide API keys and webhook URLs through environment variables or mounted secrets.

Never commit precise home coordinates, `.env`, tokens, webhook URLs, databases, or personal information. Example values are fictitious.

## Development roadmap

1. Repository and CI foundation.
2. Python JSON configuration loader and validation.
3. First official data-source adapter and offline fixtures.
4. Normalized events, geographic relevance, and stale-data handling.
5. Alert rules, deduplication, and notification adapters.
6. SQLite persistence and retention.
7. Web API and Copilot-assisted dashboard.
8. Docker Compose, optional K3s, security review, and tagged release.

## Contributing and testing

This repository is intentionally being built in small, reviewed increments. Issues and feedback are welcome; please do not post real credentials, precise residential coordinates, or private webhook endpoints. Tests and installation commands will be documented when the first Python module is implemented.

## License

A license has not yet been selected. Until one is added, public visibility does not automatically grant reuse rights. Selecting an open-source license is an early repository task.
