"""Response schema patches found by scripts/live_verify.py (generated: do not edit by hand).

Keys are (platform slug, endpoint path, dotted property path; [] steps into array items).
Each value is the JSON schema seen in live responses, for fields the OpenAPI spec omits
or types the spec gets wrong. scripts/generate.py merges them into the models.
"""

from typing import Any, Dict, Tuple

RESPONSE_PATCHES: Dict[Tuple[str, str, str], Dict[str, Any]] = {
    ("aliexpress", "/category-products", "query"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("aliexpress", "/product-details", "product.categoryPath.[]"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["object", "string"],
    },
    ("aliexpress", "/product-details", "product.discountedPrice"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "properties": {"amount": {"type": "number"}, "currency": {"type": "string"}, "formatted": {"type": "string"}},
        "type": "object",
    },
    ("aliexpress", "/product-details", "product.discountedPriceMax"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "properties": {"amount": {"type": "number"}, "currency": {"type": "string"}, "formatted": {"type": "string"}},
        "type": "object",
    },
    ("aliexpress", "/product-reviews", "filter"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("aliexpress", "/product-reviews", "pagesRequested"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("aliexpress", "/product-reviews", "sort"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("aliexpress", "/resolve-url", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("amazon", "/product-details", "pagesScraped"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("amazon", "/resolve-url", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("appstore", "/search", "country"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("appstore", "/search", "platform"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("appstore", "/search", "query"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("appstore", "/search", "results.[].appId"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("appstore", "/search", "results.[].ratingCountText"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("appstore", "/search", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("bing", "/rank-check", "degraded"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("bing", "/rank-check", "device"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("bing", "/rank-check", "partial"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("bing", "/rank-check", "timeRange"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("bing", "/resolve-url", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("bing", "/search", "degraded"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("bluesky", "/post-replies", "replies.[].moreReplies"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("bluesky", "/post-replies", "replies.[].replies"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "items": {
            "properties": {
                "moreReplies": {"type": "boolean"},
                "post": {
                    "properties": {
                        "author": {
                            "properties": {
                                "avatarUrl": {"type": "string"},
                                "createdAt": {"type": "string"},
                                "did": {"type": "string"},
                                "displayName": {"type": ["null", "string"]},
                                "handle": {"type": "string"},
                                "isVerified": {"type": "boolean"},
                                "labels": {"items": {"type": "string"}, "type": "array"},
                                "loggedOutVisibility": {"type": "string"},
                                "url": {"type": "string"},
                            },
                            "type": "object",
                        },
                        "bookmarkCount": {"type": "integer"},
                        "cid": {"type": "string"},
                        "createdAt": {"type": "string"},
                        "entities": {
                            "items": {
                                "properties": {
                                    "did": {"type": "string"},
                                    "text": {"type": "string"},
                                    "type": {"type": "string"},
                                },
                                "type": "object",
                            },
                            "type": "array",
                        },
                        "indexedAt": {"type": "string"},
                        "labels": {"type": "array"},
                        "langs": {"items": {"type": "string"}, "type": "array"},
                        "likeCount": {"type": "integer"},
                        "linkCard": {
                            "properties": {
                                "description": {"type": "string"},
                                "imageUrl": {"type": "null"},
                                "title": {"type": "string"},
                                "url": {"type": "string"},
                            },
                            "type": ["null", "object"],
                        },
                        "loggedOutVisibility": {"type": "string"},
                        "media": {"type": "array"},
                        "quoteCount": {"type": "integer"},
                        "quotedPost": {"type": "null"},
                        "quotedUnavailable": {"type": "null"},
                        "replyCount": {"type": "integer"},
                        "replyTo": {
                            "properties": {"parentUri": {"type": "string"}, "rootUri": {"type": "string"}},
                            "type": "object",
                        },
                        "repostCount": {"type": "integer"},
                        "tags": {"type": "array"},
                        "text": {"type": "string"},
                        "uri": {"type": "string"},
                        "url": {"type": "string"},
                    },
                    "type": "object",
                },
                "replies": {"type": "array"},
            },
            "type": "object",
        },
        "type": "array",
    },
    ("booking", "/hotel-reviews", "reviews.[].hostResponse"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "properties": {"text": {"type": "string"}},
        "type": ["object", "string"],
    },
    ("booking", "/search-hotels", "hotels.[].roomOptions.[].cancellation"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "properties": {"description": {"type": "null"}, "freeUntil": {"type": "string"}, "policy": {"type": "string"}},
        "type": ["null", "object"],
    },
    ("booking", "/search-hotels", "hotels.[].roomOptions.[].discounts"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "array",
    },
    ("booking", "/search-hotels", "hotels.[].roomOptions.[].fitsParty"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("booking", "/search-hotels", "hotels.[].roomOptions.[].isGeniusRate"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("booking", "/search-hotels", "hotels.[].roomOptions.[].isMobileRate"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("booking", "/search-hotels", "hotels.[].roomOptions.[].name"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("booking", "/search-hotels", "hotels.[].roomOptions.[].optionId"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("booking", "/search-hotels", "hotels.[].roomOptions.[].prepayment"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("booking", "/search-hotels", "hotels.[].roomOptions.[].priceBeforeDiscount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("booking", "/search-hotels", "hotels.[].roomOptions.[].priceForRequestedRooms"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("booking", "/search-hotels", "hotels.[].roomOptions.[].roomsAvailable"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("booking", "/search-hotels", "hotels.[].roomOptions.[].taxesAndFees"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("chatgpt", "/ai-rank", "country"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("chatgpt", "/ai-rank", "language"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("chatgpt", "/ai-rank", "webSearch"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("chatgpt", "/ask", "answer.prompt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("chatgpt", "/ask", "answer.provider"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("chatgpt", "/ask", "answer.thread"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "properties": {
            "expiresAt": {"type": "string"},
            "held": {"type": "boolean"},
            "id": {"type": "string"},
            "turn": {"type": "integer"},
        },
        "type": "object",
    },
    ("chatgpt", "/mentions", "answer.prompt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("chatgpt", "/mentions", "answer.provider"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("chatgpt", "/mentions", "country"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("chatgpt", "/mentions", "language"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("chatgpt", "/mentions", "otherBrandsMentioned.[].firstMentionIndex"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("chatgpt", "/mentions", "otherBrandsMentioned.[].name"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("chatgpt", "/mentions", "otherBrandsMentioned.[].rank"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("chatgpt", "/mentions", "webSearch"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("chatgpt", "/prompt-discovery", "country"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("chatgpt", "/prompt-discovery", "language"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("chatgpt", "/prompt-discovery", "seedType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("chatgpt", "/visibility-report", "country"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("chatgpt", "/visibility-report", "language"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("chatgpt", "/visibility-report", "runsPerPrompt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("chatgpt", "/visibility-report", "webSearch"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("douyin", "/collection-videos", "collection.coverUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("douyin", "/collection-videos", "collection.updatedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("douyin", "/collection-videos", "videos.[].createTime"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("douyin", "/collection-videos", "videos.[].height"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("douyin", "/collection-videos", "videos.[].width"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("douyin", "/comment-replies", "replies.[].createTime"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("douyin", "/related-videos", "videos.[].createTime"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("douyin", "/related-videos", "videos.[].height"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("douyin", "/related-videos", "videos.[].width"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("douyin", "/resolve-url", "input"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("douyin", "/user-videos", "videos.[].createTime"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("douyin", "/user-videos", "videos.[].height"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("douyin", "/user-videos", "videos.[].width"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("douyin", "/video-comments", "comments.[].createTime"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("douyin", "/video-detail", "video.createTime"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("douyin", "/video-detail", "video.height"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("douyin", "/video-detail", "video.width"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("duckduckgo", "/images", "color"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("duckduckgo", "/images", "layout"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("duckduckgo", "/images", "license"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("duckduckgo", "/images", "type"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("duckduckgo", "/instant-answer", "definitionSource"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("duckduckgo", "/instant-answer", "definitionUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("duckduckgo", "/resolve-url", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("ebay", "/listing-details", "listing.gtin"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("ebay", "/listing-details", "listing.mpn"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("ebay", "/listing-details", "listing.title"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("ebay", "/listing-details", "listing.url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("ebay", "/price-check", "activeCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("ebay", "/price-check", "endedCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("ebay", "/price-check", "items.[].bidCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("ebay", "/price-check", "items.[].timeLeft"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("ebay", "/price-check", "items.[].url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("ebay", "/price-check", "notFoundCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("ebay", "/product-reviews", "product.imageUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("ebay", "/product-reviews", "product.reviewCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("ebay", "/product-reviews", "product.title"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("ebay", "/product-reviews", "product.url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("ebay", "/resolve-url", "page"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("ebay", "/resolve-url", "seller"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("ebay", "/resolve-url", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("ebay", "/seller-feedback", "feedback.[].fromFeedbackScore"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("ebay", "/seller-feedback", "feedback.[].itemId"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("ebay", "/seller-feedback", "feedback.[].itemPrice"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "properties": {"amount": {"type": "integer"}, "currency": {"type": "string"}},
        "type": "object",
    },
    ("ebay", "/seller-feedback", "seller.ratingsLast12Months"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "properties": {
            "negative": {"type": "integer"},
            "neutral": {"type": "integer"},
            "positive": {"type": "integer"},
        },
        "type": "object",
    },
    ("ebay", "/seller-feedback", "seller.ratingsLast6Months"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "properties": {
            "negative": {"type": "integer"},
            "neutral": {"type": "integer"},
            "positive": {"type": "integer"},
        },
        "type": "object",
    },
    ("ebay", "/seller-feedback", "seller.storeUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("ebay", "/seller-feedback", "seller.username"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("facebook-ad-library", "/resolve-url", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("facebook-marketplace", "/listing-detail", "listing.delivery"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "properties": {
            "doorPickup": {"type": "boolean"},
            "pickup": {"type": "boolean"},
            "publicMeetup": {"type": "boolean"},
            "shipping": {"type": "boolean"},
        },
        "type": "object",
    },
    ("facebook-marketplace", "/listing-detail", "listing.id"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("facebook-marketplace", "/listing-detail", "listing.originalPrice"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("facebook-marketplace", "/listing-detail", "listing.postedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("facebook-marketplace", "/listing-detail", "listing.price"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "properties": {"amount": {"type": "integer"}, "currency": {"type": "string"}, "formatted": {"type": "string"}},
        "type": "object",
    },
    ("facebook-marketplace", "/listing-detail", "listing.seller"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "properties": {"id": {"type": "string"}, "name": {"type": "string"}},
        "type": "object",
    },
    ("facebook-marketplace", "/listing-detail", "listing.status"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("facebook-marketplace", "/listing-detail", "listing.title"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("facebook-marketplace", "/listing-detail", "listing.url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("facebook-marketplace", "/resolve-url", "category"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("facebook-marketplace", "/resolve-url", "city"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("facebook-marketplace", "/resolve-url", "listingId"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("facebook-marketplace", "/resolve-url", "query"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("glassdoor", "/company-profile", "profile.glassdoorUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("glassdoor", "/company-profile", "profile.logoUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("glassdoor", "/company-profile", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("glassdoor", "/company-profile", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("glassdoor", "/company-reviews", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("glassdoor", "/company-reviews", "reviews.[].featured"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("glassdoor", "/company-reviews", "reviews.[].locationType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["null", "string"],
    },
    ("glassdoor", "/company-reviews", "reviews.[].notHelpfulCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("glassdoor", "/company-reviews", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("glassdoor", "/company-salaries", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("glassdoor", "/company-salaries", "roles.[].jobTitleId"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("glassdoor", "/company-salaries", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("glassdoor", "/interview-reports", "interviews.[].featured"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("glassdoor", "/interview-reports", "interviews.[].helpfulCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("glassdoor", "/interview-reports", "interviews.[].locationType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("glassdoor", "/interview-reports", "interviews.[].notHelpfulCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("glassdoor", "/interview-reports", "interviews.[].reportedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("glassdoor", "/interview-reports", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("glassdoor", "/interview-reports", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("glassdoor", "/resolve-url", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("glassdoor", "/search-companies", "companies.[].logoUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["null", "string"],
    },
    ("glassdoor", "/search-companies", "companies.[].website"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("glassdoor", "/search-companies", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("glassdoor", "/search-companies", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("goodreads", "/author-profile", "bioHtml"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("goodreads", "/author-profile", "birthPlace"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("goodreads", "/author-profile", "diedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("goodreads", "/author-profile", "influencesText"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("goodreads", "/book-detail", "descriptionHtml"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("goodreads", "/book-detail", "originalTitle"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("goodreads", "/book-detail", "titleComplete"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("goodreads", "/book-detail", "url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("goodreads", "/book-editions", "editions.[].asin"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["null", "string"],
    },
    ("goodreads", "/book-editions", "editions.[].coverUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("goodreads", "/book-editions", "editions.[].isbn13"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["null", "string"],
    },
    ("goodreads", "/book-editions", "editions.[].url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("goodreads", "/book-reviews", "reviews.[].textHtml"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("goodreads", "/book-reviews", "reviews.[].updatedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("goodreads", "/list", "books.[].authors"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "items": {
            "properties": {"id": {"type": "integer"}, "name": {"type": "string"}, "url": {"type": "string"}},
            "type": "object",
        },
        "type": "array",
    },
    ("goodreads", "/list", "books.[].coverUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("goodreads", "/list", "books.[].editionsCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("goodreads", "/list", "books.[].firstPublishedYear"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("goodreads", "/list", "books.[].id"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("goodreads", "/list", "books.[].rating"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "properties": {"average": {"type": "number"}, "count": {"type": "integer"}, "reviewCount": {"type": "null"}},
        "type": "object",
    },
    ("goodreads", "/list", "books.[].title"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("goodreads", "/list", "books.[].url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("goodreads", "/list", "books.[].workId"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("goodreads", "/list", "description"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("goodreads", "/list", "url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("goodreads", "/resolve-url", "value"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("goodreads", "/review-comments", "comments.[].textHtml"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("goodreads", "/review-comments", "comments.[].updatedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("goodreads", "/series", "books.[].editionsCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("goodreads", "/series", "descriptionHtml"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("goodreads", "/series", "subtitle"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("goodreads", "/series", "url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-ad-library", "/ad-detail", "ad.adId"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-ad-library", "/ad-detail", "ad.adLibraryUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-ad-library", "/ad-detail", "ad.advertiserId"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-ad-library", "/ad-detail", "ad.advertiserName"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-ad-library", "/ad-detail", "ad.domain"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("google-ad-library", "/ad-detail", "ad.firstShownUnix"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("google-ad-library", "/ad-detail", "ad.previewImageUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-ad-library", "/ad-detail", "ad.variations.[].height"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["integer", "null"],
    },
    ("google-ad-library", "/ad-detail", "ad.variations.[].index"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("google-ad-library", "/ad-detail", "ad.variations.[].width"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["integer", "null"],
    },
    ("google-ad-library", "/ad-detail", "requestedUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-ad-library", "/ad-detail", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-ad-library", "/ad-detail", "scrapedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-ad-library", "/ad-detail", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-ad-library", "/ad-media", "adId"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-ad-library", "/ad-media", "advertiserId"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-ad-library", "/ad-media", "requestedUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-ad-library", "/ad-media", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-ad-library", "/ad-media", "scrapedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-ad-library", "/ad-media", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-ad-library", "/advertiser-ads", "ads.[].firstShownUnix"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("google-ad-library", "/advertiser-ads", "requestedUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-ad-library", "/advertiser-ads", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-ad-library", "/advertiser-ads", "scrapedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-ad-library", "/advertiser-ads", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-ad-library", "/advertiser-profile", "requestedUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-ad-library", "/advertiser-profile", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-ad-library", "/advertiser-profile", "scrapedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-ad-library", "/advertiser-profile", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-ad-library", "/resolve-url", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-ad-library", "/resolve-url", "url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-ad-library", "/search-ads", "requestedUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-ad-library", "/search-ads", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-ad-library", "/search-ads", "scrapedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-ad-library", "/search-ads", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-ad-library", "/search-advertisers", "query"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-ad-library", "/search-advertisers", "requestedUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-ad-library", "/search-advertisers", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-ad-library", "/search-advertisers", "scrapedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-ad-library", "/search-advertisers", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-maps", "/place-contacts", "scrapedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-maps", "/place-contacts", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-maps", "/place-details", "country"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-maps", "/place-details", "language"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-maps", "/place-details", "place.addressComponents"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "properties": {
            "city": {"type": "string"},
            "countryCode": {"type": "string"},
            "neighborhood": {"type": "null"},
            "postalCode": {"type": "string"},
            "state": {"type": "null"},
            "street": {"type": "string"},
        },
        "type": "object",
    },
    ("google-maps", "/place-details", "place.categories"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "items": {"type": "string"},
        "type": "array",
    },
    ("google-maps", "/place-details", "place.category"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-maps", "/place-details", "place.cid"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-maps", "/place-details", "place.currentStatus"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-maps", "/place-details", "place.featureId"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-maps", "/place-details", "place.phoneInternational"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-maps", "/place-details", "place.reviewCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("google-maps", "/place-details", "place.thumbnailUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-maps", "/place-details", "placeIdOrUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-maps", "/place-details", "scrapedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-maps", "/place-details", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-maps", "/place-search", "coordinates"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("google-maps", "/place-search", "country"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-maps", "/place-search", "filters"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "properties": {},
        "type": "object",
    },
    ("google-maps", "/place-search", "language"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-maps", "/place-search", "location"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-maps", "/place-search", "places.[].addressComponents"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "properties": {
            "city": {"type": "string"},
            "countryCode": {"type": "string"},
            "neighborhood": {"type": "string"},
            "postalCode": {"type": "string"},
            "state": {"type": "string"},
            "street": {"type": "string"},
        },
        "type": "object",
    },
    ("google-maps", "/place-search", "places.[].categories"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "items": {"type": "string"},
        "type": "array",
    },
    ("google-maps", "/place-search", "places.[].category"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-maps", "/place-search", "places.[].cid"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-maps", "/place-search", "places.[].currentStatus"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-maps", "/place-search", "places.[].featureId"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-maps", "/place-search", "places.[].phoneInternational"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["null", "string"],
    },
    ("google-maps", "/place-search", "places.[].plusCode"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("google-maps", "/place-search", "places.[].reviewCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("google-maps", "/place-search", "places.[].thumbnailUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-maps", "/place-search", "scrapedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-maps", "/place-search", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-maps", "/reviews", "analysis"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "properties": {
            "averageRating": {"type": "number"},
            "ratingDistribution": {
                "properties": {
                    "1": {
                        "properties": {"count": {"type": "integer"}, "percentage": {"type": "integer"}},
                        "type": "object",
                    },
                    "2": {
                        "properties": {"count": {"type": "integer"}, "percentage": {"type": "integer"}},
                        "type": "object",
                    },
                    "3": {
                        "properties": {"count": {"type": "integer"}, "percentage": {"type": "integer"}},
                        "type": "object",
                    },
                    "4": {
                        "properties": {"count": {"type": "integer"}, "percentage": {"type": "integer"}},
                        "type": "object",
                    },
                    "5": {
                        "properties": {"count": {"type": "integer"}, "percentage": {"type": "integer"}},
                        "type": "object",
                    },
                },
                "type": "object",
            },
            "totalReviews": {"type": "integer"},
        },
        "type": "object",
    },
    ("google-maps", "/reviews", "entityType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-maps", "/reviews", "filters"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "properties": {
            "maxReviews": {"type": "integer"},
            "pages": {"type": "integer"},
            "reviewsPerPage": {"type": "integer"},
            "sortBy": {"type": "string"},
        },
        "type": "object",
    },
    ("google-maps", "/reviews", "finalUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-maps", "/reviews", "nextPageToken"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-maps", "/reviews", "pagesScraped"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("google-maps", "/reviews", "partial"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("google-maps", "/reviews", "placeId"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-maps", "/reviews", "requestedUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-maps", "/reviews", "resolvedPlaceId"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-maps", "/reviews", "reviewCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("google-maps", "/reviews", "scrapedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-maps", "/reviews", "templateNotes"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "array",
    },
    ("google-maps", "/reviews", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("google-search", "/resolve-url", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("instagram", "/hashtag-posts", "posts.[].assets.[].height"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("instagram", "/hashtag-posts", "posts.[].assets.[].kind"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("instagram", "/hashtag-posts", "posts.[].assets.[].url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("instagram", "/hashtag-posts", "posts.[].assets.[].width"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("instagram", "/post-detail", "post.assets.[].height"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["integer", "null"],
    },
    ("instagram", "/post-detail", "post.assets.[].kind"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("instagram", "/post-detail", "post.assets.[].url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("instagram", "/post-detail", "post.assets.[].width"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["integer", "null"],
    },
    ("instagram", "/reels-feed", "posts.[].assets.[].height"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("instagram", "/reels-feed", "posts.[].assets.[].kind"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("instagram", "/reels-feed", "posts.[].assets.[].url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("instagram", "/reels-feed", "posts.[].assets.[].width"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("instagram", "/reels-search", "posts.[].assets.[].height"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["integer", "null"],
    },
    ("instagram", "/reels-search", "posts.[].assets.[].kind"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("instagram", "/reels-search", "posts.[].assets.[].url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("instagram", "/reels-search", "posts.[].assets.[].width"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["integer", "null"],
    },
    ("instagram", "/tagged-posts", "posts.[].assets.[].height"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("instagram", "/tagged-posts", "posts.[].assets.[].kind"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("instagram", "/tagged-posts", "posts.[].assets.[].url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("instagram", "/tagged-posts", "posts.[].assets.[].width"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("instagram", "/trial-reels", "trialReels.[].assets.[].height"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["integer", "null"],
    },
    ("instagram", "/trial-reels", "trialReels.[].assets.[].kind"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("instagram", "/trial-reels", "trialReels.[].assets.[].url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("instagram", "/trial-reels", "trialReels.[].assets.[].width"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["integer", "null"],
    },
    ("instagram", "/trial-reels", "trialReels.[].isPinned"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("instagram", "/user-posts", "posts.[].assets.[].height"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("instagram", "/user-posts", "posts.[].assets.[].kind"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("instagram", "/user-posts", "posts.[].assets.[].url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("instagram", "/user-posts", "posts.[].assets.[].width"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("instagram", "/user-reels", "posts.[].assets.[].height"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("instagram", "/user-reels", "posts.[].assets.[].kind"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("instagram", "/user-reels", "posts.[].assets.[].url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("instagram", "/user-reels", "posts.[].assets.[].width"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("instagram", "/user-stories", "profile.badges"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "array",
    },
    ("instagram", "/user-stories", "profile.bioLinks"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "items": {
            "properties": {
                "linkType": {"type": "string"},
                "pinned": {"type": "boolean"},
                "title": {"type": "string"},
                "url": {"type": "string"},
            },
            "type": "object",
        },
        "type": "array",
    },
    ("instagram", "/user-stories", "profile.biography"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("instagram", "/user-stories", "profile.country"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("instagram", "/user-stories", "profile.dateJoined"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("instagram", "/user-stories", "profile.fullName"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("instagram", "/user-stories", "profile.hasActiveStory"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("instagram", "/user-stories", "profile.hasReels"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("instagram", "/user-stories", "profile.highlights"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "items": {
            "properties": {"coverUrl": {"type": "string"}, "id": {"type": "string"}, "title": {"type": "string"}},
            "type": "object",
        },
        "type": "array",
    },
    ("instagram", "/user-stories", "profile.id"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("instagram", "/user-stories", "profile.latestStoryAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("instagram", "/user-stories", "profile.memorialized"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("instagram", "/user-stories", "profile.privateAccount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("instagram", "/user-stories", "profile.profilePicUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("instagram", "/user-stories", "profile.pronouns"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "array",
    },
    ("instagram", "/user-stories", "profile.stats"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "properties": {
            "followerCount": {"type": "integer"},
            "followingCount": {"type": "integer"},
            "postCount": {"type": "integer"},
        },
        "type": "object",
    },
    ("instagram", "/user-stories", "profile.textAppUsername"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("instagram", "/user-stories", "profile.url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("instagram", "/user-stories", "profile.username"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("instagram", "/user-stories", "profile.verified"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("link-in-bio", "/detect-provider", "detection.confidence"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("link-in-bio", "/detect-provider", "detection.supportedProviders"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "items": {"type": "string"},
        "type": "array",
    },
    ("link-in-bio", "/resolve-url", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("linkedin-ad-library", "/ad-detail", "ad.adId"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("linkedin-ad-library", "/ad-detail", "ad.adLibraryUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("linkedin-ad-library", "/ad-detail", "ad.advertiser.description"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("linkedin-ad-library", "/ad-detail", "ad.advertiser.displayName"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("linkedin-ad-library", "/ad-detail", "ad.advertiser.logoUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("linkedin-ad-library", "/ad-detail", "ad.advertiser.name"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("linkedin-ad-library", "/ad-detail", "ad.advertiser.profileId"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("linkedin-ad-library", "/ad-detail", "ad.advertiser.profileSlug"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("linkedin-ad-library", "/ad-detail", "ad.advertiser.profileType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("linkedin-ad-library", "/ad-detail", "ad.advertiser.promotedBy"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("linkedin-ad-library", "/ad-detail", "ad.creative.bodyTruncated"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("linkedin-ad-library", "/ad-detail", "ad.creative.ctaTexts"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "items": {"type": "string"},
        "type": "array",
    },
    ("linkedin-ad-library", "/ad-detail", "ad.creative.headline"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("linkedin-ad-library", "/ad-detail", "ad.creative.linkUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("linkedin-ad-library", "/ad-detail", "ad.creative.videos"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "array",
    },
    ("linkedin-ad-library", "/ad-detail", "ad.endDate"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("linkedin-ad-library", "/ad-detail", "ad.format"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("linkedin-ad-library", "/ad-detail", "ad.formatLabel"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("linkedin-ad-library", "/ad-detail", "ad.payer"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("linkedin-ad-library", "/ad-detail", "ad.runDatesLabel"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("linkedin-ad-library", "/ad-detail", "ad.startDate"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("linkedin-ad-library", "/ad-detail", "requestedUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("linkedin-ad-library", "/ad-detail", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("linkedin-ad-library", "/ad-detail", "scrapedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("linkedin-ad-library", "/ad-detail", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("linkedin-ad-library", "/ad-media", "requestedUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("linkedin-ad-library", "/ad-media", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("linkedin-ad-library", "/ad-media", "scrapedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("linkedin-ad-library", "/ad-media", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("linkedin-ad-library", "/advertiser-ads", "ads.[].creative.attachments"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "items": {
            "properties": {
                "imageUrl": {"type": "string"},
                "linkUrl": {"type": "null"},
                "subtitle": {"type": "string"},
                "title": {"type": "string"},
            },
            "type": "object",
        },
        "type": "array",
    },
    ("linkedin-ad-library", "/advertiser-ads", "ads.[].creative.body"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("linkedin-ad-library", "/advertiser-ads", "ads.[].creative.ctaTexts"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "array",
    },
    ("linkedin-ad-library", "/advertiser-ads", "ads.[].creative.headline"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["null", "string"],
    },
    ("linkedin-ad-library", "/advertiser-ads", "ads.[].creative.images"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "items": {
            "properties": {
                "altText": {"type": ["null", "string"]},
                "height": {"type": ["integer", "null"]},
                "url": {"type": "string"},
                "width": {"type": ["integer", "null"]},
            },
            "type": "object",
        },
        "type": "array",
    },
    ("linkedin-ad-library", "/advertiser-ads", "ads.[].creative.linkUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("linkedin-ad-library", "/advertiser-ads", "ads.[].creative.videos"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "array",
    },
    ("linkedin-ad-library", "/advertiser-ads", "pagesRequested"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("linkedin-ad-library", "/advertiser-ads", "requestedUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("linkedin-ad-library", "/advertiser-ads", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("linkedin-ad-library", "/advertiser-ads", "scrapedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("linkedin-ad-library", "/advertiser-ads", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("linkedin-ad-library", "/resolve-url", "endDate"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("linkedin-ad-library", "/resolve-url", "impressionsMax"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("linkedin-ad-library", "/resolve-url", "impressionsMin"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("linkedin-ad-library", "/resolve-url", "startDate"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("linkedin-ad-library", "/resolve-url", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("linkedin-ad-library", "/resolve-url", "url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("linkedin-ad-library", "/search-ads", "ads.[].creative.attachments"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "items": {
            "properties": {
                "imageUrl": {"type": "string"},
                "linkUrl": {"type": "null"},
                "subtitle": {"type": ["null", "string"]},
                "title": {"type": ["null", "string"]},
            },
            "type": "object",
        },
        "type": "array",
    },
    ("linkedin-ad-library", "/search-ads", "ads.[].creative.body"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("linkedin-ad-library", "/search-ads", "ads.[].creative.ctaTexts"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "array",
    },
    ("linkedin-ad-library", "/search-ads", "ads.[].creative.headline"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["null", "string"],
    },
    ("linkedin-ad-library", "/search-ads", "ads.[].creative.images"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "items": {
            "properties": {
                "altText": {"type": ["null", "string"]},
                "height": {"type": "null"},
                "url": {"type": "string"},
                "width": {"type": "null"},
            },
            "type": "object",
        },
        "type": "array",
    },
    ("linkedin-ad-library", "/search-ads", "ads.[].creative.linkUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["null", "string"],
    },
    ("linkedin-ad-library", "/search-ads", "ads.[].creative.videos"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "array",
    },
    ("linkedin-ad-library", "/search-ads", "pagesRequested"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("linkedin-ad-library", "/search-ads", "requestedUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("linkedin-ad-library", "/search-ads", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("linkedin-ad-library", "/search-ads", "scrapedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("linkedin-ad-library", "/search-ads", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("linkedin-ad-library", "/search-advertisers", "advertisers.[].logoUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("linkedin-ad-library", "/search-advertisers", "advertisers.[].profileId"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("linkedin-ad-library", "/search-advertisers", "advertisers.[].profileSlug"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("linkedin-ad-library", "/search-advertisers", "countries"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "items": {"type": "string"},
        "type": "array",
    },
    ("linkedin-ad-library", "/search-advertisers", "pagesScraped"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("linkedin-ad-library", "/search-advertisers", "query"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("linkedin-ad-library", "/search-advertisers", "requestedUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("linkedin-ad-library", "/search-advertisers", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("linkedin-ad-library", "/search-advertisers", "scrapedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("linkedin-ad-library", "/search-advertisers", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/categories", "categories.[].description"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/categories", "categories.[].imageUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/categories", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/categories", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/collection-detail", "collection.collectionId"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/collection-detail", "collection.collectionUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/collection-detail", "collection.coverDownloadUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/collection-detail", "collection.coverUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/collection-detail", "collection.likeCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("makerworld", "/collection-detail", "collection.slug"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("makerworld", "/collection-detail", "collection.tags"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "items": {"type": "string"},
        "type": "array",
    },
    ("makerworld", "/collection-detail", "collection.title"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/collection-detail", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/collection-detail", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/contests", "contests.[].bannerUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/contests", "contests.[].contestUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/contests", "contests.[].description"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/contests", "contests.[].endsAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/contests", "contests.[].name"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/contests", "contests.[].viewCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("makerworld", "/contests", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/contests", "totalAvailable"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("makerworld", "/contests", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/designer-profile", "profile.avatarUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/designer-profile", "profile.bannerUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/designer-profile", "profile.boostCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("makerworld", "/designer-profile", "profile.collectedCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("makerworld", "/designer-profile", "profile.collectionCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("makerworld", "/designer-profile", "profile.followingCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("makerworld", "/designer-profile", "profile.handle"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/designer-profile", "profile.isOfficial"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("makerworld", "/designer-profile", "profile.isVerified"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("makerworld", "/designer-profile", "profile.likeCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("makerworld", "/designer-profile", "profile.links.[]"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["object", "string"],
    },
    ("makerworld", "/designer-profile", "profile.name"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/designer-profile", "profile.printCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("makerworld", "/designer-profile", "profile.profileUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/designer-profile", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/designer-profile", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/model-detail", "model.allowsRemixing"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("makerworld", "/model-detail", "model.attachments"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "array",
    },
    ("makerworld", "/model-detail", "model.coverDownloadUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/model-detail", "model.coverUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/model-detail", "model.createdAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/model-detail", "model.designer"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "properties": {
            "avatarUrl": {"type": "string"},
            "followerCount": {"type": "integer"},
            "handle": {"type": "string"},
            "isVerified": {"type": "boolean"},
            "level": {"type": "integer"},
            "name": {"type": "string"},
            "profileUrl": {"type": "string"},
            "uid": {"type": "string"},
        },
        "type": "object",
    },
    ("makerworld", "/model-detail", "model.fileCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("makerworld", "/model-detail", "model.isExclusive"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("makerworld", "/model-detail", "model.isOfficial"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("makerworld", "/model-detail", "model.isPrintable"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("makerworld", "/model-detail", "model.isStaffPicked"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("makerworld", "/model-detail", "model.licenseNote"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("makerworld", "/model-detail", "model.modelId"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/model-detail", "model.modelType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/model-detail", "model.modelUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/model-detail", "model.nsfw"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("makerworld", "/model-detail", "model.slug"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/model-detail", "model.tags"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "items": {"type": "string"},
        "type": "array",
    },
    ("makerworld", "/model-detail", "model.title"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/model-detail", "model.updatedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/model-detail", "model.videos"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "array",
    },
    ("makerworld", "/model-detail", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/model-detail", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/resolve-url", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/resolve-url", "url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/search-collections", "collections.[].collectionUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/search-collections", "collections.[].coverDownloadUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/search-collections", "collections.[].coverUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/search-collections", "collections.[].description"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["null", "string"],
    },
    ("makerworld", "/search-collections", "collections.[].slug"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/search-collections", "collections.[].tags"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "items": {"type": "string"},
        "type": "array",
    },
    ("makerworld", "/search-collections", "pagesRequested"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("makerworld", "/search-collections", "query"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/search-collections", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/search-collections", "sortBy"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/search-collections", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/search-designers", "designers.[].avatarUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/search-designers", "designers.[].bannerUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/search-designers", "designers.[].boostCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("makerworld", "/search-designers", "designers.[].collectedCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("makerworld", "/search-designers", "designers.[].collectionCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("makerworld", "/search-designers", "designers.[].downloadCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("makerworld", "/search-designers", "designers.[].followingCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("makerworld", "/search-designers", "designers.[].isOfficial"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("makerworld", "/search-designers", "designers.[].isVerified"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("makerworld", "/search-designers", "designers.[].joinedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/search-designers", "designers.[].level"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("makerworld", "/search-designers", "designers.[].likeCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("makerworld", "/search-designers", "designers.[].links"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "array",
    },
    ("makerworld", "/search-designers", "designers.[].name"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/search-designers", "designers.[].pinnedModelIds"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "items": {"type": "string"},
        "type": "array",
    },
    ("makerworld", "/search-designers", "designers.[].pinnedModels"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "items": {
            "properties": {
                "coverDownloadUrl": {"type": "string"},
                "coverUrl": {"type": "string"},
                "createdAt": {"type": "null"},
                "designer": {
                    "properties": {
                        "avatarUrl": {"type": "null"},
                        "followerCount": {"type": "null"},
                        "handle": {"type": "null"},
                        "isVerified": {"type": "boolean"},
                        "level": {"type": "null"},
                        "name": {"type": "null"},
                        "profileUrl": {"type": "null"},
                        "uid": {"type": "string"},
                    },
                    "type": "object",
                },
                "isExclusive": {"type": "boolean"},
                "isOfficial": {"type": "boolean"},
                "isPrintable": {"type": "boolean"},
                "isStaffPicked": {"type": "boolean"},
                "license": {"type": "null"},
                "modelId": {"type": "string"},
                "modelType": {"type": "string"},
                "modelUrl": {"type": "string"},
                "nsfw": {"type": "boolean"},
                "slug": {"type": "string"},
                "stats": {
                    "properties": {
                        "boostCount": {"type": "null"},
                        "collectionCount": {"type": "null"},
                        "commentCount": {"type": "null"},
                        "downloadCount": {"type": "null"},
                        "likeCount": {"type": "null"},
                        "modelFileDownloadCount": {"type": "null"},
                        "printCount": {"type": "null"},
                        "shareCount": {"type": "null"},
                    },
                    "type": "object",
                },
                "tags": {"type": "array"},
                "title": {"type": "string"},
            },
            "type": "object",
        },
        "type": "array",
    },
    ("makerworld", "/search-designers", "designers.[].printCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("makerworld", "/search-designers", "designers.[].printProfileCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("makerworld", "/search-designers", "designers.[].profileUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/search-designers", "pagesRequested"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("makerworld", "/search-designers", "query"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/search-designers", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/search-designers", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/search-models", "models.[].coverDownloadUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/search-models", "models.[].createdAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/search-models", "models.[].isOfficial"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("makerworld", "/search-models", "models.[].isStaffPicked"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("makerworld", "/search-models", "models.[].modelType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/search-models", "models.[].nsfw"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("makerworld", "/search-models", "models.[].slug"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/search-models", "pagesRequested"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("makerworld", "/search-models", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("makerworld", "/search-models", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("playstore", "/reviews", "reviews.[].appId"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("playstore", "/reviews", "reviews.[].helpfulCounts"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("playstore", "/reviews", "reviews.[].position"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("playstore", "/reviews", "reviews.[].reviewedIn"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("playstore", "/reviews", "reviews.[].userImage"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("playstore", "/reviews", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("playstore", "/search", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/browse-models", "models.[].aiGenerated"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("printables", "/browse-models", "models.[].featuredAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("printables", "/browse-models", "models.[].nsfw"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("printables", "/browse-models", "models.[].politicalContent"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("printables", "/browse-models", "models.[].priceBeforeSale"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("printables", "/browse-models", "models.[].slug"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/browse-models", "models.[].updatedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/browse-models", "pagesRequested"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("printables", "/browse-models", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/collection-detail", "collection.createdAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/collection-detail", "collection.id"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/collection-detail", "collection.updatedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/collection-detail", "collection.url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/collection-detail", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/contest-detail", "contest.id"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/contest-detail", "contest.slug"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/contest-detail", "contest.url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/contest-detail", "contest.winners.[].contestId"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/contest-detail", "contest.winners.[].contestName"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/contest-detail", "contest.winners.[].contestSlug"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/contest-detail", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/contests", "contests.[].slug"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/contests", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/filter-values", "categories.[].children"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "items": {"properties": {"id": {"type": "string"}, "name": {"type": "string"}}, "type": "object"},
        "type": "array",
    },
    ("printables", "/filter-values", "categories.[].name"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/filter-values", "categories.[].nameEn"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/filter-values", "categories.[].path"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "items": {
            "properties": {"id": {"type": "string"}, "name": {"type": "string"}, "nameEn": {"type": "string"}},
            "type": "object",
        },
        "type": "array",
    },
    ("printables", "/filter-values", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/model-detail", "model.aiGenerated"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("printables", "/model-detail", "model.category"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "properties": {
            "id": {"type": "string"},
            "name": {"type": "string"},
            "nameEn": {"type": "string"},
            "path": {
                "items": {
                    "properties": {"id": {"type": "string"}, "name": {"type": "string"}, "nameEn": {"type": "string"}},
                    "type": "object",
                },
                "type": "array",
            },
        },
        "type": "object",
    },
    ("printables", "/model-detail", "model.clubExclusive"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("printables", "/model-detail", "model.designer"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "properties": {
            "avatarUrl": {"type": "string"},
            "displayName": {"type": "string"},
            "handle": {"type": "string"},
            "id": {"type": "string"},
            "isCompany": {"type": "boolean"},
            "profileUrl": {"type": "string"},
            "verified": {"type": "boolean"},
        },
        "type": "object",
    },
    ("printables", "/model-detail", "model.featuredAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("printables", "/model-detail", "model.files.[].folder"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("printables", "/model-detail", "model.files.[].id"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/model-detail", "model.files.[].kind"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/model-detail", "model.files.[].name"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/model-detail", "model.files.[].note"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("printables", "/model-detail", "model.files.[].order"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("printables", "/model-detail", "model.files.[].previewUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/model-detail", "model.files.[].sizeBytes"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("printables", "/model-detail", "model.files.[].uploadedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/model-detail", "model.firstPublishedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/model-detail", "model.id"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/model-detail", "model.image"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "properties": {
            "height": {"type": "integer"},
            "id": {"type": "string"},
            "order": {"type": "integer"},
            "rotation": {"type": "integer"},
            "url": {"type": "string"},
            "width": {"type": "integer"},
        },
        "type": "object",
    },
    ("printables", "/model-detail", "model.latestContestPlacement"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("printables", "/model-detail", "model.name"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/model-detail", "model.nsfw"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("printables", "/model-detail", "model.politicalContent"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("printables", "/model-detail", "model.price"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("printables", "/model-detail", "model.priceBeforeSale"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("printables", "/model-detail", "model.publishedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/model-detail", "model.slug"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/model-detail", "model.updatedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/model-detail", "model.url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/model-detail", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/resolve-url", "slug"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/resolve-url", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/search-models", "models.[].aiGenerated"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("printables", "/search-models", "models.[].featuredAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["null", "string"],
    },
    ("printables", "/search-models", "models.[].nsfw"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("printables", "/search-models", "models.[].politicalContent"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("printables", "/search-models", "models.[].priceBeforeSale"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("printables", "/search-models", "models.[].slug"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/search-models", "models.[].updatedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/search-models", "pagesRequested"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("printables", "/search-models", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/user-collections", "collections.[].createdAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/user-collections", "collections.[].descriptionHtml"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["null", "string"],
    },
    ("printables", "/user-collections", "collections.[].owner"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "properties": {
            "avatarUrl": {"type": "string"},
            "displayName": {"type": "string"},
            "handle": {"type": "string"},
            "id": {"type": "string"},
            "isCompany": {"type": "boolean"},
            "profileUrl": {"type": "string"},
            "verified": {"type": "boolean"},
        },
        "type": "object",
    },
    ("printables", "/user-collections", "collections.[].updatedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/user-collections", "collections.[].url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/user-collections", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/user-models", "models.[].aiGenerated"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("printables", "/user-models", "models.[].featuredAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["null", "string"],
    },
    ("printables", "/user-models", "models.[].nsfw"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("printables", "/user-models", "models.[].politicalContent"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("printables", "/user-models", "models.[].priceBeforeSale"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("printables", "/user-models", "models.[].slug"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/user-models", "models.[].updatedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/user-models", "pagesRequested"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("printables", "/user-models", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/user-profile", "profile.avatarUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/user-profile", "profile.id"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/user-profile", "profile.profileUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/user-profile", "profile.verifiedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("printables", "/user-profile", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/collections", "collections.[].id"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/collections", "collections.[].title"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("producthunt", "/collections", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/collections", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/leaderboard", "day"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("producthunt", "/leaderboard", "entries.[].rankPending"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("producthunt", "/leaderboard", "month"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("producthunt", "/leaderboard", "rankingAvailableAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("producthunt", "/leaderboard", "rankingPending"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("producthunt", "/leaderboard", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/leaderboard", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/leaderboard", "week"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("producthunt", "/product-comments", "comments.[].bodyHtml"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/product-comments", "comments.[].createdAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/product-comments", "comments.[].id"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/product-comments", "comments.[].isSticky"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("producthunt", "/product-comments", "comments.[].url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/product-comments", "productSlug"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/product-comments", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/product-comments", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/product-detail", "launch.commentsCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("producthunt", "/product-detail", "launch.createdAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/product-detail", "launch.description"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/product-detail", "launch.id"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/product-detail", "launch.isFeatured"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("producthunt", "/product-detail", "launch.media"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "items": {
            "properties": {
                "height": {"type": "integer"},
                "id": {"type": "string"},
                "kind": {"type": "string"},
                "url": {"type": "string"},
                "videoId": {"type": ["null", "string"]},
                "videoPlatform": {"type": ["null", "string"]},
                "videoUrl": {"type": ["null", "string"]},
                "width": {"type": "integer"},
            },
            "type": "object",
        },
        "type": "array",
    },
    ("producthunt", "/product-detail", "launch.monthlyRank"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("producthunt", "/product-detail", "launch.name"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/product-detail", "launch.pricingLabel"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("producthunt", "/product-detail", "launch.slug"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/product-detail", "launch.tagline"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/product-detail", "launch.thumbnailUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/product-detail", "launch.url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/product-detail", "launch.websiteUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/product-detail", "launch.weeklyRank"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("producthunt", "/product-detail", "product.followersCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("producthunt", "/product-detail", "product.id"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/product-detail", "product.isNoLongerOnline"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("producthunt", "/product-detail", "product.isTopProduct"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("producthunt", "/product-detail", "product.launchesCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("producthunt", "/product-detail", "product.logoUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/product-detail", "product.name"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/product-detail", "product.reviewsCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("producthunt", "/product-detail", "product.screenshots"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "items": {"type": "string"},
        "type": "array",
    },
    ("producthunt", "/product-detail", "product.tagline"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/product-detail", "product.url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/product-detail", "product.websiteDomain"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/product-detail", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/product-detail", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/resolve-url", "categorySlug"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("producthunt", "/resolve-url", "collectionSlug"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("producthunt", "/resolve-url", "leaderboardDay"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("producthunt", "/resolve-url", "leaderboardMonth"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("producthunt", "/resolve-url", "leaderboardWeek"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("producthunt", "/resolve-url", "leaderboardYear"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("producthunt", "/resolve-url", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/resolve-url", "url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/search-products", "products.[].id"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/search-products", "products.[].latestLaunch"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("producthunt", "/search-products", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/search-products", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/topic-products", "products.[].id"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/topic-products", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/topic-products", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/user-profile", "profile.about"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/user-profile", "profile.avatarUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/user-profile", "profile.badgesCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("producthunt", "/user-profile", "profile.collectionsCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("producthunt", "/user-profile", "profile.followingCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("producthunt", "/user-profile", "profile.id"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/user-profile", "profile.isVerified"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("producthunt", "/user-profile", "profile.name"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/user-profile", "profile.productsCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("producthunt", "/user-profile", "profile.profileUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/user-profile", "profile.reviewsCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("producthunt", "/user-profile", "profile.twitterUsername"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("producthunt", "/user-profile", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("producthunt", "/user-profile", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("reddit", "/comment-permalink", "focalComment.authorId"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("reddit", "/comment-permalink", "focalComment.awardCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("reddit", "/comment-permalink", "focalComment.editedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("reddit", "/comment-permalink", "focalComment.isSubmitter"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("reddit", "/comment-permalink", "focalComment.parentId"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("reddit", "/comment-permalink", "focalComment.postFullname"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("reddit", "/comment-permalink", "postAuthorFlair"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("reddit", "/comment-permalink", "postAuthorFlairRichtext"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("reddit", "/community-comments", "incompleteReason"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("reddit", "/community-comments", "partial"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("reddit", "/community-posts", "incompleteReason"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("reddit", "/community-posts", "items.[].archived"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("reddit", "/community-posts", "items.[].authorFlair"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("reddit", "/community-posts", "items.[].authorFlairRichtext"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("reddit", "/community-posts", "partial"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("reddit", "/domain-posts", "incompleteReason"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("reddit", "/domain-posts", "items.[].archived"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("reddit", "/domain-posts", "items.[].authorFlair"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("reddit", "/domain-posts", "items.[].authorFlairRichtext"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("reddit", "/domain-posts", "partial"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("reddit", "/more-comments", "finalUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("reddit", "/popular", "incompleteReason"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("reddit", "/popular", "items.[].archived"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("reddit", "/popular", "items.[].authorFlair"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["null", "string"],
    },
    ("reddit", "/popular", "items.[].authorFlairRichtext"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "items": {
            "properties": {"code": {"type": "string"}, "imageUrl": {"type": "string"}, "type": {"type": "string"}},
            "type": "object",
        },
        "type": ["array", "null"],
    },
    ("reddit", "/popular", "partial"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("reddit", "/post", "authorFlair"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("reddit", "/post", "authorFlairRichtext"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("reddit", "/resolve-url-type", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("reddit", "/search", "items.[].archived"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("reddit", "/search", "items.[].authorFlair"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("reddit", "/search", "items.[].authorFlairRichtext"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("reddit", "/search-comments", "notes"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "array",
    },
    ("reddit", "/search-communities", "incompleteReason"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("reddit", "/search-communities", "items.[].fullname"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("reddit", "/search-communities", "notes"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "array",
    },
    ("reddit", "/search-communities", "partial"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("reddit", "/search-users", "incompleteReason"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("reddit", "/search-users", "items.[].fullname"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("reddit", "/search-users", "notes"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "array",
    },
    ("reddit", "/search-users", "partial"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("reddit", "/user-comments", "incompleteReason"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("reddit", "/user-comments", "partial"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("reddit", "/user-posts", "incompleteReason"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("reddit", "/user-posts", "items.[].archived"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("reddit", "/user-posts", "items.[].authorFlair"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["null", "string"],
    },
    ("reddit", "/user-posts", "items.[].authorFlairRichtext"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "items": {"properties": {"text": {"type": "string"}, "type": {"type": "string"}}, "type": "object"},
        "type": ["array", "null"],
    },
    ("reddit", "/user-posts", "partial"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("reddit", "/user-profile", "accountStatus"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/collections", "products.[].createdAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/collections", "products.[].currency"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/collections", "products.[].descriptionHtml"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["null", "string"],
    },
    ("shopify-stores", "/collections", "products.[].featuredImageUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/collections", "products.[].imageCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("shopify-stores", "/collections", "products.[].priceMax"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/collections", "products.[].updatedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/collections", "products.[].variantCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("shopify-stores", "/collections", "products.[].variants.[].available"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("shopify-stores", "/collections", "products.[].variants.[].barcode"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("shopify-stores", "/collections", "products.[].variants.[].compareAtPrice"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("shopify-stores", "/collections", "products.[].variants.[].createdAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/collections", "products.[].variants.[].featuredImageUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("shopify-stores", "/collections", "products.[].variants.[].grams"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("shopify-stores", "/collections", "products.[].variants.[].id"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/collections", "products.[].variants.[].optionValues"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "items": {"properties": {"name": {"type": "string"}, "value": {"type": "string"}}, "type": "object"},
        "type": "array",
    },
    ("shopify-stores", "/collections", "products.[].variants.[].position"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("shopify-stores", "/collections", "products.[].variants.[].price"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/collections", "products.[].variants.[].requiresShipping"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("shopify-stores", "/collections", "products.[].variants.[].sku"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/collections", "products.[].variants.[].taxable"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("shopify-stores", "/collections", "products.[].variants.[].title"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/collections", "products.[].variants.[].updatedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/product-detail", "product.available"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("shopify-stores", "/product-detail", "product.createdAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/product-detail", "product.currency"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/product-detail", "product.description"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/product-detail", "product.descriptionHtml"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/product-detail", "product.featuredImageUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/product-detail", "product.handle"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/product-detail", "product.id"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/product-detail", "product.imageCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("shopify-stores", "/product-detail", "product.images.[].altText"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("shopify-stores", "/product-detail", "product.images.[].height"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("shopify-stores", "/product-detail", "product.images.[].id"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/product-detail", "product.images.[].position"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("shopify-stores", "/product-detail", "product.images.[].url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/product-detail", "product.images.[].variantIds"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "array",
    },
    ("shopify-stores", "/product-detail", "product.images.[].width"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("shopify-stores", "/product-detail", "product.onSale"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("shopify-stores", "/product-detail", "product.options"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "items": {
            "properties": {
                "name": {"type": "string"},
                "position": {"type": "integer"},
                "values": {"items": {"type": "string"}, "type": "array"},
            },
            "type": "object",
        },
        "type": "array",
    },
    ("shopify-stores", "/product-detail", "product.priceMax"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/product-detail", "product.priceMin"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/product-detail", "product.productType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/product-detail", "product.productUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/product-detail", "product.publishedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/product-detail", "product.tags"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "items": {"type": "string"},
        "type": "array",
    },
    ("shopify-stores", "/product-detail", "product.title"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/product-detail", "product.updatedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/product-detail", "product.variantCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("shopify-stores", "/product-detail", "product.variants.[].available"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("shopify-stores", "/product-detail", "product.variants.[].barcode"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/product-detail", "product.variants.[].compareAtPrice"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("shopify-stores", "/product-detail", "product.variants.[].createdAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/product-detail", "product.variants.[].featuredImageUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("shopify-stores", "/product-detail", "product.variants.[].grams"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("shopify-stores", "/product-detail", "product.variants.[].id"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/product-detail", "product.variants.[].optionValues"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "items": {"properties": {"name": {"type": "string"}, "value": {"type": "string"}}, "type": "object"},
        "type": "array",
    },
    ("shopify-stores", "/product-detail", "product.variants.[].position"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("shopify-stores", "/product-detail", "product.variants.[].price"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/product-detail", "product.variants.[].requiresShipping"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("shopify-stores", "/product-detail", "product.variants.[].sku"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/product-detail", "product.variants.[].taxable"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("shopify-stores", "/product-detail", "product.variants.[].title"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/product-detail", "product.variants.[].updatedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/product-detail", "product.vendor"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/product-reviews", "reviews.[].provider"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/product-reviews", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/products", "products.[].createdAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/products", "products.[].currency"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/products", "products.[].descriptionHtml"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/products", "products.[].featuredImageUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/products", "products.[].imageCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("shopify-stores", "/products", "products.[].priceMax"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/products", "products.[].updatedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/products", "products.[].variantCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("shopify-stores", "/products", "products.[].variants.[].available"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("shopify-stores", "/products", "products.[].variants.[].barcode"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("shopify-stores", "/products", "products.[].variants.[].compareAtPrice"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("shopify-stores", "/products", "products.[].variants.[].createdAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/products", "products.[].variants.[].featuredImageUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("shopify-stores", "/products", "products.[].variants.[].grams"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("shopify-stores", "/products", "products.[].variants.[].id"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/products", "products.[].variants.[].optionValues"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "items": {"properties": {"name": {"type": "string"}, "value": {"type": "string"}}, "type": "object"},
        "type": "array",
    },
    ("shopify-stores", "/products", "products.[].variants.[].position"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("shopify-stores", "/products", "products.[].variants.[].price"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/products", "products.[].variants.[].requiresShipping"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("shopify-stores", "/products", "products.[].variants.[].sku"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/products", "products.[].variants.[].taxable"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("shopify-stores", "/products", "products.[].variants.[].title"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/products", "products.[].variants.[].updatedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/resolve-url", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/review-providers", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/store-profile", "profile.city"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/store-profile", "profile.collectionCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("shopify-stores", "/store-profile", "profile.country"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/store-profile", "profile.description"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/store-profile", "profile.domain"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/store-profile", "profile.locale"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/store-profile", "profile.moneyFormat"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/store-profile", "profile.offersInstallments"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("shopify-stores", "/store-profile", "profile.province"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/store-profile", "profile.storeUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/store-reviews", "reviews.[].provider"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("shopify-stores", "/store-reviews", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("temu", "/price-check", "items.[].url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("temu", "/price-check", "okCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("temu", "/product", "pagesScraped"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("temu", "/product", "product.customization"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("temu", "/product", "product.rating"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "properties": {"average": {"type": "null"}, "reviewCount": {"type": "integer"}, "tags": {"type": "array"}},
        "type": "object",
    },
    ("temu", "/product", "product.soldCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("temu", "/product", "product.store"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "properties": {
            "followerCountText": {"type": "null"},
            "itemCountText": {"type": "string"},
            "logoUrl": {"type": "string"},
            "name": {"type": "string"},
            "rating": {"type": "null"},
            "reviewCount": {"type": "integer"},
            "soldCountText": {"type": "string"},
            "storeId": {"type": "string"},
            "url": {"type": "string"},
        },
        "type": "object",
    },
    ("temu", "/product", "product.topReviews"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "array",
    },
    ("temu", "/product", "variants.[].discountPercent"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["integer", "null"],
    },
    ("temu", "/product", "variants.[].measurements"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("temu", "/product", "variants.[].purchaseLimit"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("temu", "/product", "variants.[].stockQuantity"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("temu", "/product", "variants.[].title"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("temu", "/product", "variants.[].url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("temu", "/resolve-url", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok", "/hashtag-videos", "videos.[].assets.[].height"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("tiktok", "/hashtag-videos", "videos.[].assets.[].kind"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok", "/hashtag-videos", "videos.[].assets.[].url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok", "/hashtag-videos", "videos.[].assets.[].width"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("tiktok", "/hashtag-videos", "videos.[].isPinned"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("tiktok", "/hashtag-videos", "videos.[].mentionedUsers.[].end"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("tiktok", "/hashtag-videos", "videos.[].mentionedUsers.[].secUid"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok", "/hashtag-videos", "videos.[].mentionedUsers.[].userId"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok", "/hashtag-videos", "videos.[].mentionedUsers.[].username"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok", "/hashtag-videos", "videos.[].products"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "array",
    },
    ("tiktok", "/search-videos", "videos.[].assets.[].height"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("tiktok", "/search-videos", "videos.[].assets.[].kind"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok", "/search-videos", "videos.[].assets.[].url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok", "/search-videos", "videos.[].assets.[].width"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("tiktok", "/search-videos", "videos.[].isPinned"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("tiktok", "/search-videos", "videos.[].products"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "array",
    },
    ("tiktok", "/user-videos", "videos.[].assets.[].height"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("tiktok", "/user-videos", "videos.[].assets.[].kind"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok", "/user-videos", "videos.[].assets.[].url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok", "/user-videos", "videos.[].assets.[].width"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("tiktok", "/user-videos", "videos.[].isPinned"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("tiktok", "/user-videos", "videos.[].mentionedUsers.[].end"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("tiktok", "/user-videos", "videos.[].mentionedUsers.[].secUid"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok", "/user-videos", "videos.[].mentionedUsers.[].userId"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok", "/user-videos", "videos.[].mentionedUsers.[].username"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok", "/user-videos", "videos.[].products"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "array",
    },
    ("tiktok", "/video-detail", "video.assets.[].height"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("tiktok", "/video-detail", "video.assets.[].kind"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok", "/video-detail", "video.assets.[].url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok", "/video-detail", "video.assets.[].width"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("tiktok", "/video-detail", "video.isPinned"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("tiktok", "/video-detail", "video.products"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "array",
    },
    ("tiktok-ad-library", "/ad-detail", "requestedUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok-ad-library", "/ad-detail", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok-ad-library", "/ad-detail", "scrapedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok-ad-library", "/ad-detail", "targeting.audienceExcluded"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("tiktok-ad-library", "/ad-detail", "targeting.cities"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "array",
    },
    ("tiktok-ad-library", "/ad-detail", "targeting.creatorInteractions"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("tiktok-ad-library", "/ad-detail", "targeting.deviceModels"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "array",
    },
    ("tiktok-ad-library", "/ad-detail", "targeting.genderTargetingByRegion"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "items": {
            "properties": {"genders": {"items": {"type": "string"}, "type": "array"}, "region": {"type": "string"}},
            "type": "object",
        },
        "type": "array",
    },
    ("tiktok-ad-library", "/ad-detail", "targeting.highSpendingPower"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("tiktok-ad-library", "/ad-detail", "targeting.interests"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok-ad-library", "/ad-detail", "targeting.languages"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "array",
    },
    ("tiktok-ad-library", "/ad-detail", "targeting.operatingSystems"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "array",
    },
    ("tiktok-ad-library", "/ad-detail", "targeting.provinces"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "array",
    },
    ("tiktok-ad-library", "/ad-detail", "targeting.totalRegions"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("tiktok-ad-library", "/ad-detail", "targeting.videoInteractions"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("tiktok-ad-library", "/ad-detail", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok-ad-library", "/ad-media", "requestedUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok-ad-library", "/ad-media", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok-ad-library", "/ad-media", "scrapedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok-ad-library", "/ad-media", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok-ad-library", "/advertiser-ads", "ads.[].firstShownDateUnixMs"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("tiktok-ad-library", "/advertiser-ads", "ads.[].lastShownDateUnixMs"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("tiktok-ad-library", "/advertiser-ads", "filters"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "properties": {
            "adStatus": {"type": "string"},
            "ages": {"items": {"type": "string"}, "type": "array"},
            "countries": {"items": {"type": "string"}, "type": "array"},
            "exactPhrase": {"type": "boolean"},
            "gender": {"type": "string"},
            "mediaType": {"type": "string"},
            "query": {"type": "string"},
            "queryMode": {"type": "string"},
            "reach": {"items": {"type": "string"}, "type": "array"},
            "shownFrom": {"type": "string"},
            "shownTo": {"type": "string"},
            "sortBy": {"type": "string"},
            "sortDirection": {"type": "string"},
        },
        "type": "object",
    },
    ("tiktok-ad-library", "/advertiser-ads", "requestedUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok-ad-library", "/advertiser-ads", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok-ad-library", "/advertiser-ads", "scrapedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok-ad-library", "/advertiser-ads", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok-ad-library", "/advertiser-profile", "profile.accountDisplayName"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("tiktok-ad-library", "/advertiser-profile", "profile.accountUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("tiktok-ad-library", "/advertiser-profile", "profile.adLibraryUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok-ad-library", "/advertiser-profile", "profile.avatarUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("tiktok-ad-library", "/advertiser-profile", "requestedUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok-ad-library", "/advertiser-profile", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok-ad-library", "/advertiser-profile", "scrapedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok-ad-library", "/advertiser-profile", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok-ad-library", "/resolve-url", "advertiserId"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("tiktok-ad-library", "/resolve-url", "gender"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("tiktok-ad-library", "/resolve-url", "queryMode"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("tiktok-ad-library", "/resolve-url", "reach"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "array",
    },
    ("tiktok-ad-library", "/resolve-url", "shownTo"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("tiktok-ad-library", "/resolve-url", "sortBy"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("tiktok-ad-library", "/resolve-url", "sortDirection"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("tiktok-ad-library", "/resolve-url", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok-ad-library", "/search-ads", "ads.[].firstShownDateUnixMs"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("tiktok-ad-library", "/search-ads", "ads.[].lastShownDateUnixMs"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("tiktok-ad-library", "/search-ads", "requestedUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok-ad-library", "/search-ads", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok-ad-library", "/search-ads", "scrapedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok-ad-library", "/search-ads", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok-ad-library", "/search-advertisers", "query"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok-ad-library", "/search-advertisers", "requestedUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok-ad-library", "/search-advertisers", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok-ad-library", "/search-advertisers", "scrapedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tiktok-ad-library", "/search-advertisers", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tripadvisor", "/location-photos", "locationId"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tripadvisor", "/location-photos", "photos.[].mediaType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tripadvisor", "/location-photos", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tripadvisor", "/location-photos", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tripadvisor", "/location-profile", "locationId"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tripadvisor", "/location-profile", "profile.geoHierarchy.[]"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["object", "string"],
    },
    ("tripadvisor", "/location-profile", "profile.locationUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tripadvisor", "/location-profile", "profile.primaryPhotoUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tripadvisor", "/location-profile", "profile.rawPlaceType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tripadvisor", "/location-profile", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tripadvisor", "/location-profile", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tripadvisor", "/location-reviews", "locationId"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tripadvisor", "/location-reviews", "locationName"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tripadvisor", "/location-reviews", "locationType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tripadvisor", "/location-reviews", "pagesRequested"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("tripadvisor", "/location-reviews", "rating"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "number",
    },
    ("tripadvisor", "/location-reviews", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tripadvisor", "/location-reviews", "reviews.[].createdDate"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tripadvisor", "/location-reviews", "reviews.[].rawTripType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["null", "string"],
    },
    ("tripadvisor", "/location-reviews", "reviews.[].reviewUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tripadvisor", "/location-reviews", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tripadvisor", "/resolve-url", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tripadvisor", "/resolve-url", "url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tripadvisor", "/search-locations", "locationTypes"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "items": {"type": "string"},
        "type": "array",
    },
    ("tripadvisor", "/search-locations", "locations.[].locationUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tripadvisor", "/search-locations", "locations.[].region"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tripadvisor", "/search-locations", "locations.[].streetAddress"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tripadvisor", "/search-locations", "locations.[].thumbnailUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tripadvisor", "/search-locations", "query"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tripadvisor", "/search-locations", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("tripadvisor", "/search-locations", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("trustpilot", "/company-profile", "profile.companyId"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("trustpilot", "/company-profile", "profile.countryCode"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("trustpilot", "/company-profile", "profile.logoUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("trustpilot", "/company-profile", "profile.primaryCategory"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("trustpilot", "/company-profile", "profile.profileUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("trustpilot", "/company-profile", "profile.standing.claimedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("trustpilot", "/company-profile", "profile.standing.hasCollectedIncentivisedReviews"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("trustpilot", "/company-profile", "profile.standing.isClaimed"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("trustpilot", "/company-profile", "profile.standing.isClosed"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("trustpilot", "/company-profile", "profile.standing.isCollectingReviews"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("trustpilot", "/company-profile", "profile.standing.isMerged"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("trustpilot", "/company-profile", "profile.standing.isTemporarilyClosed"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("trustpilot", "/company-profile", "profile.standing.lastReplyToNegativeReviewAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("trustpilot", "/company-profile", "profile.standing.negativeReviewCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("trustpilot", "/company-profile", "profile.standing.negativeReviewsWithRepliesCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("trustpilot", "/company-profile", "profile.standing.verifiedByGoogle"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("trustpilot", "/company-profile", "profile.standing.verifiedPaymentMethod"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("trustpilot", "/company-profile", "profile.standing.verifiedUserIdentity"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("trustpilot", "/company-profile", "profile.stars"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "number",
    },
    ("trustpilot", "/company-profile", "profile.websiteTitle"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("trustpilot", "/company-profile", "profile.websiteUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("trustpilot", "/company-reviews", "reviews.[].isPending"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("trustpilot", "/company-reviews", "reviews.[].updatedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["null", "string"],
    },
    ("trustpilot", "/resolve-url", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("trustpilot", "/review", "review.experiencedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("trustpilot", "/review", "review.isFiltered"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("trustpilot", "/review", "review.isPending"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("trustpilot", "/review", "review.language"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("trustpilot", "/review", "review.likes"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("trustpilot", "/review", "review.productNames"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "array",
    },
    ("trustpilot", "/review", "review.publishedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("trustpilot", "/review", "review.reviewId"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("trustpilot", "/review", "review.reviewUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("trustpilot", "/review", "review.updatedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("trustpilot", "/search-companies", "companies.[].logoUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["null", "string"],
    },
    ("trustpilot", "/search-companies", "companies.[].websiteUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("twitter", "/about-profile", "missing"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "array",
    },
    ("twitter", "/about-profile", "partial"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("twitter", "/about-profile", "raw"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("twitter", "/about-profile", "rawIncluded"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("twitter", "/followers", "raw"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("twitter", "/followers", "rawIncluded"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("twitter", "/following", "raw"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("twitter", "/following", "rawIncluded"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("twitter", "/search", "raw"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("twitter", "/search", "rawIncluded"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("twitter", "/tweet-detail", "conversation.[].author.createdAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("twitter", "/tweet-detail", "conversation.[].author.favoritesCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("twitter", "/tweet-detail", "conversation.[].author.tweetsCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("twitter", "/tweet-detail", "raw"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("twitter", "/tweet-detail", "rawIncluded"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("twitter", "/tweet-detail", "tweet.author.createdAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("twitter", "/tweet-detail", "tweet.author.favoritesCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("twitter", "/tweet-detail", "tweet.author.tweetsCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("twitter", "/tweet-quotes", "raw"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("twitter", "/tweet-quotes", "rawIncluded"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("twitter", "/tweet-replies", "raw"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("twitter", "/tweet-replies", "rawIncluded"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("twitter", "/tweet-replies", "replies.[].author.createdAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("twitter", "/tweet-replies", "replies.[].author.favoritesCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("twitter", "/tweet-replies", "replies.[].author.tweetsCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("twitter", "/tweet-thread", "raw"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("twitter", "/tweet-thread", "rawIncluded"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("twitter", "/tweet-thread", "thread.[].author.createdAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("twitter", "/tweet-thread", "thread.[].author.favoritesCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("twitter", "/tweet-thread", "thread.[].author.tweetsCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("twitter", "/tweet-thread", "tweet.author.createdAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("twitter", "/tweet-thread", "tweet.author.favoritesCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("twitter", "/tweet-thread", "tweet.author.tweetsCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("twitter", "/user-profile-details", "raw"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("twitter", "/user-profile-details", "rawIncluded"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("twitter", "/user-replies", "missing"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "items": {"type": "string"},
        "type": "array",
    },
    ("twitter", "/user-replies", "partial"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("twitter", "/user-replies", "raw"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("twitter", "/user-replies", "rawIncluded"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("twitter", "/user-replies", "tweets.[].author.createdAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("twitter", "/user-replies", "tweets.[].author.favoritesCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("twitter", "/user-replies", "tweets.[].author.tweetsCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("twitter", "/user-tweets", "raw"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("twitter", "/user-tweets", "rawIncluded"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("twitter", "/user-tweets", "tweets.[].author.createdAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("twitter", "/user-tweets", "tweets.[].author.favoritesCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("twitter", "/user-tweets", "tweets.[].author.tweetsCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("twitter", "/verified-followers", "raw"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("twitter", "/verified-followers", "rawIncluded"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("twitter", "/video-transcript", "raw"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("twitter", "/video-transcript", "rawIncluded"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("twitter", "/video-transcript", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("twitter", "/video-transcript", "scrapedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("twitter", "/video-transcript", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("upwork", "/search-jobs", "jobs.[].detailFetchedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("weibo", "/comment-replies", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("weibo", "/post-comments", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("weibo", "/post-detail", "post.author.verifiedType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("weibo", "/post-detail", "post.media.[].coverUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("weibo", "/post-detail", "post.media.[].durationSeconds"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("weibo", "/post-detail", "post.media.[].height"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("weibo", "/post-detail", "post.media.[].kind"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("weibo", "/post-detail", "post.media.[].width"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("weibo", "/post-detail", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("weibo", "/resolve-url", "input"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("weibo", "/resolve-url", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("weibo", "/resolve-url", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("weibo", "/search-posts", "posts.[].author.verifiedType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("weibo", "/search-posts", "posts.[].media.[].coverUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["null", "string"],
    },
    ("weibo", "/search-posts", "posts.[].media.[].durationSeconds"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["integer", "null"],
    },
    ("weibo", "/search-posts", "posts.[].media.[].height"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["integer", "null"],
    },
    ("weibo", "/search-posts", "posts.[].media.[].kind"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("weibo", "/search-posts", "posts.[].media.[].width"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["integer", "null"],
    },
    ("weibo", "/search-posts", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("weibo", "/search-users", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("weibo", "/trending", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("weibo", "/user-posts", "posts.[].author.verifiedType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("weibo", "/user-posts", "posts.[].media.[].coverUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["null", "string"],
    },
    ("weibo", "/user-posts", "posts.[].media.[].durationSeconds"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["integer", "null"],
    },
    ("weibo", "/user-posts", "posts.[].media.[].height"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["integer", "null"],
    },
    ("weibo", "/user-posts", "posts.[].media.[].kind"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("weibo", "/user-posts", "posts.[].media.[].width"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["integer", "null"],
    },
    ("weibo", "/user-posts", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("weibo", "/user-profile", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("woocommerce-stores", "/categories", "categories.[].description"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": ["null", "string"],
    },
    ("woocommerce-stores", "/categories", "categories.[].url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("woocommerce-stores", "/categories", "hasNextPage"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("woocommerce-stores", "/categories", "pagesRequested"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("woocommerce-stores", "/categories", "pagesScraped"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("woocommerce-stores", "/categories", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("woocommerce-stores", "/categories", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("woocommerce-stores", "/detect-store", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("woocommerce-stores", "/detect-store", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("woocommerce-stores", "/product-detail", "product.averageRating"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("woocommerce-stores", "/product-detail", "product.brands"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "array",
    },
    ("woocommerce-stores", "/product-detail", "product.categories"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "items": {
            "properties": {
                "id": {"type": "integer"},
                "name": {"type": "string"},
                "slug": {"type": "string"},
                "url": {"type": "string"},
            },
            "type": "object",
        },
        "type": "array",
    },
    ("woocommerce-stores", "/product-detail", "product.dateCreated"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("woocommerce-stores", "/product-detail", "product.dateModified"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("woocommerce-stores", "/product-detail", "product.description"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("woocommerce-stores", "/product-detail", "product.dimensions"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("woocommerce-stores", "/product-detail", "product.id"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("woocommerce-stores", "/product-detail", "product.name"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("woocommerce-stores", "/product-detail", "product.parentId"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("woocommerce-stores", "/product-detail", "product.permalink"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("woocommerce-stores", "/product-detail", "product.prices"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "properties": {
            "currency": {"type": "string"},
            "currencySymbol": {"type": "string"},
            "onSale": {"type": "boolean"},
            "price": {"type": "string"},
            "priceRangeMax": {"type": "null"},
            "priceRangeMin": {"type": "null"},
            "regularPrice": {"type": "string"},
            "salePrice": {"type": "null"},
        },
        "type": "object",
    },
    ("woocommerce-stores", "/product-detail", "product.purchasable"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("woocommerce-stores", "/product-detail", "product.reviewCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("woocommerce-stores", "/product-detail", "product.shortDescription"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("woocommerce-stores", "/product-detail", "product.sku"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("woocommerce-stores", "/product-detail", "product.slug"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("woocommerce-stores", "/product-detail", "product.source"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("woocommerce-stores", "/product-detail", "product.stockQuantity"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("woocommerce-stores", "/product-detail", "product.stockStatus"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("woocommerce-stores", "/product-detail", "product.tags"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "array",
    },
    ("woocommerce-stores", "/product-detail", "product.type"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("woocommerce-stores", "/product-detail", "product.weight"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("woocommerce-stores", "/product-detail", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("woocommerce-stores", "/product-detail", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("woocommerce-stores", "/products", "pagesRequested"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("woocommerce-stores", "/products", "products.[].parentId"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("woocommerce-stores", "/products", "products.[].purchasable"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("woocommerce-stores", "/products", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("woocommerce-stores", "/products", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("woocommerce-stores", "/resolve-url", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("woocommerce-stores", "/resolve-url", "url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("woocommerce-stores", "/review-providers", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("woocommerce-stores", "/review-providers", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("woocommerce-stores", "/store-profile", "profile.domain"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("woocommerce-stores", "/store-profile", "profile.platformVersion"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("woocommerce-stores", "/store-profile", "profile.url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("woocommerce-stores", "/store-profile", "resultType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("woocommerce-stores", "/store-profile", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("youtube", "/channel", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("youtube", "/comments", "depth"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("youtube", "/comments", "entityType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("youtube", "/comments", "scrapedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("youtube", "/comments", "sort"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("youtube", "/comments", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("youtube", "/comments", "videoUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("youtube", "/comments/replies", "comment"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "properties": {
            "authorChannelId": {"type": "string"},
            "authorIsChannelOwner": {"type": "boolean"},
            "authorIsVerified": {"type": "boolean"},
            "comment": {"type": "string"},
            "date": {"type": "string"},
            "hasReplies": {"type": "boolean"},
            "id": {"type": "string"},
            "isHearted": {"type": "boolean"},
            "likes": {"type": "integer"},
            "nestedReplies": {
                "items": {
                    "properties": {
                        "authorChannelId": {"type": "string"},
                        "authorIsChannelOwner": {"type": "boolean"},
                        "authorIsVerified": {"type": "boolean"},
                        "comment": {"type": "string"},
                        "date": {"type": "string"},
                        "hasReplies": {"type": "boolean"},
                        "id": {"type": "string"},
                        "isHearted": {"type": "boolean"},
                        "likes": {"type": "integer"},
                        "replyCount": {"type": "null"},
                        "username": {"type": "string"},
                    },
                    "type": "object",
                },
                "type": "array",
            },
            "replyCount": {"type": "integer"},
            "username": {"type": "string"},
        },
        "type": ["object", "string"],
    },
    ("youtube", "/comments/replies", "commentId"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("youtube", "/comments/replies", "depth"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("youtube", "/comments/replies", "entityType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("youtube", "/comments/replies", "replyCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("youtube", "/comments/replies", "scrapedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("youtube", "/comments/replies", "threadId"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("youtube", "/comments/replies", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("youtube", "/comments/replies", "videoUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("youtube", "/search", "country"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("youtube", "/search", "items.[].durationSeconds"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("youtube", "/search", "items.[].durationText"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("youtube", "/search", "items.[].id"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("youtube", "/search", "items.[].isLive"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("youtube", "/search", "items.[].isUpcoming"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("youtube", "/search", "items.[].itemCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("youtube", "/search", "items.[].itemCountText"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("youtube", "/search", "items.[].liveViewerCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("youtube", "/search", "items.[].playlistKind"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("youtube", "/search", "items.[].scheduledStartAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("youtube", "/search", "items.[].subscriberCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("youtube", "/search", "items.[].subscriberCountText"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "null",
    },
    ("youtube", "/search", "items.[].title"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("youtube", "/search", "items.[].url"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("youtube", "/search", "items.[].viewCount"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("youtube", "/search", "items.[].viewCountIsRounded"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("youtube", "/search", "items.[].viewCountText"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("youtube", "/search", "language"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("youtube", "/search", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("youtube", "/transcript", "availableLanguages"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "items": {
            "properties": {
                "isAutoGenerated": {"type": "boolean"},
                "languageCode": {"type": "string"},
                "name": {"type": "string"},
            },
            "type": "object",
        },
        "type": "array",
    },
    ("youtube", "/transcript", "durationMs"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("youtube", "/transcript", "entityType"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("youtube", "/transcript", "isAutoGenerated"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "boolean",
    },
    ("youtube", "/transcript", "languageCode"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("youtube", "/transcript", "languageName"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("youtube", "/transcript", "scrapedAt"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("youtube", "/transcript", "segments.[].durationMs"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("youtube", "/transcript", "segments.[].startMs"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "integer",
    },
    ("youtube", "/transcript", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("youtube", "/transcript", "videoUrl"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
    ("youtube", "/video", "transport"): {
        "description": "Not in the API reference yet; seen in live responses.",
        "type": "string",
    },
}
