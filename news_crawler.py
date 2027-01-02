from abc import ABC, abstractmethod
from article import Article


class NewsCrawler(ABC):

    @abstractmethod
    def crawl(self, keyword, start_time, end_time, is_pashto) -> list[Article]:
        pass
