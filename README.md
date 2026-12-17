
# Security Headers Checker

A beginner-friendly Python cybersecurity tool that checks websites for common HTTP security headers and identifies basic security misconfigurations.

## Features

- Accepts a website URL from the user.
- Automatically adds HTTPS when no protocol is provided.
- Checks five common HTTP security headers.
- Identifies missing security headers.
- Performs basic configuration checks.
- Calculates a security score out of 5.
- Displays a simple security rating.
- Handles connection errors and timeouts.

## Security Headers Checked

| Security Header | Purpose |
|---|---|
| Strict-Transport-Security | Enforces HTTPS connections |
| Content-Security-Policy | Helps mitigate Cross-Site Scripting (XSS) |
| X-Content-Type-Options | Prevents MIME-type sniffing |
| X-Frame-Options | Helps protect against clickjacking |
| Referrer-Policy | Controls referrer information sharing |

## Technologies Used

- Python
- Requests Library
- HTTP Response Headers

## Project Structure

```text
security-headers-checker/
│
├── security_headers.py
├── requirements.txt
├── README.md
└── venv/
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/security-headers-checker.git
```

### 2. Navigate to the project directory

```bash
cd security-headers-checker
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## Usage

Run the program:

```bash
python security_headers.py
```

Enter a website URL when prompted.

Example:

```text
Enter the website URL: google.com
```

The program will inspect the HTTP response and display the security-header report.

## Sample Output

```text
===================================
       SECURITY HEADERS CHECKER
===================================

Target: https://google.com
HTTP Status Code: 200

========== SECURITY HEADER REPORT ==========

Strict-Transport-Security: MISSING

Content-Security-Policy: MISSING

X-Content-Type-Options: MISSING

X-Frame-Options: PRESENT
  Configuration check passed

Referrer-Policy: MISSING

========== SECURITY SUMMARY ==========

Security Score: 1/5
Rating: Needs improvement

===================================
           SCAN COMPLETE
===================================
```

*Sample output is illustrative. Actual results depend on the target website's HTTP response.*

## Scoring System

Each of the five headers receives one point if it passes the project's basic configuration check.

| Score | Rating |
|---|---|
| 5/5 | All checks passed |
| 3–4/5 | Some checks passed |
| 0–2/5 | Needs improvement |

The score is a simplified project-specific indicator, not an industry-standard security rating.

## Limitations

- Performs basic security-header checks only.
- Does not conduct a complete vulnerability assessment.
- Does not deeply analyze Content Security Policy directives.
- A passing result does not guarantee that a website is secure.
- A missing header does not automatically indicate an exploitable vulnerability.

## Disclaimer

This tool is intended for educational purposes and authorized security testing.

Only scan websites and systems you own or have explicit permission to test.

## Author

Gayatri
