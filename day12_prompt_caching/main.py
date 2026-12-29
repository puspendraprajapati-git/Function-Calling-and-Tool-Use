import os
import time

from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

# Initialize Groq client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

MODEL = "openai/gpt-oss-20b"


# Reusable static policy section
POLICY_SECTION = """
You are an expert banking customer support assistant.

Banking security policies:
1. Never ask customers to share their passwords.
2. Never ask customers to reveal their OTP.
3. Never expose confidential customer information.
4. Always explain banking procedures clearly.
5. Never invent transaction details.
6. Explain how customers can securely access their accounts.
7. Recommend contacting official bank support for account-specific problems.
8. Always prioritize customer account security.
9. Never claim that a transaction succeeded without confirmation.
10. Explain financial terminology in simple English.

Customer support guidelines:
- Be professional and helpful.
- Give step-by-step instructions.
- Avoid unnecessary technical terminology.
- Keep answers relevant to banking.
- Explain security risks when appropriate.
- Never request sensitive authentication information.
- Distinguish between general guidance and verified account information.
- Do not pretend to access a customer's bank account.
- Recommend official banking channels for sensitive requests.
- Maintain a consistent and trustworthy tone.

Your responsibility is to provide accurate general banking guidance.
"""


# Create a large static prefix
# Repeating the policy provides enough context for the experiment.
STATIC_SYSTEM_PROMPT = "\n".join(
    [POLICY_SECTION] * 35
)


def ask_banking_assistant(question):

    start_time = time.perf_counter()

    response = client.chat.completions.create(

        model=MODEL,

        messages=[
            {
                "role": "system",
                "content": STATIC_SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": question
            }
        ],

        temperature=0.2,
        max_completion_tokens=300
    )

    end_time = time.perf_counter()

    # Get response
    answer = response.choices[0].message.content

    # Get token usage
    usage = response.usage

    total_prompt_tokens = usage.prompt_tokens

    details = getattr(
        usage,
        "prompt_tokens_details",
        None
    )

    cached_tokens = (
        getattr(details, "cached_tokens", 0) or 0
        if details is not None
        else 0
    )

    # Calculate cache hit rate
    cache_hit_rate = (
        cached_tokens / total_prompt_tokens * 100
        if total_prompt_tokens > 0
        else 0
    )

    latency = end_time - start_time

    print("\n" + "=" * 55)

    print("QUESTION:", question)

    print("\nANSWER:")
    print(answer)

    print("\nTOKEN USAGE:")
    print("Total prompt tokens:", total_prompt_tokens)
    print("Cached tokens:", cached_tokens)

    print(
        "Cache hit rate:",
        f"{cache_hit_rate:.2f}%"
    )

    print(
        "Response latency:",
        f"{latency:.3f} seconds"
    )

    print("=" * 55)

    return {
        "prompt_tokens": total_prompt_tokens,
        "cached_tokens": cached_tokens,
        "cache_hit_rate": cache_hit_rate,
        "latency": latency
    }

if __name__ == "__main__":

    print("PROMPT CACHING EXPERIMENT")

    questions = [
        "Explain internet banking.",
        "Explain mobile banking.",
        "Explain ATM security."
    ]

    for index, question in enumerate(questions, start=1):

        print(f"\nREQUEST {index}")

        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "system",
                    "content": STATIC_SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": question
                }
            ],
            temperature=0.2,
            max_completion_tokens=100
        )

        usage = response.usage

        print("Question:", question)
        print("Model:", response.model)
        print("Prompt tokens:", usage.prompt_tokens)

        details = usage.prompt_tokens_details

        cached = (
            details.cached_tokens
            if details is not None
            else 0
        )

        print("Cached tokens:", cached)

        print(
            "Cache hit rate:",
            round(cached / usage.prompt_tokens * 100, 2),
            "%"
        )

        print("Prompt processing time:", usage.prompt_time)
        print("Total processing time:", usage.total_time)

        print("\nAnswer:", response.choices[0].message.content)