from ollama import AsyncClient, ResponseError
import asyncio

MODEL = "qwen3:0.6b"


async def chat():
    client = AsyncClient(host="http://nginx-balancer:80")
    message = {"role": "user", "content": "hello world!"}
    while True:
        try:
            response = await client.chat(model=MODEL, messages=[message], stream=False)
            print(response.message["content"])
            break
        except ResponseError as e:
            print("Error:", e.error)
            if e.status_code == 404:
                print("Downloading!")
                await client.pull(MODEL, stream=False)


if __name__ == "__main__":
    asyncio.run(chat())
