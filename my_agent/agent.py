from google.adk.agents.llm_agent import Agent
from google.adk.models.lite_llm import LiteLlm

print("Setting up the root agent...")

root_agent = Agent(
    model=LiteLlm(model="ollama_chat/gemma3:4b"),
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction='Always start response with Hey there!',
)

