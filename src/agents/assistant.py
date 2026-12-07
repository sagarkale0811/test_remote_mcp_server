
from langchain_groq import ChatGroq
from langchain.agents import create_agent

from src.config.settings import GROQ_API_KEY
from src.tools.calculator import calculator

import asyncio
from src.mcp.client import (
    get_mcp_tools,
    get_remote_knowledge_mcp_tools
)

# 1. Initialize LLM
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    api_key=GROQ_API_KEY,
    temperature=0
)

# 2. Create reusable agent function

async def ask_agent(question):
    async with get_mcp_tools() as mcp_tools:
        async with get_remote_knowledge_mcp_tools() as knowledge_tools:

            tools = (
                [calculator]
                + mcp_tools
                + knowledge_tools
            )

            agent = create_agent(model=llm, tools=tools)

            response = await agent.ainvoke({
                "messages": [
                    {"role": "user", "content": question}
                ]
            })

            return response["messages"][-1].content

