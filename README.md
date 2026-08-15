#  API Security Scanner

##  Overview
This project is a Unified API Security Scanner that detects common API vulnerabilities such as:
- Broken Authentication
- Broken Object Level Authorization (BOLA)
- Excessive Data Exposure (EDE)

The tool automates authentication, simulates multiple users, and analyzes API responses to identify security issues.


##  Features

-  Automatic JWT token extraction
-  Multi-user simulation (Admin & User)
-  Detection of:
  - Broken Authentication
  - BOLA
  - Excessive Data Exposure
-  Severity classification (High / Medium / Low)
-  Supports GET and POST methods
-  Unified vulnerability report



##  Tech Stack

- Python
- Requests Library
- REST API Testing



##  Installation

```bash
git clone https://github.com/your-username/api-security-scanner.git
cd api-security-scanner
pip install -r requirements.txt
```


##  Structure
```bash
api-security-scanner/
│
├── main.py
├── excessive_data_exposure.py
├── scanner/
│   ├── broken_auth.py
│   ├── bola_scanner.py
├── README.md  
```

##  Project Workflow

1. User provides API endpoint and HTTP method
2. Scanner authenticates with the target application
3. JWT token is extracted automatically
4. Requests are sent to the API
5. Broken Authentication checks are performed
6. BOLA checks are executed using multi-user simulation
7. API responses are analyzed for Excessive Data Exposure
8. Severity levels are assigned
9. Final vulnerability report is generated

---
Made with ❤️ by Himavanth A Bhat
