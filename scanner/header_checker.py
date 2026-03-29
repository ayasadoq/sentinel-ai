import requests

SECURITY_HEADERS = {
    "Content-Security-Policy": "Prevents XSS by controlling allowed content sources.",
    "X-Frame-Options": "Blocks clickjacking via iframes.",
    "Strict-Transport-Security": "Forces HTTPS connections.",
    "X-Content-Type-Options": "Stops MIME-type sniffing.",
    "Referrer-Policy": "Controls how much referrer info is sent.",
    "Permissions-Policy": "Restricts browser features like camera/mic.",
}

def check_headers(url: str) -> dict:
    result = {"url": url, "missing": [], "present": [], "error": None}
    try:
        response = requests.get(url, timeout=10, allow_redirects=True)
        headers = response.headers
        for header, description in SECURITY_HEADERS.items():
            if header in headers:
                result["present"].append({"header": header, "value": headers[header]})
            else:
                result["missing"].append({"header": header, "why_it_matters": description})
    except requests.RequestException as e:
        result["error"] = str(e)
    return result