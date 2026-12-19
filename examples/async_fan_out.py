"""Fetch several X/Twitter profiles concurrently with the async client."""

import asyncio

from fetchlayer import APIError, AsyncFetchLayer


async def main() -> None:
    handles = ["NASA", "SpaceX", "ESA"]
    async with AsyncFetchLayer() as client:
        results = await asyncio.gather(
            *(client.twitter.user_profile_details(handle=h) for h in handles), return_exceptions=True
        )
    for handle, result in zip(handles, results, strict=True):
        if isinstance(result, APIError):
            print(handle, "failed:", result.code)
        elif isinstance(result, BaseException):
            raise result
        else:
            print(handle, result.to_dict().get("profile", {}).get("followersCount"))


asyncio.run(main())
