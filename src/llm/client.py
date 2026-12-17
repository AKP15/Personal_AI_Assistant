
from langchain_ollama import ChatOllama
from src.llm.prompts import assistant_prompt
from src.memory.chat_history import ChatMemory

def get_llm():
    llm = ChatOllama(
        model="llama3.2:3b",
        temperature=0.7,
        base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"),
            
    )

    return llm
def ask_assistant(user_input: str):
    llm = get_llm()
    chain = assistant_prompt | llm
    response = chain.invoke({
        "user_input": user_input
                                })
    return response.content

class PersonalAssistant:
    def __init__(self):
        self.llm = get_llm()
        self.memory = ChatMemory()
        self.chain = assistant_prompt | self.llm
    def chat(self, user_input: str):
        response = self.chain.invoke({
            "history": self.memory.get_messages(),
            "user_input": user_input
                                    })
        self.memory.add_user_message(user_input)
        self.memory.add_ai_message(response.content)
        return response.content
