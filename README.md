# API Health Monitoring Dashboard

A Python-based API monitoring system that checks the availability, response time, HTTP status codes, and JSON responses of multiple REST APIs. The application also logs API events and generates CSV reports for monitoring and analysis.

---

## Features

- Monitor multiple REST APIs
- Check HTTP status codes
- Measure API response times
- Validate JSON responses
- Log successful and failed API requests
- Generate CSV reports
- Exception handling for network failures

---

## Technologies Used

- Python
- Requests
- REST APIs
- HTTP
- JSON
- Logging
- CSV
- Git

---

## Project Structure

```
API-Health-Monitor/
│
├── main.py
├── api_checker.py
├── logger.py
├── config.py
├── requirements.txt
├── README.md
├── monitor.log
└── report.csv
```

---

## Installation

```bash
pip install -r requirements.txt
```

---

## Run the Project

```bash
python main.py
```

---

## Sample Output

```
=========================================================
API HEALTH MONITOR REPORT
=========================================================

API           : GitHub API
Status        : UP
HTTP Code     : 200
Response Time : 0.182 sec
JSON          : Valid JSON
```

---

## Skills Demonstrated

- Python Programming
- REST API Integration
- HTTP Protocol
- JSON Parsing
- Logging
- Exception Handling
- API Monitoring
- Automation
- CSV Report Generation
- File Handling

---

## Future Improvements

- Email notifications when an API goes down
- Flask Web Dashboard
- Response time graphs
- Docker support
- Unit Testing
- Automatic scheduling using Cron