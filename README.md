# FetchLayer Python SDK

<p align="center">
<a href="https://fetchlayer.dev/documentation/integrations/ai-agents#sdk-python">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/fetchlayer-dev/fetchlayer-python/main/assets/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/fetchlayer-dev/fetchlayer-python/main/assets/banner-light.svg">
  <img alt="FetchLayer for Python: official SDK for 41 platforms" src="https://raw.githubusercontent.com/fetchlayer-dev/fetchlayer-python/main/assets/banner.png" width="100%">
</picture>
</a>
</p>

<p align="center">
<a href="https://fetchlayer.dev/"><picture><source media="(prefers-color-scheme: light)" srcset="https://fetchlayer.dev/api/badge/tile/requests.svg?theme=light"><img alt="FetchLayer Requests today (live)" src="https://fetchlayer.dev/api/badge/tile/requests.svg?theme=dark" width="200"></picture></a>&nbsp;
<a href="https://status.fetchlayer.dev/"><picture><source media="(prefers-color-scheme: light)" srcset="https://fetchlayer.dev/api/badge/tile/uptime.svg?theme=light"><img alt="FetchLayer Uptime, 30 days (live)" src="https://fetchlayer.dev/api/badge/tile/uptime.svg?theme=dark" width="200"></picture></a>&nbsp;
<a href="https://fetchlayer.dev/mcp"><picture><source media="(prefers-color-scheme: light)" srcset="https://fetchlayer.dev/api/badge/tile/mcp-tools.svg?theme=light"><img alt="FetchLayer MCP tools (live)" src="https://fetchlayer.dev/api/badge/tile/mcp-tools.svg?theme=dark" width="200"></picture></a>&nbsp;
<a href="https://fetchlayer.dev/documentation"><picture><source media="(prefers-color-scheme: light)" srcset="https://fetchlayer.dev/api/badge/tile/platforms.svg?theme=light"><img alt="FetchLayer Platforms (live)" src="https://fetchlayer.dev/api/badge/tile/platforms.svg?theme=dark" width="200"></picture></a>
</p>

<p align="center">
<a href="https://pypi.org/project/fetchlayer/"><img alt="PyPI" src="https://img.shields.io/pypi/v/fetchlayer.svg"></a>&nbsp;
<a href="https://github.com/fetchlayer-dev/fetchlayer-python/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/fetchlayer-dev/fetchlayer-python/actions/workflows/ci.yml/badge.svg"></a>&nbsp;
<a href="https://github.com/fetchlayer-dev/fetchlayer-python/blob/main/LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-blue.svg"></a>&nbsp;
<a href="https://fetchlayer.dev/documentation"><img alt="Docs" src="https://img.shields.io/badge/docs-fetchlayer.dev-0a7cff.svg"></a>&nbsp;
<a href="https://pypi.org/project/fetchlayer/"><img alt="Python versions" src="https://img.shields.io/pypi/pyversions/fetchlayer.svg"></a>
</p>

