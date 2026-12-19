"""The recipes from AGENTS.md, runnable (about 8 billed requests)."""

import time

from fetchlayer import APIError, FetchLayer

client = FetchLayer()

# 1. Search a platform and keep the top N results by a numeric field
posts = list(client.reddit.search_items(query="vector database", limit=25, max_pages=1))
top = sorted(posts, key=lambda p: p.score or 0, reverse=True)[:5]
for p in top:
    print(p.score, p.title, p.permalink)

# 2. Get one item in full
video = client.youtube.video(video="dQw4w9WgXcQ")
print(video.title, video.view_count, (video.channel or {}).get("name"))
post = client.reddit.post(url="https://www.reddit.com/r/programming/comments/173viwj/", comment_limit=10)
print(post.title, post.comment_count, [c.body_text for c in (post.comments or [])][:3])

# 3. Page through a list with a hard page cap
for page in client.twitter.followers_pages(handle="NASA", max_pages=2):
    print([u.handle for u in page.profiles or []][:5], page.next_cursor)

# 4. Same question across two platforms, merged into one list
query = "cursor ai editor"
merged = [
    ("reddit", p.score or 0, p.title, p.permalink)
    for p in client.reddit.search_items(query=query, limit=10, max_pages=1)
]
tweets = client.twitter.search(query=query, product="Top", count=10)
merged += [("x", t.counts.likes or 0 if t.counts else 0, t.text, t.url) for t in tweets.tweets or []]
for source, score, text, url in sorted(merged, key=lambda r: r[1], reverse=True)[:10]:
    print(source, score, (text or "")[:80], url)

# 5. Handle a retryable error with Retry-After (the client already retries 3 times; this adds one more round)
try:
    result = client.google_search.search(query="fetchlayer python sdk")
except APIError as e:
    if not e.retryable:
        raise
    time.sleep(e.retry_after or 5)
    result = client.google_search.search(query="fetchlayer python sdk")
print([r.title for r in result.organic_results or []][:3])
