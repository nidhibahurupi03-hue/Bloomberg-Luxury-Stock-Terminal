import requests


def get_market_news():
    try:
        url = (
            "https://feeds.finance.yahoo.com/rss/2.0/headline"
            "?region=US&lang=en-US&s=%5EGSPC"
        )

        response = requests.get(
            url,
            timeout=10,
            headers={
                "User-Agent": "Mozilla/5.0"
            }
        )

        text = response.text

        news_list = []

        items = text.split("<item>")[1:11]

        for item in items:

            title = "No title"
            link = "#"

            if "<title>" in item:
                title = item.split("<title>")[1].split("</title>")[0]

            if "<link>" in item:
                link = item.split("<link>")[1].split("</link>")[0]

            news_list.append({
                "title": title,
                "publisher": "Yahoo Finance",
                "link": link
            })

        return news_list

    except Exception:
        return []