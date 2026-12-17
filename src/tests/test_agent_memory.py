
from src.agents.assistant_agent import PersonalAssistantAgent

assistant = PersonalAssistantAgent()

sessions = ["user_a","user_b",]
while True:
    print("\nChoose User:")
    print("1. User A")
    print("2. User B")
    print("3. Exit")
    choice = input("Select: ")
    if choice == "3":
        break
    if choice == "1":
        session_id = "user_a"
    elif choice == "2":
        session_id = "user_b"
    else:
        print("Invalid choice")
        continue
    user_input = input("You: ")
    response = assistant.chat(
            user_input=user_input,
            session_id=session_id,
            )
    print("AI:", response)

