#!/usr/bin/env python3
"""
Configuration settings for Superteam Bounty Extractor
"""

import os
from pathlib import Path

# Project root directory
PROJECT_ROOT = Path(__file__).parent.parent

# Data directories
DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
CACHE_DIR = DATA_DIR / "cache"

# Output directories
OUTPUT_DIR = PROJECT_ROOT / "output"
BOUNTIES_OUTPUT_DIR = OUTPUT_DIR / "bounties"
PRIZES_OUTPUT_DIR = OUTPUT_DIR / "prizes"
REPORTS_OUTPUT_DIR = OUTPUT_DIR / "reports"

# File names
BOUNTY_LINKS_FILE = "bounty_links.txt"
PROCESSED_BOUNTIES_FILE = "processed_bounties.json"
BOUNTY_DESCRIPTIONS_FILE = "bounty_descriptions.json"
PRIZE_RESULTS_FILE = "prize_results.json"

# Scraping settings
SCRAPING_DELAY = 1  # seconds between requests
MAX_RETRIES = 3
TIMEOUT = 30  # seconds

# Playwright settings
PLAYWRIGHT_HEADLESS = True
PLAYWRIGHT_TIMEOUT = 30000  # milliseconds
PLAYWRIGHT_WAIT_FOR_LOAD_STATE = "networkidle"

# Logging settings
LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
LOG_FILE = PROJECT_ROOT / "logs" / "bounty_extractor.log"

# API settings
API_RATE_LIMIT = 1  # requests per second
API_TIMEOUT = 30  # seconds

# Create directories if they don't exist
for directory in [DATA_DIR, RAW_DATA_DIR, PROCESSED_DATA_DIR, CACHE_DIR, 
                  OUTPUT_DIR, BOUNTIES_OUTPUT_DIR, PRIZES_OUTPUT_DIR, REPORTS_OUTPUT_DIR]:
    directory.mkdir(parents=True, exist_ok=True)