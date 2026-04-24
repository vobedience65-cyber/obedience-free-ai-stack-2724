import asyncio
import requests
from concurrent.futures import ThreadPoolExecutor

async def fetch_ai_response(prompt: str):
    """Asynchronously calls the Obedience API to generate text."""
    url = "https://theoxicew-obedience-text-api.hf.space"
    payload = {"text": prompt}
    
    loop = asyncio.get_event_loop()
    # Using run_in_executor because requests is synchronous
    with ThreadPoolExecutor() as pool:
        response = await loop.run_in_executor(pool, lambda: requests.post(url, json=payload))
    
    if response.status_code == 200:
        return response.json()
    return {"error": "API Unavailable"}

async def main():
    prompts = ["Hello AI", "What is the free stack?", "Optimize Python 3.13"]
    tasks = [fetch_ai_response(p) for p in prompts]
    results = await asyncio.gather(*tasks)
    for p, r in zip(prompts, results):
        print(f"Prompt: {p} | Result: {r}")

if __name__ == "__main__":
    asyncio.run(main())