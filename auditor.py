import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse, urljoin
from tqdm import tqdm
from concurrent.futures import ThreadPoolExecutor

def check_link(href):
    try:
        response = requests.get(href, timeout=5)
        if response.status_code >= 400:
            return (href, response.status_code)
    except requests.RequestException:
        return (href, "No Connection:/")
    return None


def inspect_website(url):
    response = requests.get(url, timeout=10)

    soup = BeautifulSoup(response.text, "html.parser")
    description = soup.find("meta", attrs={"name": "description"})
    description = description.get("content") if description else "No Description Found!"
    h1 = soup.find("h1")
    h1_text = h1.get_text(strip=True) if h1 else "No H1 Found!"
    images = soup.find_all("img")
    missing_alt = [img for img in images if not img.get("alt")]
    all_h1 = soup.find_all("h1")
    links = soup.find_all("a", href=True)
    domains = urlparse(url).netloc.lower().removeprefix("www.")
    internal_links = []
    external_links = []
    for link in links:
        href = urljoin(url, link.get("href"))
        if urlparse(href).scheme not in ["http", "https"]:
            continue        
        link_domain = urlparse(href).netloc.lower().removeprefix("www.")
        if link_domain == domains:
            internal_links.append(href)
        else:
            external_links.append(href)
    broken_links = []
    with ThreadPoolExecutor(max_workers=10) as executor:
        results = executor.map(check_link, internal_links + external_links)
        for result in tqdm(results, desc="Checking Links", total = len(internal_links + external_links), unit="link", ascii=True):
            if result is not None:
                broken_links.append(result)

    return soup, description, h1_text, images, missing_alt, all_h1, links, internal_links, external_links, broken_links

website = input("What's your website URL? ------>").strip()

page, description, h1_text, images, missing_alt, all_h1, links, internal_links, external_links, broken_links = inspect_website(website)


print(page.title)
print("\nMeta Description:", description)
print("\nH1 Heading:", h1_text)
print("\nNumber of Images found:", len(images))
print("\nThe Images with missing ALT:", len(missing_alt))
print("\nNumber of H1 Headings Found:", len(all_h1))
print("\nNumber of Links Found:", len(links))
print("\nNumber of links that are internal:", len(internal_links))
print("\nNumber of links that are external:", len(external_links))
print("\nNumber of Broken Links Found:", len(broken_links))
for link, status in broken_links:
    print(status, "|", link)
input("\nPress enter to exit......");
