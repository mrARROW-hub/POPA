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
    client_errors = []
    server_errors = []
    connection_errors = []
    with ThreadPoolExecutor(max_workers=5) as executor:
        results = executor.map(check_link, internal_links + external_links)
        for result in tqdm(results, desc="Checking Links", total = len(internal_links + external_links), unit="link", ascii=True):
            if result is not None:
                href, status = result
                if status == "No Connection:/":
                    connection_errors.append(result)
                elif 500<= status <=599:
                    server_errors.append(result)
                elif 400<= status <=499:
                    client_errors.append(result)
                broken_links.append(result)
                
    return soup, description, h1_text, images, missing_alt, all_h1, links, internal_links, external_links, broken_links, client_errors, server_errors, connection_errors

def main():

 print(r"""                           /^^\ /^\  /^^\_
     _          _@)@) \            ,,/ '` ~ `'~~ ', `\.
   _/o\_ _ _ _/~`.`...'~\        ./~~..,'`','',.,' '  ~:
 / `,'.~,~.~  .   , . , ~|,   ,/ .,' , ,. .. ,,.   `,  ~\_
 ( ' _' _ '_` _  '  .    , `\_/ .' ..' '  `  `   `..  `,   \_
  ~V~ V~ V~ V~ ~\ `   ' .  '    , ' .,.,''`.,.''`.,.``. ',   \_
   _/\ /\ /\ /\_/, . ' ,   `_/~\_ .' .,. ,, , _/~\_ `. `. '.,  \_
  < ~ ~ '~`'~'`, .,  .   `_: ::: \_ '      `_/ ::: \_ `.,' . ',  \_
   \ ' `_  '`_    _    ',/ _::_::_ \ _    _/ _::_::_ \   `.,'.,`., \-,-,-,_,_,
    `'~~ `'~~ `'~~ `'~~  \(_)(_)(_)/  `~~' \(_)(_)(_)/ ~'`\_.._,._,'_;_;_;_;_;
""")

 print(r"""[POPA@AUDIT-SYSTEM ~]$ initialize)

██████╗  ██████╗ ██████╗  █████╗
██╔══██╗██╔═══██╗██╔══██╗██╔══██╗
██████╔╝██║   ██║██████╔╝███████║
██╔═══╝ ██║   ██║██╔═══╝ ██╔══██║
██║     ╚██████╔╝██║     ██║  ██║
╚═╝      ╚═════╝ ╚═╝     ╚═╝  ╚═╝

[+] WEB SCANNER INITIALIZED
[+] SEO ANALYSIS MODULE LOADED
[+] LINK INSPECTION MODULE LOADED
[+] AWAITING TARGET URL...""")


 website = input("What's your website URL? ------>").strip()
 

 page, description, h1_text, images, missing_alt, all_h1, links, internal_links, external_links, broken_links, client_errors, server_errors, connection_errors = inspect_website(website)
 

 print(f"\n {page.title}   :) ")
 print(f"\nMeta Description: {description}")
 print(f"\nH1 Heading: {h1_text}")
 print(f"\nNumber of Images found: {len(images)}")
 print(f"\nThe Images with missing ALT: {len(missing_alt)}")
 print(f"\nNumber of H1 Headings Found: {len(all_h1)}")
 print(f"\nNumber of Links Found: {len(links)}")
 print(f"\nNumber of links that are internal: {len(internal_links)}")
 print(f"\nNumber of links that are external: {len(external_links)}")
 print("\n ===============Audited Links==================")
 print(f"\nTotal Broken Links: {len(broken_links)}  {'¯\\_(ツ)_/¯'}")
 print(f"\nNumber of Connection Errors Found: {len(connection_errors)}")
 for href, status in connection_errors:
        print(f" {status} | {href}")
 print(f"\nNumber of Client Errors Found: {len(client_errors)}")
 for href, status in client_errors:
        print(f" {status} | {href}")
 print(f"\nNumber of Server Errors Found: {len(server_errors)}")
 for href, status in server_errors:
        print(f" {status} | {href}")
 input("\nPress enter to exit......");
 input("\nPress enter to exit......")

if __name__ == "__main__":
    print("POPA is Booting.....")
    main()
