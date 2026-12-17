
from src.agents.assistant_agent import PersonalAssistantAgent


def test_agent_calculator():
    assistant = PersonalAssistantAgent()
    response = assistant.chat(
            user_input="What is 250 multiplied by 40? Use the calculator.",
            session_id="test_calculator",)
    assert "10000" in response.replace(",", "")

def test_agent_custom_tool():
    assistant = PersonalAssistantAgent()
    response = assistant.chat(
            user_input="Tell me about your framework and backend. Use your assistant info tool.",
            session_id="test_custom_tool",)
    assert "LangChain" in response or "FastAPI" in response

