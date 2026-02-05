# Wi-Fi Security Analyzer (Ethical Hacking Minor Project)

## Project Overview
Wi-Fi Security Analyzer is a simple ethical hacking minor project developed using Python.
It helps users check their connected Wi-Fi details and analyze the security level based on encryption type.

This project is for educational purposes only.

## Features
- Detect Connected Wi-Fi SSID
- Detect Authentication Type (WPA2/WPA3/WEP/Open)
- Detect Cipher Type
- Detect Signal Strength
- Generate Security Report

## Technology Used
- Python
- Windows netsh wlan command

## How to Run
### Step 1: Install Python
Make sure Python is installed.

### Step 2: Run the program
python wifi_analyzer.py

## Output
The tool displays:
- Wi-Fi Name (SSID)
- Authentication type
- Encryption type
- Signal strength
- Security rating

## Note
This project works only in Windows because it uses `netsh wlan` commands.
