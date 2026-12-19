"""Typed errors: branch on the stable code and the retryable flag."""

from fetchlayer import APIError, BadRequestError, FetchLayer, InsufficientCreditsError, RateLimitError

client = FetchLayer(max_retries=2)
try:
    client.reddit.search(query="")  # an empty query, to show a 400 (errors are not billed)
except BadRequestError as e:
    print("fix the request:", e.code, e.message, e.missing, "request id:", e.request_id)
except InsufficientCreditsError:
    print("out of credits: https://fetchlayer.dev/pricing")
except RateLimitError as e:
    print("rate limited; retry after", e.retry_after, "s")
except APIError as e:
    print(e.status, e.code, "retryable" if e.retryable else "not retryable")
