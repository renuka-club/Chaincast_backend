import asyncio
from dotenv import load_dotenv
load_dotenv()
from app.chains.social_chains import create_parallel_generation_chain

async def main():
    input_data = {
        'topic': 'test', 'industry': 'tech', 'tone': 'prof', 
        'audience': 'all', 'goal': 'none', 'keywords': 'test', 'cta': 'none'
    }
    chain = create_parallel_generation_chain()
    async for chunk in chain.astream(input_data):
        print(chunk)

if __name__ == '__main__':
    asyncio.run(main())
