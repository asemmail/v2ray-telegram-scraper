# Telegram V2Ray Proxy Scraper

A **Python** tool built with **Telethon** and **Regular Expressions** to collect and extract proxy links from public Telegram channels and organize them by protocol into the `output/` directory.

## Supported Protocols
* **VLESS** (`vless://`)
* **VMESS** (`vmess://`)
* **TROJAN** (`trojan://`)
* **SS / Shadowsocks** (`ss://`)

## Project Structure
* `scraper.py` — Main script that connects to Telegram via Telethon, reads messages from target channels, extracts proxy links, and saves categorized results.
* `test_parser.py` — Test script to verify link extraction and protocol parsing logic.
* `.gitignore` — Excludes session files (`.session`), generated outputs (`output/`), cache directories (`__pycache__/`), and environment files (`.env`).
* `README.md` — Project overview, setup instructions, and usage guide.

## Requirements
* Python 3.9 or higher
* A Telegram account with `API ID` and `API Hash` from [my.telegram.org](https://my.telegram.org)
* Install `Telethon`:
  ```bash
  pip install telethon