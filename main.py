from kabul_times import KabulTimes
from khaama import Khaama
from search import Search

# remember to use "چین","چين" when referring to "China", as the Unicode of 2nd letters are different.
# although I see nothing different lol.
# other Unicode differences to be found.


def main():
    search = Search(
        Khaama(),
        ["چین","چين"],
        "2022-01-01",
        "2026-12-31",
        True,
    )

    articles = search.search()
    for article in articles:
        print(article.title)
        print(article.published_at)
        print(article.url)


    print(f"Total articles: {len(articles)}")


if __name__ == "__main__":
    main()
