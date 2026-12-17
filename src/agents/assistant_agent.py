from langchain.agents import create_agent

from src.llm.client import get_llm
from src.tools.calculator import (
            add_numbers,
            multiply_numbers,
                )
from src.tools.personal_info import get_assistant_info
from src.memory.chat_history import ChatMemory
from src.tools.search import web_search
from src.memory.checkpointer import checkpointer

def get_agent():
    llm = get_llm()
    tools = [add_numbers,multiply_numbers,]
    agent = create_agent(
            model=llm,
            tools=tools,
            system_prompt=(
                "You are a helpful AI Personal Assistant. "
                "Use calculator tools when mathematical calculations are needed. "
                "Do not guess calculation results."
                                                ),
                )
    return agent

class PersonalAssistantAgent:
    def __init__(self):
        self.llm = get_llm()
        self.tools = [add_numbers,multiply_numbers,web_search,get_assistant_info,]
        self.memory = ChatMemory()
        self.agent = create_agent(
                model=self.llm,
                tools=self.tools,
                checkpointer=checkpointer,
                system_prompt=(
                    "You are a helpful AI Personal Assistant. "
                    "Use calculator tools for mathematical calculations. "
                    "Use conversation history to understand previous messages. "
                    "Do not guess calculation results."
                    ),
                    )
    def chat(self, user_input: str,session_id: str):
        #history = self.memory.get_messages()
        #messages = history + [{"role": "user","content": user_input,}]
        messages = [{"role": "user","content": user_input,}]
        response = self.agent.invoke({"messages": messages},
                                     config={
                                         "configurable": {
                                             "thread_id": session_id
                                             }
                                            },
                                     )
        answer = response["messages"][-1].content
        #self.memory.add_user_message(user_input)
        #self.memory.add_ai_message(answer)
        #new_messages = response["messages"][len(history):]
        # self.memory.add_messages([
        #    messages[-1],      # user ရဲ့ မေးခွန်း
        #    *new_messages      # tool ခေါ်တာ၊ tool ရလဒ်၊ နောက်ဆုံးအဖြေ
        #                          ])
        return answer

