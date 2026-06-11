import os


from openai import OpenAI
from dotenv import load_dotenv
from tenacity import retry
from tenacity import stop_after_attempt
from tenacity import wait_exponential

load_dotenv()
print("OPENAI KEY:", os.getenv("OPENAI_API_KEY"))

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)
@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(
        multiplier=1,
        min=2,
        max=10
    )
)
# def ask_llm(prompt: str):
#     return f"Mock AI Response: {prompt}"

# @retry(
#     stop=stop_after_attempt(3),
#     wait=wait_exponential(
#         multiplier=1,
#         min=2,
#         max=10
#     )
# )
def ask_llm(prompt: str):

    print("\n[LLM REQUEST]")
    print(f"Prompt: {prompt}")

    response = client.chat.completions.create(
        model="openai/gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    answer = response.choices[0].message.content

    print("\n[LLM RESPONSE]")
    print(answer)

    return answer