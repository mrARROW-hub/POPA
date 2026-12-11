<img width="593" height="487" alt="Screenshot (459)" src="https://github.com/user-attachments/assets/13787fd6-e074-481c-8077-2947e13763d5" />


# POPA
### Lightweight Website Auditing Tool

**POPA** is a lightweight, terminal-based website auditing tool built with Python. It scans websites, inspects essential SEO elements, analyzes images, and identifies broken links so that you can fix them!!

POPA prefers simplicity before complexity like other auditing Websites.I found the main issue about other auditing websites is that they in order to give the proper information by mistake makes the report a lot more confusing and complicated though its not a issue in POPA.

---

## Features

POPA provides a collection of essential website inspection tools:

- **Page Information:** Extracts the page title and meta description.
- **Heading Analysis:** Finds the first H1 heading and counts the total number of H1 tags.
- **Image Inspection:** Counts website images and identifies images with missing ALT attributes.
- **Link Analysis:** Extracts links and separates internal links from external links.
- **Broken Link Detection:** Checks links for HTTP errors and connection failures.
- **Concurrent Scanning:** Uses multithreading to check multiple links efficiently.
- **Live Progress:** Displays scanning progress directly in the terminal.

---

## Installation ٩(ˊᗜˋ*)و


Option 1: Download the executable (Windows)

You can run POPA without installing Python or Git.

Visit the [POPA releases](https://github.com/mrARROW-hub/POPA/releases) page.

Download the latest POPA.exe file.

Open the downloaded executable.

That's it! POPA will launch directly in your terminal.

Note: An active internet connection is required to scan websites.

### Prerequisites(for those who want to install POPA through its source code basically for the developers!!)

`⎚⩊⎚´

Before installing POPA, make sure you have:

- Python installed.
- Git installed and available in your system PATH.
- An internet connection.

### Install POPA

Open your terminal and run:

```bash
python -m pip install --upgrade git+https://github.com/mrARROW-hub/POPA.git
```

This installs POPA directly from its GitHub repository.

### Launch POPA

Once installation is complete, run:

```bash
popa
```

That's it! POPA will launch in your terminal.

---

1. Launch POPA using the `popa` command.
2. Enter the URL of the website you want to inspect when prompted.
3. Let POPA scan the website and analyze its links.
4. Review the audit results displayed in your terminal.

**Example:**

```text
Enter Website URL: https://example.com
```

POPA will retrieve the website information and generate an audit report.

---

## Built With

POPA is built using Python and the following libraries:

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Requests | HTTP requests and link checking |
| BeautifulSoup4 | HTML parsing and extraction |
| tqdm | Terminal progress indicators |

---

## Project Structure

```text
POPA/
│
├── auditor.py
├── pyproject.toml
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Project Scope

My scope is to make a simple website auditing tool which can audit and make a report of your website in seconds without throwing complex graphs on you!! and the result came out to be POPA
---
## Problems 
(only for those who wanna know what problems i faced while working on POPA)
There were a lot of problems that came along the way of making this project specially because i have never coded in my life out of vibe coding and for the first time i sat for hours figuring everything out and taking lectures and learning the concept from chatgpt shout out to him. The most hectic part was when i got stuck with the reviewing part. I also planned to make it a web app but it was all i can do😭. But it was a fun movement. 

## License/credits (づ ᴗ _ᴗ)づ♡

This project is open source. See the repository for licensing information.The ascii art in the terminal of the crocodile is from the https://www.asciiart.eu/ website 

---

<p align="center">
  **Built with Python. Designed for the terminal.** 
  <br>
  <b>POPA — Inspect. Analyze. Audit.</b>
</p>
project intended for learning and experimentation. It is not a replacement for comprehensive SEO auditing platforms.

Built as a learning project.
