#!/usr/bin/env python3
"""
🐉 GOD LEVEL CC CHECKER - ELITE EDITION
No Errors | Premium Output | Fully Working
"""

import os
import sys
import warnings
warnings.filterwarnings('ignore')

# ========== BOT CONFIG ==========
BOT_TOKEN = "8790499466:AAFgfTMBrcWqR4BdlC9-Y5gZIYQvRL4SmDE"
ADMIN_ID = "8619627497"

# ========== SHOPIFY API ==========
SHOPIFY_API = "http://137.184.27.187:5000/shopify"

# ========== FILE PATHS ==========
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

PROXIES_FILE = os.path.join(DATA_DIR, "proxies.txt")
SITES_FILE = os.path.join(DATA_DIR, "sites.txt")
CC_FILE = os.path.join(DATA_DIR, "cc.txt")
APPROVED_FILE = os.path.join(DATA_DIR, "approved.txt")
VERIFIED_PROXIES_FILE = os.path.join(DATA_DIR, "verified_proxies.txt")
VERIFIED_SITES_FILE = os.path.join(DATA_DIR, "verified_sites.txt")
RESULTS_FILE = os.path.join(DATA_DIR, "results.txt")
CHARGED_FILE = os.path.join(DATA_DIR, "charged.txt")
LIVE_FILE = os.path.join(DATA_DIR, "live.txt")

# ========== SETTINGS ==========
MAX_CC_CHECK = 50000
MAX_THREADS = 250
TIMEOUT = 25
VERIFY_TIMEOUT = 8

# ========== ELITE USER AGENTS ==========
USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/121.0",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/120.0",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/116.0.0.0 Safari/537.36",
    "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:109.0) Gecko/20100101 Firefox/119.0",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.1 Safari/605.1.15",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/118.0",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/117.0",
    "Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.0 Mobile/15E148 Safari/604.1",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 Edg/120.0.0.0"
]

# Create directories
os.makedirs(DATA_DIR, exist_ok=True)