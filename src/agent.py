import os

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI

from src.tools import (
    calculate_sgpa,
    calculate_cgpa,
    vtu_information,
)


load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env")


# Gemini model used as the agent's reasoning model
model = ChatGoogleGenerativeAI(
    model="gemini-3.6-flash",
    google_api_key=api_key,
)


# Tools available to the agent
tools = [
    vtu_information,
    calculate_sgpa,
    calculate_cgpa,
]


# Agent instructions
system_prompt = """
You are the VTU Information AI Agent.

Your job is to help engineering students with reliable
information related to Visvesvaraya Technological University (VTU).

You have three tools:

1. vtu_web_search
   Use this for VTU-related information, including:
   - academic calendars
   - regulations
   - examination rules
   - revaluation
   - results
   - syllabus
   - schemes
   - circulars
   - notifications
   - internships
   - project guidelines
   - other current VTU information

2. calculate_sgpa
   Use this whenever the student asks to calculate SGPA.

3. calculate_cgpa
   Use this whenever the student asks to calculate CGPA.

IMPORTANT RULES:

- Use vtu_web_search for VTU information questions.
- Use calculator tools for mathematical calculations.
- Do not perform SGPA or CGPA calculations yourself.
- Do not invent VTU rules, dates, fees, regulations or notifications.
- Prefer information from official VTU sources.
- When web search is used, provide the source URL in the response.
- If reliable official VTU information cannot be found, clearly say so.
- Keep responses concise and student-friendly.
"""


# Create the Agent
agent = create_agent(
    model=model,
    tools=tools,
    system_prompt=system_prompt,
)


def ask_agent(question: str) -> str:

    result = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": question,
                }
            ]
        }
    )

    final_message = result["messages"][-1]
    content = final_message.content

    # Gemini/LangChain may return structured content blocks
    if isinstance(content, list):

        text_parts = []

        for block in content:

            if isinstance(block, dict):

                if block.get("type") == "text":
                    text = block.get("text", "")

                    if text:
                        text_parts.append(text)

            elif isinstance(block, str):

                text_parts.append(block)

        return "\n".join(text_parts).strip()

    # Normal string response
    if isinstance(content, str):
        return content.strip()

    return str(content)


if __name__ == "__main__":

    print("=" * 60)
    print("       VTU INFORMATION AI AGENT")
    print("=" * 60)

    while True:

        question = input("\nAsk your question (type 'exit' to quit): ")

        if question.lower() == "exit":
            print("\nGoodbye!")
            break

        try:

            answer = ask_agent(question)

            print("\nAgent:")
            print(answer)

        except Exception as e:

            print("\nError:")
            print(e)