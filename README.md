# SITREP: Situational Awareness Dashboard

> A self-hosted, Python-based situational awareness platform currently under active development.

SITREP is an open-source project in development, designed to consolidate geographic information, environmental conditions, emergency alerts, and infrastructure monitoring into a single dashboard.

The goal is to provide a configurable platform that allows users to monitor conditions relevant to their location, identify developing situations, and receive notifications when important changes occur.

## Project Overview

SITREP is being developed as a modular Python application, combining software development, infrastructure engineering, and automation.

The application is intended to support:

- Location-based monitoring with configurable geographic boundaries.
- Weather alerts and environmental conditions.
- Wildfire, earthquake, and other emergency information.
- Infrastructure and service availability monitoring.
- Configurable data sources and monitoring intervals.
- Notifications based on user-defined conditions.
- Historical event tracking.
- A centralized web dashboard.

The long-term goal is to make SITREP deployable by anyone interested in maintaining their own situational awareness system.

## Current Development Status

**Status: Early Development**

The project is currently focused on establishing its Python application foundation, configuration management, and automated testing.

### Completed

- GitHub repository and development workflow.
- Python JSON configuration loader.
- Latitude and longitude validation.
- Location configuration validation.
- Monitoring configuration validation.
- Automated testing using pytest.
- GitHub Actions continuous integration.
- Feature-branch development workflow.

The configuration validation components are being developed on the `feature/config-validation` branch.

The development test suite has reached more than 60 passing tests.

### In Progress

- Notification configuration validation.
- Additional automated testing.
- Configuration validation integration.
- Application architecture and component design.

### Planned

- External data-source integrations.
- Geographic event filtering.
- Event normalization and processing.
- Notification delivery.
- Historical event storage.
- REST API.
- Web-based dashboard.
- Docker Compose deployment.
- Optional Kubernetes deployment.

**SITREP is not yet a functional monitoring or emergency notification system.**

## Development Approach

SITREP is being developed incrementally, with an emphasis on maintainability, testing, and reusable components.

The project follows several principles:

- Keep application components modular.
- Validate configuration before processing data.
- Separate configuration from application logic.
- Use automated tests to verify expected behavior.
- Maintain source control through Git feature branches.
- Integrate automated testing into the development workflow.
- Avoid storing sensitive information in the repository.

The Python application and its tests are being developed independently, with AI-assisted tools potentially used for dashboard design and user-interface development.

## Configuration

SITREP uses JSON-based configuration.

The `config.example.json` file provides a template for application settings.

Users will create their own local `config.json` containing their monitoring preferences.

Configuration includes:

- Geographic location and coordinates.
- Monitoring radius.
- Refresh intervals.
- Enabled monitoring sources.
- Notification preferences.

Sensitive values, including API credentials and webhook URLs, will be provided through environment variables or mounted secrets.

Never commit:

- API keys or access tokens.
- Webhook URLs containing credentials.
- Private configuration files.
- Precise residential coordinates.
- Personal information.
- Application databases containing sensitive data.

## Testing

SITREP uses pytest for automated testing.

Current test coverage includes:

- Configuration loading.
- Latitude validation.
- Longitude validation.
- Location validation.
- Monitoring configuration validation.
- Invalid data types.
- Missing configuration fields.
- Numeric boundary conditions.
- Boolean and null input handling.

To run the tests from the project directory:

```bash
python -m pytest -v
```

GitHub Actions is configured to execute automated tests as part of the development workflow.

## Development Roadmap

### Phase 1: Application Foundation

- [x] Establish GitHub repository.
- [x] Configure GitHub Actions.
- [x] Implement JSON configuration loading.
- [x] Implement coordinate validation.
- [x] Implement location validation.
- [x] Implement monitoring configuration validation.
- [ ] Complete notification configuration validation.
- [ ] Integrate complete configuration validation.

### Phase 2: Data Collection

- [ ] Implement the first external data-source adapter.
- [ ] Normalize incoming event data.
- [ ] Implement geographic filtering.
- [ ] Track source availability and data freshness.
- [ ] Handle unavailable or degraded data sources.

### Phase 3: Alert Processing

- [ ] Implement configurable alert thresholds.
- [ ] Implement event deduplication.
- [ ] Develop notification adapters.
- [ ] Implement alert acknowledgment.
- [ ] Store historical events using SQLite.

### Phase 4: Dashboard

- [ ] Develop a REST API.
- [ ] Design the web dashboard.
- [ ] Display location-based conditions.
- [ ] Display infrastructure monitoring information.
- [ ] Implement event history and filtering.
- [ ] Add configuration management capabilities.

### Phase 5: Deployment

- [ ] Create Docker deployment configuration.
- [ ] Document self-hosted installation.
- [ ] Develop optional Kubernetes deployment manifests.
- [ ] Complete security review.
- [ ] Publish the first application release.

## Safety and Reliability

SITREP is intended to provide supplemental situational awareness information.

It is not an official emergency warning service and should never replace instructions from emergency management authorities.

The application will be designed to:

- Identify unavailable or outdated data sources.
- Distinguish verified information from calculated assessments.
- Avoid interpreting missing information as an indication of safety.
- Preserve source attribution where available.
- Clearly communicate monitoring limitations.

Users should always follow guidance from official emergency management agencies.

## Contributing

SITREP is currently being developed through small, incremental changes.

Feedback, suggestions, and constructive code reviews are welcome.

The project is publicly available so others can follow its development and the engineering decisions made along the way.

## License

An open-source license has not yet been selected.

Until a license is added, public availability of the source code does not automatically grant permission for redistribution or reuse.

Selecting an appropriate license is part of the project's development roadmap.

---

**SITREP: Situational Awareness Dashboard**

Developed and maintained by Charles Ivan Windon.