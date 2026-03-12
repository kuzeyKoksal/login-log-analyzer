# Login Log Analyzer

A Python tool for analyzing authentication logs and detecting suspicious login activity.  
The program processes login attempts from a log file, computes statistics for each user, and generates a security report summarizing authentication behavior.

---

## Project Context

This project was developed as part of coursework at **Politecnico di Torino (PoliTo)**.  
The goal of the project was to practice **file processing, data analysis, and basic security log analysis using Python**.

---

## Features

- Parse login attempts from a structured log file
- Count successful (OK) and failed (FAIL) login attempts
- Track the number of unique IP addresses used by each user
- Compute the maximum number of consecutive failed login attempts
- Detect suspicious users based on repeated login failures
- Generate a structured summary report

---

## Input File Format

The program reads an input file called:

logs.txt

Each line represents a login attempt and contains the following fields separated by `:` :

date-time:username:IP_address:result

Example:

2026-01-13 08:01:Mark:192.168.1.10:OK  
2026-01-13 08:05:Mark:192.168.1.10:FAIL  
2026-01-13 08:06:Mark:192.168.1.10:FAIL  
2026-01-13 08:07:Mark:192.168.1.10:FAIL  
2026-01-13 08:08:Mark:192.168.1.10:OK  

Possible results:
- OK → successful login
- FAIL → failed login

---

## Output

The program generates an output file:

report.txt

The report contains a summary of statistics for each user:

- number of successful logins
- number of failed logins
- number of unique IP addresses used
- maximum number of consecutive failed login attempts

Example output format:

Users  
mark   OK=2   FAIL=5   IPs=2   MAX_FAIL_CONSEC=3  
alice  OK=1   FAIL=1   IPs=1   MAX_FAIL_CONSEC=1  
sophie OK=2   FAIL=2   IPs=1   MAX_FAIL_CONSEC=2  

Suspicious users  
mark

A user is considered suspicious if they have **3 or more consecutive failed login attempts**.

---

## How to Run

Make sure `logs.txt` is in the same directory as the program.

Run the script:

python main.py

After execution, the program will generate:

report.txt

---

## Technologies

- Python
- File processing
- Dictionaries and sets
- Log analysis

---

## Learning Objectives

- Parsing structured text files
- Aggregating user statistics
- Detecting suspicious patterns in authentication logs
- Working with Python data structures
