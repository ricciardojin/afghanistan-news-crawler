import requests
import time


def main():
    url = "https://www.thekabultimes.com/wp-json/wp/v2/posts"

    params = {
        "search": "china",
        "search_columns[]": "post_title",
        "after": "2024-01-01T00:00:00",
        "before": "2024-12-31T23:59:59",
        "orderby": "date",
        "order": "asc",
        "per_page": 100,
        "_fields": "id,title,date,link"
    }

    response = requests.get(url, params=params, timeout=15)
    response.raise_for_status()

    total_articles = int(response.headers["X-WP-Total"])
    total_pages = int(response.headers["X-WP-TotalPages"])

    articles = response.json()

    for page in range(2, total_pages + 1):
        time.sleep(2)
        params["page"] = page

        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()

        articles.extend(response.json())

    for article in articles:
        print(article["title"]["rendered"])
        print(article["date"][:10])
        print(article["link"])
        print()

    print("Total pages:", total_pages)
    print("Expected articles:", total_articles)
    print("Collected articles:", len(articles))


if __name__ == "__main__":
    main()