from embedding_model import embedding
from llm import model
from pdf_loader import load_pdf
from prompts import prompt
from text_splitter import text_splitter
from vector_store import create_vector_store
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda,RunnableParallel,RunnablePassthrough
from langchain_core.messages import HumanMessage,AIMessage

pdf_path = input('Enter the pdf path...')
documents = load_pdf(pdf_path=pdf_path)

chunks = text_splitter(documents=documents)

vectorstore = create_vector_store(chunks=chunks,embeddings=embedding)

retriever = vectorstore.as_retriever(
    search_type='mmr',
    search_kwargs={'k':2}
)

parser = StrOutputParser()

chat_history = []

def format_docs(retrieved_docs):
    context_text = "\n\n".join(doc.page_content for doc in retrieved_docs)
    return context_text

while True:

    question = input('You: ')

    if question.lower() == 'quit':
        break

    chat_history.append(HumanMessage(content=question))

    parallel_chain = RunnableParallel({
        'context': (lambda x: x['question']) | retriever | RunnableLambda(format_docs),
        'question': lambda x: x['question'],
        'chat_history': RunnableLambda(lambda x: x['chat_history'])
    })

    main_chain = parallel_chain |prompt | model | parser

    result = main_chain.invoke({'question':question,'chat_history':chat_history})
    chat_history.append(AIMessage(content=result))
    print("AI : ",result)



print(chat_history)

