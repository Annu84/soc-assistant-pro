attack_patterns = [
    "Brute Force Attack: Multiple failed login attempts (usually 5+) from the same IP address in a short time window. Severity: High. Action: Block source IP and notify user.",
    "SQL Injection (SQLi): Attempts to inject malicious SQL code through input fields like usernames. Keywords include 'OR 1=1', '--', or 'DROP TABLE'. Severity: Critical. Action: Sanitize inputs and check web logs.",
    "Resource Exhaustion (DDoS): A massive spike in connection requests from a single source or multiple sources, aiming to overwhelm server resources. Severity: High. Action: Rate limit IP or use a CDN/WAF.",
    "Unauthorized Access (Time Anomaly): Successful login by an administrative or sensitive account during non-business hours (e.g., midnight to 5 AM). Severity: Medium. Action: Verify with account owner.",
    "Credential Stuffing: Large-scale automated login attempts using list of stolen credentials. Characterized by many different usernames from one IP. Severity: High. Action: Enable MFA.",
    "Port Scanning: Systematic scanning of many ports on a single host. Reconnissance phase. Severity: Low. Action: Monitor IP for further activity.",
    "Privilege Escalation: User switching from a low-privilege role to a higher one without authorization. Severity: Critical. Action: Revoke permissions immediately.",
    "Data Exfiltration: Large volume of data moving from the internal network to an external IP. Severity: Critical. Action: Intercept network traffic and kill connection.",
    "Insider Threat: Legitimate user accessing files they don't normally use. Severity: Medium. Action: Manager review requested.",
    "Malware Beaconing: Predictable, repeated traffic to an external Command & Control server. Severity: High. Action: Isolate infected host."
]