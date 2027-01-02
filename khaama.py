# crawl news from khaama.com
from wordpress_crawler import WordPressCrawler
class Khaama(WordPressCrawler):
    URL = "https://www.khaama.com/pashto/wp-json/wp/v2/posts"


