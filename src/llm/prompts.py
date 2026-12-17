from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder

assistant_prompt = ChatPromptTemplate.from_messages([
        ("system",
                 """
                 You are a helpful AI Personal Assistant.

                 Your responsibilities:
                 - Answer clearly and politely.
                 - Help users solve problems.
                 - Give accurate information.
                 - If you don't know something, say so.
                 """),
        MessagesPlaceholder(variable_name="history"),
        ("human", "{user_input}")
            ])

