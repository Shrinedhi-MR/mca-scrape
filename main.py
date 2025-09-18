from scrape import fetch_html, extract_notifications_and_classes

url = "https://www.mca.gov.in/content/mca/global/en/home.html"

html = fetch_html(url)
categories = extract_notifications_and_classes(html)

if categories:
    for cat in categories:
        print(f"{cat['title']} -> {cat['link']}")
else:
    print("No notifications found. Please check selector or page structure.")
