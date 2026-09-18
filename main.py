import os
from dotenv import load_dotenv
import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from langchain_groq import ChatGroq

load_dotenv()
# os.environ['GROQ_API_KEY']=os.getenv('GROQ_API_KEY')

async def main():
    client = MultiServerMCPClient({
        'math': {
            'transport': 'stdio',
            'command': 'python',
            'args': ['mcp_server.py']
        }
    })
    

    tools = await client.get_tools()

    llm=ChatGroq(model='llama-3.1-8b-instant',
                 temperature=0.2,
                 max_tokens=100)
    
    agent = create_agent(
        model=llm,
        tools=tools,
        system_prompt="""extract the mathematical equation from the 
                        user's query(all the expression enclosed inside the brackets) and send it to the math tool as in string format 
                        dont forget to send the exact mathematical form with all brackets in string format"""
    )
    
    # The agent SHOULD automatically execute the full loop
    response = await agent.ainvoke({
        'messages': [{'role': 'user', 'content': " calculate the expression c"}]
    })
    
    # Print the FINAL answer
    print(response['messages'][-1].content)

if __name__ == '__main__':
    asyncio.run(main())