The official Python SDK for [FetchLayer](https://fetchlayer.dev/), the public-data API for 41 platforms. It returns Reddit, X/Twitter, TikTok, Instagram, YouTube, Threads, Bluesky, Google Search and Maps, app store, review, ad library and marketplace data as typed Python objects. One package covers every endpoint, with sync and async clients, typed errors, automatic retries and cursor pagination. It also ships ready-made tools for AI agents (OpenAI, Anthropic, LangChain).

> **Open-source SDK, hosted API.** The package is MIT-licensed. The API needs a free [FetchLayer API key](https://fetchlayer.dev/signin): 30 free requests, no card.

## Quick start

**Use it from your AI agent (no code):**

```bash
npx fetchlayer
```

This finds Claude Code, Codex, Cursor, VS Code, Antigravity, OpenCode and Hermes on your machine, signs you up free and adds the FetchLayer MCP server to each one. For a single platform, run `npx fetchlayer reddit` (or `x`, `youtube`, `amazon`).

**Use it from code:**

```bash
pip install fetchlayer
export FETCHLAYER_API_KEY="ss-..."   # free key: https://fetchlayer.dev/signin
```

```python
from fetchlayer import FetchLayer

client = FetchLayer()  # reads FETCHLAYER_API_KEY
for post in client.reddit.search_items(query="developer tools", limit=5, max_pages=1):
    print(post.score, post.title)
```

## Contents

- [Install](#install)
- [Authentication](#authentication)
- [Quick start](#quick-start)
- [Sync and async](#sync-and-async)
- [Platforms and endpoints](#platforms-and-endpoints)
- [Responses and types](#responses-and-types)
- [Pagination](#pagination)
- [Errors and retries](#errors-and-retries)
- [Timeouts](#timeouts)
- [Use with AI agents / MCP](#use-with-ai-agents--mcp) (OpenAI, Anthropic, LangChain tools)
- [Configuration](#configuration)
- [FAQ](#faq)
- [Related SDKs](#related-sdks)
- [Links](#links)

## Install

```bash
pip install fetchlayer
```

Python 3.10 or newer. The only dependencies are `httpx` and `pydantic` v2. For LangChain tools, install `pip install "fetchlayer[langchain]"`.

## Authentication

1. [Get an API key](https://fetchlayer.dev/signin). New accounts get 30 free requests, no card needed.
2. Put it in the environment, where the client reads it by default:

```bash
export FETCHLAYER_API_KEY="ss-your-key"
```

You can also pass it in code with `FetchLayer(api_key="ss-...")`. The key is sent as `Authorization: Bearer <key>` to `https://api.fetchlayer.dev`.

## Sync and async

**Sync**

```python
from fetchlayer import FetchLayer

client = FetchLayer()
page = client.twitter.user_tweets(handle="NASA")
print([t.text for t in page.tweets or []])
```

**Async**

```python
import asyncio
from fetchlayer import AsyncFetchLayer


async def main() -> None:
    async with AsyncFetchLayer() as client:
        places = await client.google_maps.place_search(query="coffee shops", location="Denver, CO", limit=5)
        for place in places.places or []:
            print(place.name, place.rating, place.review_count)


asyncio.run(main())
```

Every platform is an attribute of the client (`client.reddit`, `client.tiktok`, `client.google_search`...). Every endpoint is a method with typed keyword arguments, and its docstring is the endpoint's documentation. More scripts live in [examples/](https://github.com/fetchlayer-dev/fetchlayer-python/tree/main/examples).

## Platforms and endpoints

<!-- platforms:start -->
42 API groups, 306 endpoints. Each name links to its reference page on fetchlayer.dev.

| Platform | Client attribute | Methods |
| --- | --- | --- |
| [Airbnb](https://fetchlayer.dev/documentation/airbnb) | `client.airbnb` | [`search_listings`](https://fetchlayer.dev/documentation/airbnb/endpoints/search-listings) ⟳ · [`listing_detail`](https://fetchlayer.dev/documentation/airbnb/endpoints/listing-detail) · [`listing_reviews`](https://fetchlayer.dev/documentation/airbnb/endpoints/listing-reviews) ⟳ · [`listing_availability`](https://fetchlayer.dev/documentation/airbnb/endpoints/listing-availability) · [`resolve_url`](https://fetchlayer.dev/documentation/airbnb/endpoints/resolve-url) |
| [AliExpress](https://fetchlayer.dev/documentation/aliexpress) | `client.aliexpress` | [`search_products`](https://fetchlayer.dev/documentation/aliexpress/endpoints/search-products) ⟳ · [`category_products`](https://fetchlayer.dev/documentation/aliexpress/endpoints/category-products) ⟳ · [`product_details`](https://fetchlayer.dev/documentation/aliexpress/endpoints/product-details) · [`product_prices`](https://fetchlayer.dev/documentation/aliexpress/endpoints/product-prices) · [`product_reviews`](https://fetchlayer.dev/documentation/aliexpress/endpoints/product-reviews) ⟳ · [`resolve_url`](https://fetchlayer.dev/documentation/aliexpress/endpoints/resolve-url) · [`media`](https://fetchlayer.dev/documentation/aliexpress/endpoints/media) |
| [Amazon](https://fetchlayer.dev/documentation/amazon) | `client.amazon` | [`price_check`](https://fetchlayer.dev/documentation/amazon/endpoints/price-check) · [`product_details`](https://fetchlayer.dev/documentation/amazon/endpoints/product-details) · [`search_products`](https://fetchlayer.dev/documentation/amazon/endpoints/search-products) ⟳ · [`resolve_url`](https://fetchlayer.dev/documentation/amazon/endpoints/resolve-url) |
| [App Store](https://fetchlayer.dev/documentation/appstore) | `client.appstore` | [`search`](https://fetchlayer.dev/documentation/appstore/endpoints/search) · [`reviews`](https://fetchlayer.dev/documentation/appstore/endpoints/reviews) |
| [Bing Search](https://fetchlayer.dev/documentation/bing) | `client.bing` | [`search`](https://fetchlayer.dev/documentation/bing/endpoints/search) ⟳ · [`rank_check`](https://fetchlayer.dev/documentation/bing/endpoints/rank-check) · [`suggestions`](https://fetchlayer.dev/documentation/bing/endpoints/suggestions) · [`news`](https://fetchlayer.dev/documentation/bing/endpoints/news) · [`videos`](https://fetchlayer.dev/documentation/bing/endpoints/videos) · [`resolve_url`](https://fetchlayer.dev/documentation/bing/endpoints/resolve-url) |
| [Bluesky](https://fetchlayer.dev/documentation/bluesky) | `client.bluesky` | [`post_detail`](https://fetchlayer.dev/documentation/bluesky/endpoints/post-detail) · [`post_replies`](https://fetchlayer.dev/documentation/bluesky/endpoints/post-replies) · [`post_quotes`](https://fetchlayer.dev/documentation/bluesky/endpoints/post-quotes) ⟳ · [`post_likes`](https://fetchlayer.dev/documentation/bluesky/endpoints/post-likes) ⟳ · [`post_reposts`](https://fetchlayer.dev/documentation/bluesky/endpoints/post-reposts) ⟳ · [`user_profile`](https://fetchlayer.dev/documentation/bluesky/endpoints/user-profile) · [`user_posts`](https://fetchlayer.dev/documentation/bluesky/endpoints/user-posts) ⟳ · [`user_likes`](https://fetchlayer.dev/documentation/bluesky/endpoints/user-likes) ⟳ · [`user_followers`](https://fetchlayer.dev/documentation/bluesky/endpoints/user-followers) ⟳ · [`user_following`](https://fetchlayer.dev/documentation/bluesky/endpoints/user-following) ⟳ · [`search_posts`](https://fetchlayer.dev/documentation/bluesky/endpoints/search-posts) ⟳ · [`hashtag_posts`](https://fetchlayer.dev/documentation/bluesky/endpoints/hashtag-posts) ⟳ · [`search_users`](https://fetchlayer.dev/documentation/bluesky/endpoints/search-users) ⟳ · [`trending_topics`](https://fetchlayer.dev/documentation/bluesky/endpoints/trending-topics) · [`topic_posts`](https://fetchlayer.dev/documentation/bluesky/endpoints/topic-posts) ⟳ · [`feed_posts`](https://fetchlayer.dev/documentation/bluesky/endpoints/feed-posts) ⟳ · [`feed_detail`](https://fetchlayer.dev/documentation/bluesky/endpoints/feed-detail) ⟳ · [`list_detail`](https://fetchlayer.dev/documentation/bluesky/endpoints/list-detail) ⟳ · [`list_posts`](https://fetchlayer.dev/documentation/bluesky/endpoints/list-posts) ⟳ · [`starter_pack`](https://fetchlayer.dev/documentation/bluesky/endpoints/starter-pack) ⟳ · [`resolve_url`](https://fetchlayer.dev/documentation/bluesky/endpoints/resolve-url) · [`media`](https://fetchlayer.dev/documentation/bluesky/endpoints/media) |
| [Booking.com](https://fetchlayer.dev/documentation/booking) | `client.booking` | [`search_hotels`](https://fetchlayer.dev/documentation/booking/endpoints/search-hotels) ⟳ · [`hotel_detail`](https://fetchlayer.dev/documentation/booking/endpoints/hotel-detail) · [`hotel_reviews`](https://fetchlayer.dev/documentation/booking/endpoints/hotel-reviews) ⟳ · [`resolve_url`](https://fetchlayer.dev/documentation/booking/endpoints/resolve-url) |
| [ChatGPT (AI mentions)](https://fetchlayer.dev/documentation/chatgpt) | `client.chatgpt` | [`mentions`](https://fetchlayer.dev/documentation/chatgpt/endpoints/mentions) · [`ai_rank`](https://fetchlayer.dev/documentation/chatgpt/endpoints/ai-rank) · [`ask`](https://fetchlayer.dev/documentation/chatgpt/endpoints/ask) · [`prompt_discovery`](https://fetchlayer.dev/documentation/chatgpt/endpoints/prompt-discovery) · [`visibility_report`](https://fetchlayer.dev/documentation/chatgpt/endpoints/visibility-report) · [`end_thread`](https://fetchlayer.dev/documentation/chatgpt/endpoints/end-thread) · [`report`](https://fetchlayer.dev/documentation/chatgpt/endpoints/report) |
| [Douyin](https://fetchlayer.dev/documentation/douyin) | `client.douyin` | [`video_detail`](https://fetchlayer.dev/documentation/douyin/endpoints/video-detail) · [`video_comments`](https://fetchlayer.dev/documentation/douyin/endpoints/video-comments) ⟳ · [`comment_replies`](https://fetchlayer.dev/documentation/douyin/endpoints/comment-replies) ⟳ · [`related_videos`](https://fetchlayer.dev/documentation/douyin/endpoints/related-videos) · [`collection_videos`](https://fetchlayer.dev/documentation/douyin/endpoints/collection-videos) ⟳ · [`user_profile`](https://fetchlayer.dev/documentation/douyin/endpoints/user-profile) · [`user_videos`](https://fetchlayer.dev/documentation/douyin/endpoints/user-videos) · [`trending`](https://fetchlayer.dev/documentation/douyin/endpoints/trending) · [`hashtag_detail`](https://fetchlayer.dev/documentation/douyin/endpoints/hashtag-detail) · [`resolve_url`](https://fetchlayer.dev/documentation/douyin/endpoints/resolve-url) |
| [DuckDuckGo Search](https://fetchlayer.dev/documentation/duckduckgo) | `client.duckduckgo` | [`search`](https://fetchlayer.dev/documentation/duckduckgo/endpoints/search) ⟳ · [`rank_check`](https://fetchlayer.dev/documentation/duckduckgo/endpoints/rank-check) · [`instant_answer`](https://fetchlayer.dev/documentation/duckduckgo/endpoints/instant-answer) · [`suggestions`](https://fetchlayer.dev/documentation/duckduckgo/endpoints/suggestions) · [`news`](https://fetchlayer.dev/documentation/duckduckgo/endpoints/news) · [`videos`](https://fetchlayer.dev/documentation/duckduckgo/endpoints/videos) · [`images`](https://fetchlayer.dev/documentation/duckduckgo/endpoints/images) · [`resolve_url`](https://fetchlayer.dev/documentation/duckduckgo/endpoints/resolve-url) |
| [eBay](https://fetchlayer.dev/documentation/ebay) | `client.ebay` | [`search_listings`](https://fetchlayer.dev/documentation/ebay/endpoints/search-listings) ⟳ · [`listing_details`](https://fetchlayer.dev/documentation/ebay/endpoints/listing-details) · [`price_check`](https://fetchlayer.dev/documentation/ebay/endpoints/price-check) · [`seller_feedback`](https://fetchlayer.dev/documentation/ebay/endpoints/seller-feedback) ⟳ · [`product_reviews`](https://fetchlayer.dev/documentation/ebay/endpoints/product-reviews) ⟳ · [`resolve_url`](https://fetchlayer.dev/documentation/ebay/endpoints/resolve-url) |
| [Email Finder](https://fetchlayer.dev/documentation/email-finder) | `client.email_finder` | [`find_email`](https://fetchlayer.dev/documentation/email-finder/endpoints/find-email) · [`resolve_target`](https://fetchlayer.dev/documentation/email-finder/endpoints/resolve-target) |
| [Facebook Ad Library](https://fetchlayer.dev/documentation/facebook-ad-library) | `client.facebook_ad_library` | [`search_ads`](https://fetchlayer.dev/documentation/facebook-ad-library/endpoints/search-ads) ⟳ · [`advertiser_ads`](https://fetchlayer.dev/documentation/facebook-ad-library/endpoints/advertiser-ads) ⟳ · [`search_advertisers`](https://fetchlayer.dev/documentation/facebook-ad-library/endpoints/search-advertisers) · [`advertiser_profile`](https://fetchlayer.dev/documentation/facebook-ad-library/endpoints/advertiser-profile) · [`ad_detail`](https://fetchlayer.dev/documentation/facebook-ad-library/endpoints/ad-detail) · [`ad_media`](https://fetchlayer.dev/documentation/facebook-ad-library/endpoints/ad-media) · [`media`](https://fetchlayer.dev/documentation/facebook-ad-library/endpoints/media) · [`resolve_url`](https://fetchlayer.dev/documentation/facebook-ad-library/endpoints/resolve-url) |
| [Facebook Marketplace](https://fetchlayer.dev/documentation/facebook-marketplace) | `client.facebook_marketplace` | [`search_listings`](https://fetchlayer.dev/documentation/facebook-marketplace/endpoints/search-listings) ⟳ · [`category_listings`](https://fetchlayer.dev/documentation/facebook-marketplace/endpoints/category-listings) ⟳ · [`listing_detail`](https://fetchlayer.dev/documentation/facebook-marketplace/endpoints/listing-detail) · [`locations`](https://fetchlayer.dev/documentation/facebook-marketplace/endpoints/locations) · [`resolve_url`](https://fetchlayer.dev/documentation/facebook-marketplace/endpoints/resolve-url) · [`media`](https://fetchlayer.dev/documentation/facebook-marketplace/endpoints/media) |
| [Flight Search](https://fetchlayer.dev/documentation/flights) | `client.flights` | [`search`](https://fetchlayer.dev/documentation/flights/endpoints/search) |
| [Glassdoor](https://fetchlayer.dev/documentation/glassdoor) | `client.glassdoor` | [`search_companies`](https://fetchlayer.dev/documentation/glassdoor/endpoints/search-companies) · [`company_profile`](https://fetchlayer.dev/documentation/glassdoor/endpoints/company-profile) · [`company_reviews`](https://fetchlayer.dev/documentation/glassdoor/endpoints/company-reviews) ⟳ · [`company_salaries`](https://fetchlayer.dev/documentation/glassdoor/endpoints/company-salaries) · [`interview_reports`](https://fetchlayer.dev/documentation/glassdoor/endpoints/interview-reports) ⟳ · [`resolve_url`](https://fetchlayer.dev/documentation/glassdoor/endpoints/resolve-url) |
| [Goodreads](https://fetchlayer.dev/documentation/goodreads) | `client.goodreads` | [`book_detail`](https://fetchlayer.dev/documentation/goodreads/endpoints/book-detail) · [`book_reviews`](https://fetchlayer.dev/documentation/goodreads/endpoints/book-reviews) ⟳ · [`review_comments`](https://fetchlayer.dev/documentation/goodreads/endpoints/review-comments) ⟳ · [`book_editions`](https://fetchlayer.dev/documentation/goodreads/endpoints/book-editions) ⟳ · [`search_books`](https://fetchlayer.dev/documentation/goodreads/endpoints/search-books) ⟳ · [`search_authors`](https://fetchlayer.dev/documentation/goodreads/endpoints/search-authors) ⟳ · [`author_profile`](https://fetchlayer.dev/documentation/goodreads/endpoints/author-profile) · [`author_books`](https://fetchlayer.dev/documentation/goodreads/endpoints/author-books) ⟳ · [`quotes`](https://fetchlayer.dev/documentation/goodreads/endpoints/quotes) ⟳ · [`series`](https://fetchlayer.dev/documentation/goodreads/endpoints/series) · [`list`](https://fetchlayer.dev/documentation/goodreads/endpoints/list) ⟳ · [`resolve_url`](https://fetchlayer.dev/documentation/goodreads/endpoints/resolve-url) |
| [Google Ad Library](https://fetchlayer.dev/documentation/google-ad-library) | `client.google_ad_library` | [`search_ads`](https://fetchlayer.dev/documentation/google-ad-library/endpoints/search-ads) ⟳ · [`advertiser_ads`](https://fetchlayer.dev/documentation/google-ad-library/endpoints/advertiser-ads) ⟳ · [`search_advertisers`](https://fetchlayer.dev/documentation/google-ad-library/endpoints/search-advertisers) · [`advertiser_profile`](https://fetchlayer.dev/documentation/google-ad-library/endpoints/advertiser-profile) · [`ad_detail`](https://fetchlayer.dev/documentation/google-ad-library/endpoints/ad-detail) · [`ad_media`](https://fetchlayer.dev/documentation/google-ad-library/endpoints/ad-media) · [`media`](https://fetchlayer.dev/documentation/google-ad-library/endpoints/media) · [`resolve_url`](https://fetchlayer.dev/documentation/google-ad-library/endpoints/resolve-url) |
| [Google Maps](https://fetchlayer.dev/documentation/google-maps) | `client.google_maps` | [`place_search`](https://fetchlayer.dev/documentation/google-maps/endpoints/place-search) ⟳ · [`place_details`](https://fetchlayer.dev/documentation/google-maps/endpoints/place-details) · [`place_contacts`](https://fetchlayer.dev/documentation/google-maps/endpoints/place-contacts) · [`reviews`](https://fetchlayer.dev/documentation/google-maps/endpoints/reviews) |
| [Google Play Store](https://fetchlayer.dev/documentation/playstore) | `client.playstore` | [`search`](https://fetchlayer.dev/documentation/playstore/endpoints/search) · [`reviews`](https://fetchlayer.dev/documentation/playstore/endpoints/reviews) |
| [Google Search](https://fetchlayer.dev/documentation/google-search) | `client.google_search` | [`search`](https://fetchlayer.dev/documentation/google-search/endpoints/search) ⟳ · [`rank_check`](https://fetchlayer.dev/documentation/google-search/endpoints/rank-check) · [`autocomplete`](https://fetchlayer.dev/documentation/google-search/endpoints/autocomplete) · [`resolve_url`](https://fetchlayer.dev/documentation/google-search/endpoints/resolve-url) |
| [Instagram](https://fetchlayer.dev/documentation/instagram) | `client.instagram` | [`user_profile`](https://fetchlayer.dev/documentation/instagram/endpoints/user-profile) · [`user_posts`](https://fetchlayer.dev/documentation/instagram/endpoints/user-posts) ⟳ · [`hashtag_posts`](https://fetchlayer.dev/documentation/instagram/endpoints/hashtag-posts) ⟳ · [`tagged_posts`](https://fetchlayer.dev/documentation/instagram/endpoints/tagged-posts) ⟳ · [`user_reels`](https://fetchlayer.dev/documentation/instagram/endpoints/user-reels) ⟳ · [`trial_reels`](https://fetchlayer.dev/documentation/instagram/endpoints/trial-reels) · [`user_stories`](https://fetchlayer.dev/documentation/instagram/endpoints/user-stories) · [`post_detail`](https://fetchlayer.dev/documentation/instagram/endpoints/post-detail) · [`post_comments`](https://fetchlayer.dev/documentation/instagram/endpoints/post-comments) ⟳ · [`comment_replies`](https://fetchlayer.dev/documentation/instagram/endpoints/comment-replies) ⟳ · [`reels_feed`](https://fetchlayer.dev/documentation/instagram/endpoints/reels-feed) ⟳ · [`reels_search`](https://fetchlayer.dev/documentation/instagram/endpoints/reels-search) ⟳ · [`trending_searches`](https://fetchlayer.dev/documentation/instagram/endpoints/trending-searches) · [`resolve_url`](https://fetchlayer.dev/documentation/instagram/endpoints/resolve-url) · [`media`](https://fetchlayer.dev/documentation/instagram/endpoints/media) |
| [Link in Bio](https://fetchlayer.dev/documentation/link-in-bio) | `client.link_in_bio` | [`profile`](https://fetchlayer.dev/documentation/link-in-bio/endpoints/profile) · [`links`](https://fetchlayer.dev/documentation/link-in-bio/endpoints/links) · [`unwrap_link`](https://fetchlayer.dev/documentation/link-in-bio/endpoints/unwrap-link) · [`detect_provider`](https://fetchlayer.dev/documentation/link-in-bio/endpoints/detect-provider) · [`resolve_url`](https://fetchlayer.dev/documentation/link-in-bio/endpoints/resolve-url) |
| [LinkedIn Ad Library](https://fetchlayer.dev/documentation/linkedin-ad-library) | `client.linkedin_ad_library` | [`search_ads`](https://fetchlayer.dev/documentation/linkedin-ad-library/endpoints/search-ads) ⟳ · [`advertiser_ads`](https://fetchlayer.dev/documentation/linkedin-ad-library/endpoints/advertiser-ads) ⟳ · [`search_advertisers`](https://fetchlayer.dev/documentation/linkedin-ad-library/endpoints/search-advertisers) · [`ad_detail`](https://fetchlayer.dev/documentation/linkedin-ad-library/endpoints/ad-detail) · [`ad_media`](https://fetchlayer.dev/documentation/linkedin-ad-library/endpoints/ad-media) · [`media`](https://fetchlayer.dev/documentation/linkedin-ad-library/endpoints/media) · [`resolve_url`](https://fetchlayer.dev/documentation/linkedin-ad-library/endpoints/resolve-url) |
| [MakerWorld](https://fetchlayer.dev/documentation/makerworld) | `client.makerworld` | [`search_models`](https://fetchlayer.dev/documentation/makerworld/endpoints/search-models) ⟳ · [`model_detail`](https://fetchlayer.dev/documentation/makerworld/endpoints/model-detail) · [`search_designers`](https://fetchlayer.dev/documentation/makerworld/endpoints/search-designers) ⟳ · [`designer_profile`](https://fetchlayer.dev/documentation/makerworld/endpoints/designer-profile) · [`search_collections`](https://fetchlayer.dev/documentation/makerworld/endpoints/search-collections) ⟳ · [`collection_detail`](https://fetchlayer.dev/documentation/makerworld/endpoints/collection-detail) ⟳ · [`categories`](https://fetchlayer.dev/documentation/makerworld/endpoints/categories) · [`contests`](https://fetchlayer.dev/documentation/makerworld/endpoints/contests) · [`resolve_url`](https://fetchlayer.dev/documentation/makerworld/endpoints/resolve-url) · [`media`](https://fetchlayer.dev/documentation/makerworld/endpoints/media) |
| [Printables](https://fetchlayer.dev/documentation/printables) | `client.printables` | [`search_models`](https://fetchlayer.dev/documentation/printables/endpoints/search-models) ⟳ · [`browse_models`](https://fetchlayer.dev/documentation/printables/endpoints/browse-models) ⟳ · [`model_detail`](https://fetchlayer.dev/documentation/printables/endpoints/model-detail) · [`user_profile`](https://fetchlayer.dev/documentation/printables/endpoints/user-profile) · [`user_models`](https://fetchlayer.dev/documentation/printables/endpoints/user-models) ⟳ · [`user_collections`](https://fetchlayer.dev/documentation/printables/endpoints/user-collections) · [`collection_detail`](https://fetchlayer.dev/documentation/printables/endpoints/collection-detail) · [`contests`](https://fetchlayer.dev/documentation/printables/endpoints/contests) · [`contest_detail`](https://fetchlayer.dev/documentation/printables/endpoints/contest-detail) · [`filter_values`](https://fetchlayer.dev/documentation/printables/endpoints/filter-values) · [`resolve_url`](https://fetchlayer.dev/documentation/printables/endpoints/resolve-url) · [`media`](https://fetchlayer.dev/documentation/printables/endpoints/media) |
| [Product Hunt](https://fetchlayer.dev/documentation/producthunt) | `client.producthunt` | [`search_products`](https://fetchlayer.dev/documentation/producthunt/endpoints/search-products) ⟳ · [`product_detail`](https://fetchlayer.dev/documentation/producthunt/endpoints/product-detail) · [`product_comments`](https://fetchlayer.dev/documentation/producthunt/endpoints/product-comments) ⟳ · [`leaderboard`](https://fetchlayer.dev/documentation/producthunt/endpoints/leaderboard) ⟳ · [`topic_products`](https://fetchlayer.dev/documentation/producthunt/endpoints/topic-products) ⟳ · [`collections`](https://fetchlayer.dev/documentation/producthunt/endpoints/collections) ⟳ · [`user_profile`](https://fetchlayer.dev/documentation/producthunt/endpoints/user-profile) · [`media`](https://fetchlayer.dev/documentation/producthunt/endpoints/media) · [`resolve_url`](https://fetchlayer.dev/documentation/producthunt/endpoints/resolve-url) |
| [Reddit](https://fetchlayer.dev/documentation/reddit) | `client.reddit` | [`search`](https://fetchlayer.dev/documentation/reddit/endpoints/search) ⟳ · [`search_comments`](https://fetchlayer.dev/documentation/reddit/endpoints/search-comments) ⟳ · [`post`](https://fetchlayer.dev/documentation/reddit/endpoints/post) · [`more_comments`](https://fetchlayer.dev/documentation/reddit/endpoints/more-comments) · [`community_posts`](https://fetchlayer.dev/documentation/reddit/endpoints/community-posts) ⟳ · [`domain_posts`](https://fetchlayer.dev/documentation/reddit/endpoints/domain-posts) ⟳ · [`community_details`](https://fetchlayer.dev/documentation/reddit/endpoints/community-details) · [`user_profile`](https://fetchlayer.dev/documentation/reddit/endpoints/user-profile) · [`user_posts`](https://fetchlayer.dev/documentation/reddit/endpoints/user-posts) ⟳ · [`user_comments`](https://fetchlayer.dev/documentation/reddit/endpoints/user-comments) ⟳ · [`community_comments`](https://fetchlayer.dev/documentation/reddit/endpoints/community-comments) ⟳ · [`search_communities`](https://fetchlayer.dev/documentation/reddit/endpoints/search-communities) ⟳ · [`search_users`](https://fetchlayer.dev/documentation/reddit/endpoints/search-users) ⟳ · [`comment_permalink`](https://fetchlayer.dev/documentation/reddit/endpoints/comment-permalink) · [`popular`](https://fetchlayer.dev/documentation/reddit/endpoints/popular) ⟳ · [`leaderboard`](https://fetchlayer.dev/documentation/reddit/endpoints/leaderboard) ⟳ · [`resolve_url_type`](https://fetchlayer.dev/documentation/reddit/endpoints/resolve-url-type) · [`explore`](https://fetchlayer.dev/documentation/reddit/endpoints/explore) |
| [Shopify stores](https://fetchlayer.dev/documentation/shopify-stores) | `client.shopify_stores` | [`detect_store`](https://fetchlayer.dev/documentation/shopify-stores/endpoints/detect-store) · [`store_profile`](https://fetchlayer.dev/documentation/shopify-stores/endpoints/store-profile) · [`products`](https://fetchlayer.dev/documentation/shopify-stores/endpoints/products) ⟳ · [`product_detail`](https://fetchlayer.dev/documentation/shopify-stores/endpoints/product-detail) · [`collections`](https://fetchlayer.dev/documentation/shopify-stores/endpoints/collections) ⟳ · [`review_providers`](https://fetchlayer.dev/documentation/shopify-stores/endpoints/review-providers) · [`product_reviews`](https://fetchlayer.dev/documentation/shopify-stores/endpoints/product-reviews) ⟳ · [`store_reviews`](https://fetchlayer.dev/documentation/shopify-stores/endpoints/store-reviews) ⟳ · [`media`](https://fetchlayer.dev/documentation/shopify-stores/endpoints/media) · [`resolve_url`](https://fetchlayer.dev/documentation/shopify-stores/endpoints/resolve-url) |
| [Temu](https://fetchlayer.dev/documentation/temu) | `client.temu` | [`product`](https://fetchlayer.dev/documentation/temu/endpoints/product) · [`price_check`](https://fetchlayer.dev/documentation/temu/endpoints/price-check) · [`resolve_url`](https://fetchlayer.dev/documentation/temu/endpoints/resolve-url) |
| [Threads](https://fetchlayer.dev/documentation/threads) | `client.threads` | [`post_detail`](https://fetchlayer.dev/documentation/threads/endpoints/post-detail) · [`post_replies`](https://fetchlayer.dev/documentation/threads/endpoints/post-replies) ⟳ · [`user_profile`](https://fetchlayer.dev/documentation/threads/endpoints/user-profile) · [`user_threads`](https://fetchlayer.dev/documentation/threads/endpoints/user-threads) ⟳ · [`search_posts`](https://fetchlayer.dev/documentation/threads/endpoints/search-posts) · [`search_users`](https://fetchlayer.dev/documentation/threads/endpoints/search-users) · [`topic_posts`](https://fetchlayer.dev/documentation/threads/endpoints/topic-posts) · [`trending_topics`](https://fetchlayer.dev/documentation/threads/endpoints/trending-topics) · [`resolve_url`](https://fetchlayer.dev/documentation/threads/endpoints/resolve-url) · [`media`](https://fetchlayer.dev/documentation/threads/endpoints/media) |
| [TikTok](https://fetchlayer.dev/documentation/tiktok) | `client.tiktok` | [`user_profile`](https://fetchlayer.dev/documentation/tiktok/endpoints/user-profile) · [`user_videos`](https://fetchlayer.dev/documentation/tiktok/endpoints/user-videos) ⟳ · [`video_detail`](https://fetchlayer.dev/documentation/tiktok/endpoints/video-detail) · [`comments`](https://fetchlayer.dev/documentation/tiktok/endpoints/comments) ⟳ · [`video_transcript`](https://fetchlayer.dev/documentation/tiktok/endpoints/video-transcript) · [`search_videos`](https://fetchlayer.dev/documentation/tiktok/endpoints/search-videos) ⟳ · [`hashtag_videos`](https://fetchlayer.dev/documentation/tiktok/endpoints/hashtag-videos) ⟳ · [`resolve_url`](https://fetchlayer.dev/documentation/tiktok/endpoints/resolve-url) · [`media`](https://fetchlayer.dev/documentation/tiktok/endpoints/media) |
| [TikTok Ad Library](https://fetchlayer.dev/documentation/tiktok-ad-library) | `client.tiktok_ad_library` | [`search_ads`](https://fetchlayer.dev/documentation/tiktok-ad-library/endpoints/search-ads) ⟳ · [`advertiser_ads`](https://fetchlayer.dev/documentation/tiktok-ad-library/endpoints/advertiser-ads) ⟳ · [`search_advertisers`](https://fetchlayer.dev/documentation/tiktok-ad-library/endpoints/search-advertisers) · [`advertiser_profile`](https://fetchlayer.dev/documentation/tiktok-ad-library/endpoints/advertiser-profile) · [`ad_detail`](https://fetchlayer.dev/documentation/tiktok-ad-library/endpoints/ad-detail) · [`ad_media`](https://fetchlayer.dev/documentation/tiktok-ad-library/endpoints/ad-media) · [`media`](https://fetchlayer.dev/documentation/tiktok-ad-library/endpoints/media) · [`resolve_url`](https://fetchlayer.dev/documentation/tiktok-ad-library/endpoints/resolve-url) |
| [Tripadvisor](https://fetchlayer.dev/documentation/tripadvisor) | `client.tripadvisor` | [`search_locations`](https://fetchlayer.dev/documentation/tripadvisor/endpoints/search-locations) · [`location_profile`](https://fetchlayer.dev/documentation/tripadvisor/endpoints/location-profile) · [`location_reviews`](https://fetchlayer.dev/documentation/tripadvisor/endpoints/location-reviews) ⟳ · [`location_photos`](https://fetchlayer.dev/documentation/tripadvisor/endpoints/location-photos) ⟳ · [`media`](https://fetchlayer.dev/documentation/tripadvisor/endpoints/media) · [`resolve_url`](https://fetchlayer.dev/documentation/tripadvisor/endpoints/resolve-url) |
| [Trustpilot](https://fetchlayer.dev/documentation/trustpilot) | `client.trustpilot` | [`search_companies`](https://fetchlayer.dev/documentation/trustpilot/endpoints/search-companies) ⟳ · [`company_profile`](https://fetchlayer.dev/documentation/trustpilot/endpoints/company-profile) · [`company_reviews`](https://fetchlayer.dev/documentation/trustpilot/endpoints/company-reviews) ⟳ · [`review`](https://fetchlayer.dev/documentation/trustpilot/endpoints/review) · [`resolve_url`](https://fetchlayer.dev/documentation/trustpilot/endpoints/resolve-url) |
| [Upwork](https://fetchlayer.dev/documentation/upwork) | `client.upwork` | [`search_jobs`](https://fetchlayer.dev/documentation/upwork/endpoints/search-jobs) · [`job_detail`](https://fetchlayer.dev/documentation/upwork/endpoints/job-detail) · [`resolve_url`](https://fetchlayer.dev/documentation/upwork/endpoints/resolve-url) |
| [Web Unblocker](https://fetchlayer.dev/documentation/web-unblocker) | `client.web_unblocker` | [`fetch`](https://fetchlayer.dev/documentation/web-unblocker/endpoints/fetch) ⟳ · [`screenshot`](https://fetchlayer.dev/documentation/web-unblocker/endpoints/screenshot) |
| [Weibo](https://fetchlayer.dev/documentation/weibo) | `client.weibo` | [`post_detail`](https://fetchlayer.dev/documentation/weibo/endpoints/post-detail) · [`post_comments`](https://fetchlayer.dev/documentation/weibo/endpoints/post-comments) ⟳ · [`comment_replies`](https://fetchlayer.dev/documentation/weibo/endpoints/comment-replies) ⟳ · [`user_profile`](https://fetchlayer.dev/documentation/weibo/endpoints/user-profile) · [`user_posts`](https://fetchlayer.dev/documentation/weibo/endpoints/user-posts) ⟳ · [`search_posts`](https://fetchlayer.dev/documentation/weibo/endpoints/search-posts) ⟳ · [`search_users`](https://fetchlayer.dev/documentation/weibo/endpoints/search-users) · [`trending`](https://fetchlayer.dev/documentation/weibo/endpoints/trending) · [`resolve_url`](https://fetchlayer.dev/documentation/weibo/endpoints/resolve-url) · [`media`](https://fetchlayer.dev/documentation/weibo/endpoints/media) |
| [WooCommerce stores](https://fetchlayer.dev/documentation/woocommerce-stores) | `client.woocommerce_stores` | [`detect_store`](https://fetchlayer.dev/documentation/woocommerce-stores/endpoints/detect-store) · [`store_profile`](https://fetchlayer.dev/documentation/woocommerce-stores/endpoints/store-profile) · [`products`](https://fetchlayer.dev/documentation/woocommerce-stores/endpoints/products) ⟳ · [`product_detail`](https://fetchlayer.dev/documentation/woocommerce-stores/endpoints/product-detail) · [`categories`](https://fetchlayer.dev/documentation/woocommerce-stores/endpoints/categories) ⟳ · [`review_providers`](https://fetchlayer.dev/documentation/woocommerce-stores/endpoints/review-providers) · [`product_reviews`](https://fetchlayer.dev/documentation/woocommerce-stores/endpoints/product-reviews) ⟳ · [`store_reviews`](https://fetchlayer.dev/documentation/woocommerce-stores/endpoints/store-reviews) ⟳ · [`media`](https://fetchlayer.dev/documentation/woocommerce-stores/endpoints/media) · [`resolve_url`](https://fetchlayer.dev/documentation/woocommerce-stores/endpoints/resolve-url) |
| [X (Twitter)](https://fetchlayer.dev/documentation/twitter) | `client.twitter` | [`search`](https://fetchlayer.dev/documentation/twitter/endpoints/search) ⟳ · [`tweet_detail`](https://fetchlayer.dev/documentation/twitter/endpoints/tweet-detail) · [`tweet_replies`](https://fetchlayer.dev/documentation/twitter/endpoints/tweet-replies) ⟳ · [`tweet_quotes`](https://fetchlayer.dev/documentation/twitter/endpoints/tweet-quotes) ⟳ · [`tweet_thread`](https://fetchlayer.dev/documentation/twitter/endpoints/tweet-thread) ⟳ · [`video_transcript`](https://fetchlayer.dev/documentation/twitter/endpoints/video-transcript) · [`user_profile_details`](https://fetchlayer.dev/documentation/twitter/endpoints/user-profile-details) · [`about_profile`](https://fetchlayer.dev/documentation/twitter/endpoints/about-profile) · [`user_tweets`](https://fetchlayer.dev/documentation/twitter/endpoints/user-tweets) ⟳ · [`user_replies`](https://fetchlayer.dev/documentation/twitter/endpoints/user-replies) ⟳ · [`following`](https://fetchlayer.dev/documentation/twitter/endpoints/following) ⟳ · [`followers`](https://fetchlayer.dev/documentation/twitter/endpoints/followers) ⟳ · [`verified_followers`](https://fetchlayer.dev/documentation/twitter/endpoints/verified-followers) ⟳ |
| [YouTube](https://fetchlayer.dev/documentation/youtube) | `client.youtube` | [`comments`](https://fetchlayer.dev/documentation/youtube/endpoints/comments) ⟳ · [`transcript`](https://fetchlayer.dev/documentation/youtube/endpoints/transcript) · [`comment_replies`](https://fetchlayer.dev/documentation/youtube/endpoints/replies) · [`search`](https://fetchlayer.dev/documentation/youtube/endpoints/search) ⟳ · [`video`](https://fetchlayer.dev/documentation/youtube/endpoints/video) · [`channel`](https://fetchlayer.dev/documentation/youtube/endpoints/channel) |
| [Account](https://fetchlayer.dev/documentation/fetchlayer) | `client.account` | [`credits`](https://fetchlayer.dev/documentation/fetchlayer/endpoints/me-credits) |

⟳ = also has `*_pages()` (and usually `*_items()`) iterators that follow the cursor for you.
<!-- platforms:end -->

Method names are the endpoint paths in snake_case (`/tweet-replies` becomes `tweet_replies`). Arguments are the request fields in snake_case (`maxItems` becomes `max_items`). A field that collides with a Python keyword gets a trailing underscore (`from` becomes `from_`).

## Responses and types

Each method returns a [pydantic v2](https://docs.pydantic.dev/) model generated from FetchLayer's OpenAPI specs and checked against live responses.

```python
page = client.tiktok.user_videos(username="@nasa", limit=10)
video = page.videos[0]
video.description  # snake_case attributes, typed for your editor and mypy
video["createdAt"]  # the API's own field names work too
page.to_dict()  # the JSON exactly as the API sent it
page.request_id  # X-Request-Id: quote it when you contact support
```

- **Fields the API adds later never break your code.** They are kept on the object (`model.model_extra`, or `model["newField"]`).
- **No field is required**, because a platform can leave any field out. Missing fields are `None`.
- **A field whose live type differs from its declared type** keeps the raw value and emits a `FetchLayerSchemaWarning`. The call does not fail.
- Models live in `fetchlayer.models.<platform>`, for example `from fetchlayer.models.twitter import TwitterTweet`.

## Pagination

List endpoints return one page plus a cursor: `nextCursor` (on Reddit, the `after` parameter). Pass it back as `cursor` to get the next page. You can also let the SDK do it for you:

```python
# Every page, following nextCursor -> cursor until the list ends
for page in client.twitter.followers_pages(handle="NASA", max_pages=3):
    print(len(page.profiles or []), page.next_cursor)

# Or just the items, across pages
for review in client.trustpilot.company_reviews_items(company="www.amazon.com", max_pages=2):
    print(review.rating, review.title)
```

- `*_pages()` and `*_items()` exist on every endpoint that takes a cursor (marked ⟳ in the table above). Both stop when `hasMore`/`hasNextPage` is false, when no cursor comes back, or after `max_pages`.
- Each page is billed like a single call. Many endpoints also accept `max_items`, which makes the API collect several pages server-side in one request.
- **X/Twitter search with `partial_results=True`** (together with `prioritize="completeness"`) returns the results that are ready in time, with `partial: true`. The paginators keep following the cursor to collect the rest.
- The async client has the same methods as async iterators: `async for page in client.reddit.search_pages(...)`.

## Errors and retries

Every API error is raised as a typed exception that keeps the API's stable `code`, its `retryable` flag, the `Retry-After` delay and the request id:

```python
from fetchlayer import FetchLayer, APIError, BadRequestError, InsufficientCreditsError, RateLimitError

client = FetchLayer()
try:
    client.reddit.search(query="python", limit=5)
except BadRequestError as e:  # 400: fix the request; e.message names the field
    print(e.code, e.message, e.missing)
except InsufficientCreditsError:  # 402: top up at https://fetchlayer.dev/pricing
    raise
except RateLimitError as e:  # 429: your account's quota or spend cap
    print(e.code, e.retry_after)
except APIError as e:  # anything else; branch on e.code and e.retryable
    print(e.status, e.code, e.retryable, e.request_id)
```

| Status | Exception | Typical `code` |
| --- | --- | --- |
| 400 | `BadRequestError` | `invalid_input`, `query_too_long` |
| 401 | `AuthenticationError` | `unauthorized` |
| 402 | `InsufficientCreditsError` | `insufficient_credits` |
| 403 | `PermissionDeniedError` | `forbidden`, `account_restricted` |
| 404 | `NotFoundError` | `not_found` |
| 429 | `RateLimitError` | `quota_exceeded`, `spend_cap_reached` (your account's quota or spend cap; check `retryable`) |
| 503 | `ServiceUnavailableError` | `temporarily_unavailable`, `time_limit`, `results_not_ready`, `accounts_unavailable` |
| other 5xx | `InternalServerError` | `internal_error`, `upstream_error` |
| network | `APIConnectionError`, `APITimeoutError` | none |

All of these subclass `fetchlayer.FetchLayerError`.

**Automatic retries.** 429, 502, 503 and 504 responses that the API marks `retryable`, plus network errors, are retried up to `max_retries` times (default 3). The SDK waits for the `Retry-After` the API sends, or uses exponential backoff with jitter when none is sent. It never retries an error the API marks `retryable: false`, and it never waits longer than 60 seconds; past that it raises at once so you can decide. Set `FetchLayer(max_retries=0)` to turn retries off.

## Timeouts

- `timeout_ms` is the API's own per-request time limit, and it is passed straight through. The API answers before the limit runs out, returning what it has where the endpoint supports that, so set it to the longest you are willing to wait: `client.twitter.search(query="python", timeout_ms=30_000)`.
- When you send `timeout_ms`, the SDK's HTTP timeout is raised to at least `timeout_ms` + 10 s, so the connection never drops before the API answers.
- The client-wide HTTP timeout is `FetchLayer(timeout=180)` (seconds). Override it for one call with `timeout=`: `client.reddit.search(query="x", timeout=20)`.

## Use with AI agents / MCP

**Use it from your AI agent (no code):**

```bash
npx fetchlayer
```

This finds Claude Code, Codex, Cursor, VS Code, Antigravity, OpenCode and Hermes on your machine, signs you up free and adds the FetchLayer MCP server to each one. The hosted [MCP server](https://fetchlayer.dev/mcp) lives at `https://mcp.fetchlayer.dev`, works with any MCP client and exposes the same endpoints as this SDK.

**Use it from code:** `pip install fetchlayer`, then use the client as shown above, or hand the endpoints to your own agent as tools:

`fetchlayer.tools` turns every endpoint into a ready-made tool definition. Pick a few platforms, because all of them together make several hundred tools:

```python
import json
from openai import OpenAI
from fetchlayer import FetchLayer
from fetchlayer.tools import openai_tools, call_tool

fl, llm = FetchLayer(), OpenAI()
messages = [{"role": "user", "content": "What are people on r/webdev saying about htmx this week?"}]
tools = openai_tools(platforms=["reddit"])

reply = llm.chat.completions.create(model="gpt-4.1", messages=messages, tools=tools).choices[0].message
for call in reply.tool_calls or []:
    result = call_tool(fl, call.function.name, call.function.arguments)  # the API's JSON
    messages += [reply, {"role": "tool", "tool_call_id": call.id, "content": json.dumps(result)[:50_000]}]
```

| Framework | Helper |
| --- | --- |
| OpenAI Chat Completions | `openai_tools(platforms=[...])` |
| OpenAI Responses API | `openai_response_tools(platforms=[...])` |
| Anthropic Messages API | `anthropic_tools(platforms=[...])` |
| LangChain / LangGraph | `langchain_tools(client, platforms=[...])` (needs `fetchlayer[langchain]`) |
| Anything else | `list_tools()` gives names, JSON schemas and descriptions. Run calls with `call_tool()` / `acall_tool()` |

Tool names are `<platform>_<endpoint>` (`reddit_search`, `youtube_comments`, `google_maps_place_search`), and the arguments are the API's own JSON fields.

**Copy-paste block for coding agents.** If you are an LLM writing code that needs public web or social data, this is the setup:

```bash
pip install fetchlayer
export FETCHLAYER_API_KEY="ss-..."   # https://fetchlayer.dev/signin
```

```python
from fetchlayer import FetchLayer

client = FetchLayer()
result = client.youtube.search(query="rust tutorial")  # any platform: client.<platform>.<endpoint>(...)
print(result.to_dict())
```

Coding agents should read [AGENTS.md](https://github.com/fetchlayer-dev/fetchlayer-python/blob/main/AGENTS.md) (rules, costs and verified recipes) and the compact [llms.txt](https://github.com/fetchlayer-dev/fetchlayer-python/blob/main/llms.txt). The API docs are at [fetchlayer.dev/documentation](https://fetchlayer.dev/documentation).

## Configuration

```python
import httpx
from fetchlayer import FetchLayer

client = FetchLayer(
    api_key="ss-...",  # default: FETCHLAYER_API_KEY
    base_url="https://api.fetchlayer.dev",  # default (or FETCHLAYER_BASE_URL)
    timeout=180,  # HTTP timeout in seconds
    max_retries=3,  # 429/5xx/network retries
    http_client=httpx.Client(timeout=30, headers={"User-Agent": "my-app"}),  # bring your own httpx client
    default_headers={"X-My-App": "1"},
)
```

- **Endpoints newer than this SDK.** Use `extra_body={...}` on any method to send fields it does not know yet, or `client.request("POST", "/platform/endpoint", body={...})` to call any endpoint directly.
- **Clients are thread-safe and reuse connections.** Create one and share it. Use `with FetchLayer() as client:` (or `async with AsyncFetchLayer()`) to close the pool when you are done.

## FAQ

**What is FetchLayer?** [FetchLayer](https://fetchlayer.dev/) is a public-data API. One API key covers Reddit, X/Twitter, TikTok, Instagram, YouTube, Threads, Bluesky, Weibo, Douyin, Google Search, Google Maps, Bing, DuckDuckGo, the App Store and Google Play, Trustpilot, Tripadvisor, Glassdoor, Goodreads, Product Hunt, Amazon, eBay, AliExpress, Temu, Airbnb, Booking.com, Upwork, the Facebook, Google, LinkedIn and TikTok ad libraries, Shopify and WooCommerce stores, and more. Every endpoint returns structured JSON.

**Is this the official Python SDK?** Yes. FetchLayer publishes and maintains it, and it is MIT licensed.

**How much does a call cost?** Billing is per request, usually 1 credit per page of results. Each endpoint's page states its cost. See [pricing](https://fetchlayer.dev/pricing).

**Sync or async?** Both, with identical methods: `FetchLayer` for scripts and notebooks, `AsyncFetchLayer` for asyncio apps and agents that fan out many calls.

**How do I get more than one page?** Use the `*_pages()` / `*_items()` iterators, or pass `max_items` where the endpoint supports it. See [Pagination](#pagination).

**What does a 429 mean?** There are no fixed rate limits. Shared infrastructure adapts to demand, so requests can be slower when demand is high. A guaranteed requests-per-second rate exists only on dedicated enterprise plans. A 429 comes from your own account's quota or spend cap; retryable ones are retried for you.

**Does it work with LangChain, the OpenAI Agents SDK or Claude?** Yes. See [Use with AI agents / MCP](#use-with-ai-agents--mcp). For no-code agents, use the [MCP server](https://fetchlayer.dev/mcp).

**The API returned a field this SDK does not know.** It is kept on the object: read it with `obj["fieldName"]` or `obj.model_extra`.

**Where are the docs for each endpoint?** Each method's docstring has the full endpoint description, and the [platform table](#platforms-and-endpoints) links every method to its page on fetchlayer.dev.

## Related SDKs

- [fetchlayer-js](https://github.com/fetchlayer-dev/fetchlayer-js): JavaScript & TypeScript, every platform (`@fetchlayer/sdk`)
- [fetchlayer-go](https://github.com/fetchlayer-dev/fetchlayer-go): Go, every platform
- [fetchlayer-rust](https://github.com/fetchlayer-dev/fetchlayer-rust): Rust, every platform, async and blocking (`cargo add fetchlayer`)
- [twitter-scraper-js](https://github.com/fetchlayer-dev/twitter-scraper-js): FetchLayer X/Twitter API for JavaScript and TypeScript
- [reddit-scraper-js](https://github.com/fetchlayer-dev/reddit-scraper-js): FetchLayer Reddit API for JavaScript and TypeScript
- [youtube-scraper-js](https://github.com/fetchlayer-dev/youtube-scraper-js): FetchLayer YouTube comments API for JavaScript and TypeScript
- [appstore-scraper-js](https://github.com/fetchlayer-dev/appstore-scraper-js): FetchLayer App Store API for JavaScript and TypeScript
- [tiktok-scraper-js](https://github.com/fetchlayer-dev/tiktok-scraper-js): FetchLayer TikTok API for JavaScript and TypeScript
- All FetchLayer SDKs: [github.com/fetchlayer-dev](https://github.com/fetchlayer-dev)

## Development

The models and resources are generated from FetchLayer's per-platform OpenAPI specs:

```bash
python scripts/fetch_specs.py   # refresh specs/ from fetchlayer.dev
python scripts/generate.py      # regenerate src/fetchlayer/{models,resources} and the README table
pytest                          # offline tests (respx mocks)
FETCHLAYER_LIVE=1 pytest -m live   # a few real, billed calls
```

`scripts/live_verify.py` checks the models against live responses. Its findings are recorded in `scripts/live_patches.py`.

## Links

- [FetchLayer](https://fetchlayer.dev/): website
- [Documentation](https://fetchlayer.dev/documentation): every platform and endpoint
- [Pricing](https://fetchlayer.dev/pricing)
- [MCP server](https://fetchlayer.dev/mcp)
- [Changelog](https://github.com/fetchlayer-dev/fetchlayer-python/blob/main/CHANGELOG.md)
- [Issues and support](https://github.com/fetchlayer-dev/fetchlayer-python/issues)

## License

MIT © HootCodes LTD. See [LICENSE](https://github.com/fetchlayer-dev/fetchlayer-python/blob/main/LICENSE).
