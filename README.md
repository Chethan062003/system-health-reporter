# System Health Reporter

CLI tool that generates system diagnostics reports.

## Features

- CPU information
- Memory information
- Disk information
- Running processes
- HTML report generation
- Rotating log files
- Graceful fallback handling

## Installation and run

```bash

venv\\Scripts\\activate


pip install -r requirements.txt

pip install -e .

system-health-report

open reports/system_report.html