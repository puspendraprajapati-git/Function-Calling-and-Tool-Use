
import os
import json

from groq import Groq
from dotenv import load_dotenv

from calculator.schemas import tools
from calculator.dispatcher import execute_tool


# Load API key from .env
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing from .env")


# Initialize Groq client
client = Groq(api_key=api_key)


# Select a currently supported tool-calling model
MODEL = "openai/gpt-oss-120b"


def ask_ai(user_question):

    messages = [
        {
            "role": "system",
            "content": """
            You are an intelligent calculator assistant.

            You have access to calculator tools.

            Rules:
            1. Use tools for mathematical calculations.
            2. Never invent calculation results.
            3. If a calculation requires multiple steps,
               use the appropriate tools in sequence.
            4. Explain the final answer clearly.
            5. If a tool returns an error, explain it.
            """
        },
        {
            "role": "user",
            "content": user_question
        }
    ]

    # Maximum number of tool-calling rounds
    MAX_ROUNDS = 5

    for round_number in range(MAX_ROUNDS):

        print(f"\n[LLM] Requesting response: round {round_number + 1}")

        # Send messages and tools to Groq
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            tools=tools,
            tool_choice="auto",
            temperature=0
        )

        assistant_message = response.choices[0].message

        # Save assistant response in conversation
        messages.append(assistant_message)

        # Check whether LLM requested any tools
        if not assistant_message.tool_calls:

            return assistant_message.content or "No response generated."

        # Execute every requested tool
        for tool_call in assistant_message.tool_calls:

            function_name = tool_call.function.name

            print(f"[TOOL] Selected: {function_name}")

            result = execute_tool(tool_call)

            print("[TOOL] Result:", result)

            # Send result back to LLM
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(result)
            })

    return "Maximum tool execution rounds reached."
