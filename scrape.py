from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup


def fetch_html(url: str) -> str:
    """
    Uses Selenium to fetch the fully rendered HTML content from the specified URL.
    """
    options = Options()
    options.add_argument("--headless=new")  # Headless mode for no GUI
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument(
        "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0 Safari/537.36"
    )

    driver = webdriver.Chrome(options=options)
    driver.get(url)
    html = driver.page_source
    driver.quit()
    return html


def extract_notifications_and_classes(html: str):
    """
    Parses the main MCA notifications page to extract:
    - Unique CSS classes used in the notification container (for inspection)
    - Navigation links ('VIEW MORE' URLs) with their titles
    """
    soup = BeautifulSoup(html, "lxml")
    notif_root = soup.find("div", class_="notification-tenders-tab-component")
    if not notif_root:
        raise Exception("No 'notification-tenders-tab-component' found in the HTML")

    # Collect unique CSS class names for inspection/debugging
    all_classes = set()
    for tag in notif_root.find_all(True):
        if tag.has_attr("class"):
            for cls in tag["class"]:
                all_classes.add(cls)
    print("Unique classes under notification-tenders-tab-component:")
    print(sorted(all_classes))

    # Extract navigation/category links
    nav_links = []
    for a in notif_root.find_all("a", href=True):
        text = a.get_text(strip=True)
        href = a["href"]

        # Skip empty or fragment-only hrefs
        if not href or href.startswith("#"):
            continue

        # Convert relative URLs to absolute URLs
        if href.startswith("/"):
            href = "https://mca.gov.in" + href

        nav_links.append({"title": text, "link": href})

    print(f"Found {len(nav_links)} categories")
    return nav_links
