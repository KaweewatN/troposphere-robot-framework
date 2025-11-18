# Robot Framework Selenium OAuth Gmail Login

This project demonstrates automated web testing using Selenium in Python, including handling browser security warnings and performing OAuth login with Gmail.

## Prerequisites

- Python 3.8+
- Google Chrome browser (latest recommended)
- ChromeDriver (already included in `chromedriver_mac_arm64/`)

## Installation

1. **Install dependencies:**

```sh
pip install -r requirements.txt
```

2. **Update Gmail Credentials:**

Edit `robot_test.py` and set your Gmail email and password in the configuration section:

```python
WEBSITE_URL= "your-website-url"
GMAIL_EMAIL = "your-email@gmail.com"
GMAIL_PASSWORD = "your-password"
```

> **Warning:** For security, do not commit your real credentials to public repositories.

## How to Run

1. Open a terminal in the project directory.
2. Run the test script:

```sh
python robot_test.py
```

- The browser will open and perform the following steps:

  - Navigate to the target website
  - Click the sign-in button
  - Handle browser security warning ("Advanced" → "Proceed to ... (unsafe)")
  - Complete Gmail OAuth login
  - Run several automated web tests

- The browser will remain open for manual inspection after tests. Close it when done.

## Notes

- If 2FA (two-factor authentication) is enabled on your Gmail account, you will need to complete verification manually when prompted.
- For best results, use a test Gmail account.
- If you encounter issues with ChromeDriver, ensure your Chrome browser version matches the driver in `chromedriver_mac_arm64/`.

## Troubleshooting

- If you see errors about ChromeDriver, download the correct version from [ChromeDriver Downloads](https://chromedriver.chromium.org/downloads).
- If login fails, check your credentials and network connection.

## License

See `chromedriver_mac_arm64/LICENSE.chromedriver` for ChromeDriver license details.
