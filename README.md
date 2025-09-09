# 🌐 Threat-Aggregator: Real-Time IP Blacklist Generator

**An automated Python tool that collects malicious IP addresses from threat intelligence APIs and sends real-time alerts.**

This is my second portfolio project, demonstrating skills in working with external APIs, processing data, and building integrated, automated security workflows.

---

## 🎯 Problem Statement

Security teams need to stay updated on the latest malicious IP addresses to block potential threats. Manually collecting and consolidating this information from various sources is slow and inefficient. **Threat-Aggregator** solves this by automating the entire process, from data collection to notification.

---

## ✨ Features

-   **Data Aggregation:** Fetches a list of recently reported malicious IPs from the AbuseIPDB API.
-   **Data Processing:** Automatically de-duplicates the collected IP addresses.
-   **Blacklist Generation:** Saves the clean, unique IPs to a `blacklist.txt` file for use in firewalls or other security tools.
-   **Real-Time Alerts:** Sends an instant notification to a Telegram chat when a new blacklist is successfully generated.

---

## 📸 Demo

Here is a sample of the instant alert sent by the tool to Telegram upon successful execution:

![Threat Aggregator Telegram Alert](telegram-alert.png)

---

## 🛠️ Tech Stack

-   **Language:** Python 3
-   **Core Libraries:** `requests`
-   **Platform:** Interacts with the AbuseIPDB & Telegram APIs
-   **Concepts:** REST APIs, JSON Parsing, Secure Credential Management, Automation

---

## 🚀 Getting Started

### Prerequisites

-   An AbuseIPDB API Key.
-   A Telegram Bot Token and your personal Chat ID.
-   Python 3.x installed.

### Setup & Execution

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/](https://github.com/)[Your GitHub Username]/threat-aggregator.git
    cd threat-aggregator
    ```

2.  **Set up a virtual environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows use: `venv\Scripts\activate`
    ```

3.  **Install dependencies:**
    ```bash
    pip install requests
    ```

4.  **Create your secrets file:** Create a file named `.env` in the root of the project and add your credentials:
    ```
    ABUSEIPDB_API_KEY=your_abuseipdb_api_key_here
    TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here
    TELEGRAM_CHAT_ID=your_chat_id_here
    ```

5.  **Run the aggregator:**
    ```bash
    python aggregator.py
    ```

---

## 📈 Future Enhancements

-   [ ] Integrate multiple API sources for a more comprehensive blacklist.
-   [ ] Add a simple web dashboard (using Flask or FastAPI) to view the latest blacklist.
-   [ ] Store historical blacklist data in a database.