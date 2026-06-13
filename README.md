# Server Health Monitoring Dashboard

## Overview

Server Health Monitoring Dashboard is a Python Flask-based web application that monitors server health metrics such as CPU Usage, Memory Usage, and Disk Usage in real time. The system also tracks log activities, generates alerts, sends email notifications, and allows users to download reports in PDF and Excel formats.

## Features

* User Login & Logout Authentication
* Session Management
* Real-Time CPU Monitoring
* Real-Time Memory Monitoring
* Real-Time Disk Monitoring
* Error, Warning, and Info Log Tracking
* Alert Generation System
* User Activity Tracking
* PDF Report Download
* Excel Report Download
* Interactive Charts using Chart.js
* MySQL Database Integration
* Git & GitHub Version Control

## Tech Stack

### Backend

* Python
* Flask

### Database

* MySQL

### Frontend

* HTML
* CSS
* JavaScript
* Chart.js

### Tools

* Git
* GitHub
* VS Code

## Project Structure

server_health_log_analysis/

├── app.py

├── database.py

├── monitor.py

├── scheduler.py

├── report.py

├── excel_report.py

├── email_alert.py

├── log_analyzer.py

├── templates/

│ ├── login.html

│ └── dashboard.html

├── ServerHealthReport.pdf

├── ServerHealthReport.xlsx

└── server.log

## Installation

1. Clone Repository

git clone https://github.com/aashutoshk792-web/server-health-log-analysis.git

2. Open Project Folder

cd server-health-log-analysis

3. Create Virtual Environment

python -m venv venv

4. Activate Virtual Environment

Windows:

venv\Scripts\activate

5. Install Dependencies

pip install flask mysql-connector-python psutil pandas openpyxl reportlab

6. Run Application

python app.py

7. Open Browser

http://127.0.0.1:5000

## Future Enhancements

* Docker Deployment
* Cloud Deployment (AWS/Azure)
* Email Alert Improvements
* User Roles & Permissions
* Real-Time WebSocket Monitoring

## Author

Aasutosh Kumar Sah

Python Developer | Junior Data Analyst
