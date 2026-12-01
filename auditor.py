import requests
from bs4 import BeautifulSoup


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

    return soup, description, h1_text, images, missing_alt, all_h1, links

website = input("What's your website URL? ------>").strip()

page, description, h1_text, images, missing_alt, all_h1, links = inspect_website(website)


print(page.title)
print("Meta Description:", description)
print("H1 Heading:", h1_text)
print("Number of Images found:", len(images))
print("The Images with missing ALT:", len(missing_alt))
print("Number of H1 Headings Found:", len(all_h1))

print("Number of Links Found:", len(links))

input("\n press enter to exit......");

