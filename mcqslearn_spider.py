import scrapy


class TestSpider(scrapy.Spider):
    name = "test_mcqs"
    start_urls = ["https://mcqslearn.com/biology/college-biology-quiz-questions-and-answers.php"]

    def parse(self, response):
        # get all onclick attributes
        chapters = response.css("div.card.topic-card::attr(onclick)").getall()
        titles = response.css("div.card.topic-card div.card-title::text").getall()

        for onclick, title in zip(chapters, titles):
            if onclick and "window.location" in onclick:
                link = onclick.split("'")[1]  # mcq/bioenergetics.php
                full_url = response.urljoin(link)

                yield {
                    "chapter": title.strip(),
                    "url": full_url,
                }
