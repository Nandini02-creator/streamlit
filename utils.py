from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.documents import Document
from pypdf import PdfReader
#Resume analuzer using RAG and LLM
# RAG Document loading/extract
def extract_pdf(file):  #pdf info will be retrieved
    reader = PdfReader(file)
    text = ""   #str type
    for page in reader.pages:
        text += page.extract_text()
    return text 

# Splitting text
def split_text(text):
    splitter = RecursiveCharacterTextSplitter(chunk_size=300, chunk_overlap=50)
    return splitter.split_text(text)

#Embedding and vector storage
def create_vector_text(text):
    chunks = split_text(text)
    docs=[Document(page_content=c) for c in chunks]
    embedding = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2") #embedding->converting textual data to vectors
    vectorstore= FAISS.from_documents(docs,embedding)
    return vectorstore 