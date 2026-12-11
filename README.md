# Security Log Analysis

## Project Overview
This project generates synthetic security log data for a small club environment using Python.

## Log Files
The project generates three types of sample logs:

- auth.log – Linux authentication events.
- access.log – Website access records.
- windows_events.log – Windows system events.

## Data Source
All log entries are artificially generated sample data. They are not collected from real users or systems.

## Generator Script
The Python script `generate_logs.py` generates sample security events and saves them inside the logs directory.

## Analysis
Linux commands such as grep and awk will be used to identify login activities, user events, source IP addresses, and HTTP status codes.

## Project Status
Log generation and analysis are part of the project workflow. Actual command outputs will be documented after execution and testing.
