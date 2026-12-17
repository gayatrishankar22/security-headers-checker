
import requests
from urllib.parse import urlparse


# -----------------------------------
# 1. Get and validate website URL
# -----------------------------------

def get_url():
    url = input("Enter the website URL: ").strip()

    if not url:
        print("Error: URL cannot be empty.")
        return None

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    parsed_url = urlparse(url)

    if not parsed_url.hostname or "." not in parsed_url.hostname:
        print("Error: Please enter a valid website URL.")
        return None

    return url


# -----------------------------------
# 2. Send HTTP request
# -----------------------------------

def send_request(url):
    try:
        response = requests.get(url, timeout=10)
        return response

    except requests.exceptions.RequestException as error:
        print("\nError: Unable to connect to the website.")
        print("Details:", error)
        return None


# -----------------------------------
# 3. Check security headers
# -----------------------------------

def check_security_headers(response):

    security_headers = [
        "Strict-Transport-Security",
        "Content-Security-Policy",
        "X-Content-Type-Options",
        "X-Frame-Options",
        "Referrer-Policy"
    ]

    score = 0

    print("\n========== SECURITY HEADER REPORT ==========")

    for header in security_headers:

        value = response.headers.get(header)

        if not value:
            print(f"\n{header}: MISSING")
            continue

        print(f"\n{header}: PRESENT")

        is_secure = False

        # HSTS check
        if header == "Strict-Transport-Security":

            if "max-age=0" not in value.lower() and "max-age=" in value.lower():
                is_secure = True
                print("  Basic HSTS check passed")
            else:
                print("  Weak HSTS configuration")

        # X-Content-Type-Options check
        elif header == "X-Content-Type-Options":

            if value.lower() == "nosniff":
                is_secure = True
                print("  Configuration check passed")
            else:
                print("  Weak configuration")

        # X-Frame-Options check
        elif header == "X-Frame-Options":

            if value.upper() in ["DENY", "SAMEORIGIN"]:
                is_secure = True
                print("  Configuration check passed")
            else:
                print("  Weak or unexpected configuration")

        # Content-Security-Policy check
        elif header == "Content-Security-Policy":

            if "unsafe-inline" not in value.lower():
                is_secure = True
                print("  No unsafe-inline directive detected")
            else:
                print("  Warning: Contains unsafe-inline")

        # Referrer-Policy check
        elif header == "Referrer-Policy":

            allowed_values = [
                "no-referrer",
                "same-origin",
                "strict-origin",
                "strict-origin-when-cross-origin"
            ]

            if value.lower() in allowed_values:
                is_secure = True
                print("  Recognized policy")
            else:
                print("  Weak or unexpected policy")

        if is_secure:
            score += 1

    return score


# -----------------------------------
# 4. Display security rating
# -----------------------------------

def display_rating(score):

    print("\n========== SECURITY SUMMARY ==========")

    print(f"Security Score: {score}/5")

    if score == 5:
        print("Rating: All checks passed")

    elif score >= 3:
        print("Rating: Some checks passed")

    else:
        print("Rating: Needs improvement")


# -----------------------------------
# 5. Main function
# -----------------------------------

def main():

    print("===================================")
    print("       SECURITY HEADERS CHECKER")
    print("===================================")

    url = get_url()

    if url is None:
        return

    response = send_request(url)

    if response is None:
        return

    print("\nTarget:", url)
    print("HTTP Status Code:", response.status_code)

    score = check_security_headers(response)

    display_rating(score)

    print("\n===================================")
    print("           SCAN COMPLETE")
    print("===================================")


if __name__ == "__main__":
    main()
