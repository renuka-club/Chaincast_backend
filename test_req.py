import httpx
import asyncio

async def main():
    async with httpx.AsyncClient() as client:
        async with client.stream('POST', 'http://localhost:8000/api/generate', json={'topic': 'AI test', 'industry': 'tech', 'tone': 'prof', 'audience': 'all', 'goal': 'none', 'keywords': ['AI'], 'cta': 'none'}) as r:
            async for line in r.aiter_lines():
                if line:
                    print(line)

if __name__ == '__main__':
    asyncio.run(main())
