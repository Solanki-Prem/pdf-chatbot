from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder

prompt = ChatPromptTemplate([
    ('system','Answer from the given context only\n {context}.If you dont have enough information just say you dont know'),
    MessagesPlaceholder(variable_name='chat_history'),
    ('human','Question\n {question}')
])

