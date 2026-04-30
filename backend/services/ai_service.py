from langchain_community.llms import Ollama
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.vectorstores import Chroma
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.chains import create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.document_loaders import PyPDFLoader

# Modèles locaux via Ollama
# Nomic est le meilleur modèle léger pour la vectorisation (embeddings)
EMBEDDING_MODEL = "nomic-embed-text" 
# Phi-3 est le meilleur "petit" modèle pour répondre aux questions
LLM_MODEL = "phi3" 
VECTOR_DB_DIR = "./chroma_db"

def initialize_vector_db():
    embeddings = OllamaEmbeddings(model=EMBEDDING_MODEL)
    vectorstore = Chroma(persist_directory=VECTOR_DB_DIR, embedding_function=embeddings)
    return vectorstore

def process_pdf(file_path: str):
    """Extrait le texte du PDF, le découpe, et le sauvegarde dans ChromaDB"""
    loader = PyPDFLoader(file_path)
    documents = loader.load()
    
    # Découpage du texte en petits morceaux (chunks)
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    splits = text_splitter.split_documents(documents)
    
    # Sauvegarde dans la base de données
    vectorstore = initialize_vector_db()
    vectorstore.add_documents(documents=splits)
    return len(splits)

def ask_question(question: str):
    """Pose une question à l'IA en se basant sur les PDF sauvegardés"""
    llm = Ollama(model=LLM_MODEL)
    vectorstore = initialize_vector_db()
    
    # Cherche les 3 meilleurs passages dans le PDF
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
    
    # Prompt système : instructions pour l'IA
    system_prompt = (
        "Vous êtes un assistant IA très intelligent. Utilisez uniquement le contexte fourni "
        "pour répondre à la question de l'utilisateur. Si vous ne trouvez pas la réponse "
        "dans le contexte, dites simplement que vous ne savez pas, n'inventez rien. "
        "Répondez en français.\n\n"
        "Contexte:\n{context}"
    )
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("human", "{input}"),
    ])
    
    question_answer_chain = create_stuff_documents_chain(llm, prompt)
    rag_chain = create_retrieval_chain(retriever, question_answer_chain)
    
    response = rag_chain.invoke({"input": question})
    return response["answer"]
