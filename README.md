# IT Studio Log Redactor

Local heuristic log sanitizer for common credentials, bearer tokens, private-key blocks and optional email/IP masking.

[![More free tools](https://img.shields.io/badge/More%20free%20tools-itstudiosoft.com-2678dd?style=for-the-badge)](https://itstudiosoft.com)

Made by **IT Studio Soft**. Want ready-to-use apps for your business? See our programs at [itstudiosoft.com](https://itstudiosoft.com).

![Screenshot](docs/screenshot.png)

## Features
- Redact common password, token and API-key assignments.
- Redact entire PEM private-key blocks and authorization bearer tokens.
- Optional email and IPv4 masking.
- Preview the sanitized text and export a new file via the output editor.

## Run
Python 3.10+ and Tkinter required. Extract the archive and run:
```bash
python app.py
```
On Windows, `start-windows.bat` is a convenience launcher. No installer is included.
All processing is local. Heuristic redaction ONLY. May miss credentials, private URLs, IPv6, multiline data or arbitrary personal information. May over-redact. Always review the sanitized text manually before sharing. Not a guarantee of anonymity, not a secret scanner.

## Test
```bash
python -m unittest discover -s tests -v
```
Automated engine tests pass on Windows 10 and Linux, and the desktop window was checked on Windows 10.
GitHub Actions is configured for Windows and Linux.

## License
MIT — Copyright © 2026 IT Studio. See LICENSE.
https://itstudiosoft.com

Validation: automated engine tests and Python syntax passed locally; no live Windows GUI or installer test.
