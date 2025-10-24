#!/usr/bin/env python3
"""
URL configuration for bounty platforms
"""

# Base URLs
SUPERTEAM_BASE_URL = "https://superteam.fun"
EARN_SUPERTEAM_BASE_URL = "https://earn.superteam.fun"

# API endpoints
API_ENDPOINTS = {
    "bounties": "/api/bounties",
    "bounty_detail": "/api/bounties/{slug}",
    "submissions": "/api/submissions",
}

# URL patterns
URL_PATTERNS = {
    "bounty_page": "/bounties/{slug}",
    "submission_page": "/bounties/{slug}/submissions",
    "profile_page": "/t/{username}",
}

# Full URL builders
def get_bounty_url(slug: str) -> str:
    """Get full bounty URL from slug"""
    return f"{EARN_SUPERTEAM_BASE_URL}/bounties/{slug}"

def get_api_url(endpoint: str, **kwargs) -> str:
    """Get full API URL"""
    endpoint_template = API_ENDPOINTS.get(endpoint, "")
    if kwargs:
        endpoint_template = endpoint_template.format(**kwargs)
    return f"{EARN_SUPERTEAM_BASE_URL}{endpoint_template}"

# Default headers for requests
DEFAULT_HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept-Encoding": "gzip, deflate, br",
    "Connection": "keep-alive",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "same-origin",
}

# Domain mappings for URL fixes
DOMAIN_MAPPINGS = {
    "superteam.fun": "earn.superteam.fun",
    "www.superteam.fun": "earn.superteam.fun",
}