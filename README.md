POPA

A lightweight, terminal-based website auditing tool built with Python.

POPA inspects a website's HTML and checks basic SEO elements and link health. It provides a simple report directly in the terminal.

Features

Extracts page titles and meta descriptions.

Detects missing H1 headings.

Counts H1 headings on a page.

Counts images and identifies missing ALT attributes.

Finds and categorizes internal and external links.

Checks links for HTTP errors and connection failures.

Uses concurrent requests to speed up link checking.

Displays a progress bar during link auditing.

Built With

Python

Requests

BeautifulSoup4

tqdm

Installation

Clone this repository:

git clone [](https://github.com/mrARROW-hub/POPA)

Navigate into the project folder:

cd POPA

Install the dependencies:

pip install -r requirements.txt

Usage

Run the auditor:

python auditor.py

When prompted, enter the website URL you want to inspect:

What's your website URL? ------> https://example.com

POPA will inspect the page and display the results in your terminal.

Project Structure

POPA/
├── auditor.py
├── requirements.txt
├── .gitignore
└── README.md

Scope

POPA is a basic website auditing project intended for learning and experimentation. It is not a replacement for comprehensive SEO auditing platforms.

Built as a learning project.
