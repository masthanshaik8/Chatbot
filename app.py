import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

from langchain_ollama import OllamaLLM

from langchain_core.prompts import ChatPromptTemplate
from langchain.chains import create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain

PDF_PATH = "data/TCS-annual-report-2024-2025.pdf"
DB_PATH = "chroma_db"

def create_vector_database():
    print("Loading PDF...")
    loader = PyPDFLoader(PDF_PATH)
    documents = loader.load()

    print("Splitting document...")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    chunks = splitter.split_documents(documents)
    print("Creating embeddings...")
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    print("Saving vectors...")
    vector_db = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=DB_PATH
    )
    return vector_db

def load_vector_database():
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    vector_db = Chroma(
        persist_directory=DB_PATH,
        embedding_function=embeddings
    )
    return vector_db

def main():
    if not os.path.exists(PDF_PATH):
        print("PDF not found.")
        return

    if not os.path.exists(DB_PATH):
        vector_db = create_vector_database()

    else:
        print("Loading existing Chroma database...")
        vector_db = load_vector_database()
    retriever = vector_db.as_retriever(
        search_kwargs={"k": 4}
    )
    llm = OllamaLLM(
        model="llama3"
    )

    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                """
You are an AI Assistant.
Answer only from the provided context.
If the answer is not available in the document,
say:
"I couldn't find that information in the document."

Context:
{context}
"""
            ),
            ("human", "{input}")
        ]
    )
    qa_chain = create_stuff_documents_chain(
        llm,
        prompt
    )
    rag_chain = create_retrieval_chain(
        retriever,
        qa_chain
    )

    print("Chatbot Ready Type exit to quit")

    while True:
        question = input("\nYou : ")
        if question.lower() == "exit":
            break

        try:
            response = rag_chain.invoke(
                {
                    "input": question
                }
            )
            print("\nAI :", response["answer"])
        except Exception as e:
            print(e)

if __name__ == "__main__":
    main()