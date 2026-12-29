import asyncio
import time


async def fetch_city(city: str) -> str:
    await asyncio.sleep(0.2)  # real code: await client.get(url)
    return f"{city}: 24C"


async def main():
    cities = ["Gwalior", "Delhi", "Mumbai", "Pune", "Jaipur"]
    t0 = time.perf_counter()
    results = await asyncio.gather(*(fetch_city(c) for c in cities))
    print(results)
    print(f"Done in {time.perf_counter() - t0:.1f}s")


if __name__ == "__main__":
    asyncio.run(main())
