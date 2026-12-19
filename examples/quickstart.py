"""Search Reddit and print the top posts. Run: FETCHLAYER_API_KEY=... python examples/quickstart.py"""

from fetchlayer import FetchLayer

client = FetchLayer()  # reads FETCHLAYER_API_KEY
for post in client.reddit.search_items(query="developer tools", limit=5, max_pages=1):
    print(post.score, post.title)
