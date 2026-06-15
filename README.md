# Automated Log Health Checker

## Overview

Automated Log Health Checker is a Python-based monitoring solution that analyzes Linux system logs (`/var/log/syslog`) to identify errors, warnings, and critical events. The application generates HTML health reports and raises alerts when predefined thresholds are exceeded.

The solution is containerized using Docker, integrated with Jenkins CI/CD pipelines, and automated using Ansible for deployment and execution.

This project demonstrates practical DevOps concepts including log monitoring, automation, containerization, CI/CD, and configuration management.

---

## Features

* Analyze Linux system logs (`/var/log/syslog`)
* Detect Errors, Warnings, and Critical events
* Generate HTML health reports
* Threshold-based alerting mechanism
* Containerized using Docker
* Automated execution through Jenkins pipelines
* Deployment automation using Ansible
* Report archiving through Jenkins artifacts
* Real-time analysis of host machine logs using Docker volume mounts

---

## Architecture

```text
GitHub
   │
   ▼
Jenkins Pipeline
   │
   ▼
Ansible Playbook
   │
   ▼
Docker Container
   │
   ▼
Analyze Linux Logs (/var/log/syslog)
   │
   ▼
Generate HTML Report
   │
   ▼
Alert Detection
```

---

## Technologies Used

| Technology   | Purpose                              |
| ------------ | ------------------------------------ |
| Python       | Log parsing and report generation    |
| Docker       | Containerization                     |
| Jenkins      | CI/CD automation                     |
| Ansible      | Deployment automation                |
| Git & GitHub | Source code management               |
| Linux        | Log source and execution environment |

---

## Project Structure

```text
automated-log-health-checker/
│
├── analyzer/
│   ├── parser.py
│   ├── report_generator.py
│   ├── alert_manager.py
│   └── main.py
│
├── reports/
│
├── ansible/
│   ├── inventory.ini
│   └── deploy.yml
│
├── Dockerfile
├── Jenkinsfile
├── requirements.txt
├── README.md
└── .gitignore
```

---

## How It Works

1. The application reads Linux system logs from `/var/log/syslog`.
2. Logs are scanned for keywords indicating:

   * Errors
   * Warnings
   * Critical events
3. Matching log entries are categorized and counted.
4. An HTML report is generated summarizing system health.
5. Alert conditions are evaluated using configurable thresholds.
6. Jenkins executes the workflow automatically.
7. Reports are archived for future analysis.

---

## Prerequisites

* Linux system
* Python 3.11+
* Docker
* Jenkins
* Ansible
* Git

---

## Installation

### Clone Repository

```bash
git clone https://github.com/<your-username>/automated-log-health-checker.git

cd automated-log-health-checker
```

---

### Build Docker Image

```bash
docker build -t log-health-checker .
```

---

## Run Locally

The container requires access to the host machine's system logs.

```bash
docker run --rm \
-v /var/log/syslog:/logs/syslog:ro \
-v $(pwd)/reports:/app/reports \
log-health-checker
```

### Volume Mount Explanation

| Mount                             | Purpose                                        |
| --------------------------------- | ---------------------------------------------- |
| `/var/log/syslog:/logs/syslog:ro` | Provides access to host system logs            |
| `$(pwd)/reports:/app/reports`     | Stores generated reports outside the container |

---

## Sample Output

```text
===== LOG HEALTH REPORT =====

Counter({
    'WARNING': 456,
    'ERROR': 336,
    'CRITICAL': 24
})

ALERTS

High Error Count Detected: 336
Critical Issues Detected: 24
```

---

## Jenkins Integration

The Jenkins pipeline performs the following actions:

1. Pulls source code from GitHub
2. Executes the Ansible playbook
3. Builds the Docker image
4. Runs log analysis inside the container
5. Generates HTML reports
6. Archives generated reports as build artifacts

---

## Ansible Integration

The Ansible playbook automates:

* Docker image build
* Report directory creation
* Container execution
* Log analysis workflow

Example:

```bash
ansible-playbook \
-i ansible/inventory.ini \
ansible/deploy.yml
```

---

## Generated Report

The application generates:

```text
reports/log_health.html
```

The report includes:

* Error count
* Warning count
* Critical event count
* Matching log entries
* Generation timestamp

---

## Key Achievements

* Developed a Python-based Linux log monitoring solution.
* Automated log analysis and report generation.
* Implemented threshold-based alerting mechanisms.
* Containerized the application using Docker.
* Integrated CI/CD automation using Jenkins.
* Automated deployment and execution using Ansible.
* Improved observability by reducing manual log inspection efforts.

---

## Future Enhancements

* Email notifications
* Slack integration
* CSV report generation
* Flask-based dashboard
* Multi-server log aggregation
* Remote log collection using Ansible
* Trend analysis and historical reporting
* Integration with ELK Stack

---

## Author

**Sangavi S**

DevOps Engineer | Python Automation | Jenkins | Docker | Ansible

