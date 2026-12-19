"""Follow cursors: pages of X/Twitter followers, then Trustpilot reviews as a flat stream."""

from fetchlayer import FetchLayer

client = FetchLayer()

for page in client.twitter.followers_pages(handle="NASA", max_pages=2):
    print(len(page.profiles or []), "profiles; next cursor:", page.next_cursor)

for review in client.trustpilot.company_reviews_items(company="www.amazon.com", max_pages=1):
    print(review.rating, review.title)
