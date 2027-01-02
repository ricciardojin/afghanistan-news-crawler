from abc import abstractmethod

import requests
import time
from html import unescape
from news_crawler import NewsCrawler
from article import Article


class WordPressCrawler(NewsCrawler):

    @property
    @abstractmethod
    def URL(self) -> str:
        pass

    def crawl(self, keyword, start_time, end_time, is_pashto):

        params = {
            "search": keyword,
            "search_columns[]": "post_title",
            "after": start_time + "T00:00:00",
            "before": end_time + "T23:59:59",
            "orderby": "date",
            "order": "asc",
            "per_page": 100,
            "_fields": "id,title,date,link"
        }

        response = requests.get(self.URL, params=params, timeout=15)
        response.raise_for_status()

        total_pages = int(response.headers["X-WP-TotalPages"])
        articles = response.json()

        for page in range(2, total_pages + 1):
            time.sleep(2)
            params["page"] = page

            response = requests.get(self.URL, params=params, timeout=15)
            response.raise_for_status()

            articles.extend(response.json())

        results = []

        for article in articles:
            result = Article(
                url = article["link"],
                title = unescape(article["title"]["rendered"]),
                published_at = article["date"][:10],
            )

            results.append(result)

        return results

    def pashto(self):
        pass