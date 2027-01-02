
class Search:

    def __init__(self, media, keywords, start_time, end_time, is_pashto):
        self.media = media
        self.keywords = keywords
        self.start_time = start_time
        self.end_time = end_time
        self.is_pashto = is_pashto

    def search(self):
        results = []
        urls = set()

        for keyword in self.keywords:
            articles = self.media.crawl(keyword, self.start_time, self.end_time, self.is_pashto)
            for article in articles:
                if self.is_pashto:
                    self.media.pashto(article)
                if article.url not in urls:
                    urls.add(article.url)
                    results.append(article)

        results.sort(key=lambda article: article.published_at)

        return results