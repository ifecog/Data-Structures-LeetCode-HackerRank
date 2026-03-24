import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin


class HtmlParser(object):
    def getUrls(self, url: str) -> list[str]:
        try:
            # 1. Fetch the page content with a timeout to prevent hanging
            response = requests.get(url, timeout=5)

            # 2. Check if the request was successful (Status 200)
            if response.status_code != 200:
                return []

            # 3. Parse the HTML using the built-in 'html.parser'
            soup = BeautifulSoup(response.text, 'html.parser')

            links = []
            # 4. Find all <a> tags that have an 'href' attribute
            for a_tag in soup.find_all('a', href=True):
                href = a_tag['href']

                # 5. urljoin handles relative links automatically
                full_url = urljoin(url, href)
                links.append(full_url)

            return links

        except Exception as e:
            print(f"Error crawling {url}: {e}")
            return []


# --- LOCAL TEST ---
if __name__ == "__main__":
    parser = HtmlParser()
    # Test it on a simple site
    print(parser.getUrls("https://example.com"))
