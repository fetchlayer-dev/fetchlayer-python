"""Async client: find coffee shops in Denver on Google Maps."""

import asyncio

from fetchlayer import AsyncFetchLayer


async def main() -> None:
    async with AsyncFetchLayer() as client:
        places = await client.google_maps.place_search(query="coffee shops", location="Denver, CO", limit=5)
        for place in places.places or []:
            print(place.name, place.rating, place.review_count)


asyncio.run(main())
