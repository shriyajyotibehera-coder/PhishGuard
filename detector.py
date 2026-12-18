
from urllib.parse import urlsplit
import ipaddress
import re


# =====================================
# KNOWN URL SHORTENING SERVICES
# =====================================

SHORTENERS = {
    "bit.ly",
    "tinyurl.com",
    "t.co",
    "cutt.ly",
    "is.gd",
    "rebrand.ly"
}


# =====================================
# SUSPICIOUS WORDS
# =====================================

SUSPICIOUS_TERMS = {
    "login",
    "verify",
    "account",
    "secure",
    "update",
    "password",
    "banking"
}


# =====================================
# CHECK DOMAIN FORMAT
# =====================================

def validate_hostname(hostname):

    if not hostname:
        raise ValueError("Website hostname is missing.")

    hostname = hostname.rstrip(".")

    if not hostname:
        raise ValueError("Invalid website hostname.")

    # Convert internationalised domain names
    try:
        ascii_hostname = hostname.encode("idna").decode("ascii").lower()

    except UnicodeError:
        raise ValueError("Invalid internationalised domain name.")

    if len(ascii_hostname) > 253:
        raise ValueError("Website hostname is too long.")

    # Check for IP address
    try:
        ipaddress.ip_address(ascii_hostname)
        return ascii_hostname, True

    except ValueError:
        pass

    # Validate domain labels
    labels = ascii_hostname.split(".")

    for label in labels:

        if not label or len(label) > 63:
            raise ValueError("Invalid domain label.")

        if not re.fullmatch(
            r"[a-z0-9](?:[a-z0-9-]*[a-z0-9])?",
            label
        ):
            raise ValueError("Invalid website hostname.")

    return ascii_hostname, False


# =====================================
# MAIN URL ANALYSIS FUNCTION
# =====================================

def analyze_url(raw_url):

    raw_url = raw_url.strip()

    if not raw_url:
        raise ValueError("Please enter a URL.")

    if len(raw_url) > 2048:
        raise ValueError("URL is too long.")

    # Reject whitespace and control characters
    if any(ord(char) <= 32 or ord(char) == 127 for char in raw_url):
        raise ValueError("URL contains invalid whitespace or characters.")

    # Parse URL
    try:
        parsed = urlsplit(raw_url)
        hostname = parsed.hostname
        port = parsed.port

    except ValueError:
        raise ValueError("Invalid URL format.")

    # Allow HTTP and HTTPS only
    if parsed.scheme.lower() not in ("http", "https"):
        raise ValueError("Only HTTP and HTTPS URLs are supported.")

    if not parsed.netloc or not hostname:
        raise ValueError("Please enter a complete website URL.")

    # Validate hostname
    hostname, is_ip_address = validate_hostname(hostname)

    score = 0
    reasons = []

    # =====================================
    # CHECK 1: HTTP
    # =====================================

    if parsed.scheme.lower() == "http":

        score += 15

        reasons.append(
            "The URL uses HTTP instead of HTTPS."
        )

    # =====================================
    # CHECK 2: IP ADDRESS
    # =====================================

    if is_ip_address:

        score += 30

        reasons.append(
            "The website uses an IP address instead of a domain name."
        )

    # =====================================
    # CHECK 3: USER INFORMATION
    # =====================================

    if parsed.username is not None or parsed.password is not None:

        score += 25

        reasons.append(
            "The URL contains user information before the hostname."
        )

    # =====================================
    # CHECK 4: PUNYCODE
    # =====================================

    labels = hostname.split(".")

    has_punycode = any(
        label.startswith("xn--")
        for label in labels
    )

    if has_punycode:

        score += 15

        reasons.append(
            "The domain contains a punycode label."
        )

    # =====================================
    # CHECK 5: MANY SUBDOMAINS
    # =====================================

    if not is_ip_address and len(labels) >= 5:

        score += 10

        reasons.append(
            "The hostname contains many subdomain levels."
        )

    # =====================================
    # CHECK 6: SUSPICIOUS WORDS
    # =====================================

    if any(
        term in hostname
        for term in SUSPICIOUS_TERMS
    ):

        score += 10

        reasons.append(
            "The hostname contains words commonly seen in phishing links."
        )

    # =====================================
    # CHECK 7: URL SHORTENERS
    # =====================================

    if any(
        hostname == domain or hostname.endswith("." + domain)
        for domain in SHORTENERS
    ):

        score += 10

        reasons.append(
            "The URL uses a known shortening service."
        )

    # =====================================
    # CHECK 8: NON-STANDARD PORT
    # =====================================

    if port is not None and port not in (80, 443):

        score += 10

        reasons.append(
            "The URL uses a non-standard web port."
        )

    # =====================================
    # CHECK 9: LONG HOSTNAME
    # =====================================

    if len(hostname) > 50:

        score += 10

        reasons.append(
            "The hostname is unusually long."
        )

    # =====================================
    # CHECK 10: MANY HYPHENS
    # =====================================

    # Ignore hyphens used by punycode encoding
    normal_labels = [
        label for label in labels
        if not label.startswith("xn--")
    ]

    hyphen_count = sum(
        label.count("-")
        for label in normal_labels
    )

    if hyphen_count >= 4:

        score += 10

        reasons.append(
            "The hostname contains an unusually high number of hyphens."
        )

    # =====================================
    # LIMIT SCORE
    # =====================================

    score = min(score, 100)

    # =====================================
    # DETERMINE RISK LEVEL
    # =====================================

    if score >= 50:

        risk_level = "High"

    elif score >= 25:

        risk_level = "Medium"

    else:

        risk_level = "Low"

    # =====================================
    # DEFAULT EXPLANATION
    # =====================================

    if not reasons:

        reasons.append(
            "No obvious warning signs were found in the URL structure."
        )

    # =====================================
    # RETURN RESULTS
    # =====================================

    return {
        "url": raw_url,
        "risk_score": score,
        "risk_level": risk_level,
        "reasons": reasons,
        "message": (
            "This is a heuristic assessment, "
            "not a guarantee that the website is safe or malicious."
        )
    }
