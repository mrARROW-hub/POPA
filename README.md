# POPA 🔍
### Lightweight Website Auditing Tool

**POPA** is a lightweight, terminal-based website auditing tool built with Python. It scans websites, inspects essential SEO elements, analyzes images, and identifies broken links — all directly from your terminal.

No complicated dashboards. No unnecessary setup. Just a simple website audit.

---

## ✨ Features

POPA provides a collection of essential website inspection tools:

- **Page Information:** Extracts the page title and meta description.
- **Heading Analysis:** Finds the first H1 heading and counts the total number of H1 tags.
- **Image Inspection:** Counts website images and identifies images with missing ALT attributes.
- **Link Analysis:** Extracts links and separates internal links from external links.
- **Broken Link Detection:** Checks links for HTTP errors and connection failures.
- **Concurrent Scanning:** Uses multithreading to check multiple links efficiently.
- **Live Progress:** Displays scanning progress directly in the terminal.

---

## 🚀 Installation

### Prerequisites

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

## 🖥️ Usage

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

## 🛠️ Built With

POPA is built using Python and the following libraries:

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Requests | HTTP requests and link checking |
| BeautifulSoup4 | HTML parsing and extraction |
| tqdm | Terminal progress indicators |

---

## 📂 Project Structure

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

## 🎯 Project Scope

POPA is designed as a lightweight website auditing tool for basic website inspection and link analysis.

It is not intended to replace comprehensive SEO platforms or enterprise-grade website auditing systems.

---

## 🤝 Contributing

Contributions, suggestions, and bug reports are welcome!

If you have an idea that could improve POPA:

1. Fork the repository.
2. Create a new branch.
3. Make your changes.
4. Submit a pull request.

---

## 📜 License

This project is open source. See the repository for licensing information.

---

<p align="center">
  **Built with Python. Designed for the terminal.** 
  <br>
  <b>POPA — Inspect. Analyze. Audit.</b>
</p>
project intended for learning and experimentation. It is not a replacement for comprehensive SEO auditing platforms.

Built as a learning project.
