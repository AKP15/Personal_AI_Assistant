from langchain.tools import tool

@tool
def get_assistant_info() -> str:
    """Get information about this AI assistant."""
    return """
            Assistant Name: Personal AI Assistant
            Model: Llama 3.2 3B
            Framework: LangChain
            Backend: FastAPI
            Memory: SQLite Checkpointer
                                    """

