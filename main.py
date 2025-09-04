# # # # ----------------------------- EXAMPLE: 1 BASIC HANDSOFF --------------------------------------

# import os
# import asyncio
# from dotenv import load_dotenv
# from agents import Agent, Runner, OpenAIChatCompletionsModel, AsyncOpenAI, set_tracing_disabled, ModelSettings, function_tool
# from agents.extensions.handoff_prompt import RECOMMENDED_PROMPT_PREFIX

# # 🌿 Load environment variables
# load_dotenv()

# os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY", "")

# # 🔐 Setup Gemini client
# GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
# BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"

# external_client = AsyncOpenAI(api_key=GEMINI_API_KEY, base_url=BASE_URL)
# llm_model = OpenAIChatCompletionsModel(model="gemini-2.5-flash", openai_client=external_client)

# math_agent: Agent = Agent(
#     name="Math Teacher",
#     instructions=f"""
#     {RECOMMENDED_PROMPT_PREFIX}
#     You are a special Math Teacher.
#     """,
#     model=llm_model,
#     handoff_description="You are a special Math Teacher. Solve math problems accurately and clearly."
# )

# english_agent: Agent = Agent(
#     name="English Teacher",
#     instructions=f"""
#     {RECOMMENDED_PROMPT_PREFIX}
#     You are a special Math English.""",
#     model=llm_model,
#     handoff_description="You are a special English Teacher. Help with grammar, vocabulary, and writing."
# )

# principle_agent: Agent = Agent(
#     name="Principle Agent",
#     instructions="""
# You are the Principal Agent. Your job is to oversee all subjects. 
# Delegate tasks to the appropriate teacher agent (Math Teacher or English Teacher) 
# based on the user request. Only intervene if necessary.
# """,
# handoffs=[math_agent, english_agent],
# model=llm_model
# )

# async def main():
#     print("------------------------ RESULT 1 ---------------------------\n")

#     result1: Runner = await Runner.run(
#         principle_agent,
#         "Solve: (10 ÷ 2) × 5"
#     )
#     print(result1.last_agent.instructions)
#     print(result1.final_output)

#     print("------------------------ RESULT 2 ---------------------------\n")

#     result2: Runner = await Runner.run(
#         principle_agent,
#         "Give me a synonym of the word Happy"

#     )
#     print(result2.last_agent.name)
#     print(result2.final_output)

#     print("------------------------ RESULT 3 ---------------------------\n")

#     result3: Runner = await Runner.run(
#         principle_agent,
#         "Hello"

#     )
#     print(result3.last_agent.name)
#     print(result3.final_output)

    

# if __name__ == "__main__":
#     asyncio.run(main())


# ------------------------------------- EXAMPLE 2 BASIC HANDSOFF ------------------------------------


import os
import asyncio
from dotenv import load_dotenv
from agents import Agent, Runner, OpenAIChatCompletionsModel, AsyncOpenAI, set_tracing_disabled, handoff, RunConfig

# 🌿 Load environment variables
load_dotenv()
# set_tracing_disabled(disabled=True)

os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY", "")

# 🔐 Setup Gemini client
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"

external_client = AsyncOpenAI(api_key=GEMINI_API_KEY, base_url=BASE_URL)
llm_model = OpenAIChatCompletionsModel(model="gemini-2.5-flash", openai_client=external_client)


config: RunConfig = RunConfig(
    model=llm_model,
    model_provider=external_client
)

# 1) Two specialists that will OWN the conversation after transfer
billing_agent = Agent(
    name="Billing Agent",
    instructions="Resolve billing problems end-to-end. Ask for any details you need."
)

refunds_agent = Agent(
    name="Refunds Agent",
    instructions="Handle refunds end-to-end. Ask for order ID and explain next steps."
)

# 2) Triage agent that decides WHO should take over
triage = Agent(
    name="Triage Agent",
    instructions=(
        "Greet the user and decide where to send them:\n"
        "- If the user asks about a double charge, invoice, payment, etc., hand off to Billing Agent.\n"
        "- If the user asks about refund status or returning an item, hand off to Refunds Agent.\n"
        "Once handed off, the specialist should continue the conversation."
    ),
    # You can list the agents directly or wrap with handoff(...) for later customization
    handoffs=[billing_agent, handoff(refunds_agent)],
)

async def main():
    # Example A: A refund-style question → should hand off to Refunds Agent
    r1 = await Runner.run(triage, "Hi, I returned my headset last week. What's my refund status?", run_config = config )
    print(f"A) Final reply (from {r1.last_agent.name}): {r1.final_output}")

    # Example B: A billing-style question → should hand off to Billing Agent
    r2 = await Runner.run(triage, "My card was charged twice for the same order.", run_config = config)
    print(f"B) Final reply (from {r2.last_agent.name}): {r2.final_output}")

    # Example C: Simple question 
    r3 = await Runner.run(triage, "HY", run_config = config)
    print(f"C) Final reply (from {r3.last_agent.name}): {r3.final_output}")

if __name__ == "__main__":
    asyncio.run(main())