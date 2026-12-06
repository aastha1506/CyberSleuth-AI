import ipaddress

def analyze_ip(value: str) -> dict:
    try:
        addr = ipaddress.ip_address(value.strip())
    except ValueError:
        return {"score": 90, "risk": "High", "verdict": "Invalid IP address", "indicators": ["The supplied value is not a valid IPv4 or IPv6 address."]}
    indicators = []
    score = 0
    if addr.is_private:
        indicators.append("This is a private-use IP address, generally not directly routable on the public internet.")
    elif addr.is_loopback:
        indicators.append("This is a loopback address used by the local device.")
    elif addr.is_reserved or addr.is_multicast or addr.is_unspecified:
        indicators.append("This address belongs to a reserved, multicast, or unspecified range.")
        score += 10
    else:
        indicators.append("This is a syntactically valid public IP address. Public status does not mean malicious.")
    risk = "High" if score >= 55 else "Medium" if score >= 25 else "Low"
    return {"score": score, "risk": risk, "verdict": "Address classified; reputation not checked", "indicators": indicators}
