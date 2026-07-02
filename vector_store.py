from langchain_chroma import Chroma

def create_vector_store(chunks,embeddings):
    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings
    )

    return vectorstore