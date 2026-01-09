from langchain_community.chat_models import ChatOllama
from langchain_community.embeddings import OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_community.document_loaders import PyPDFLoader

pdf_path=''

"------------------------------loader----------------------------------------------------------"

loader=PyPDFLoader(pdf_path)

pdf=loader.load()

"-----------------------------splitter---------------------------------------------------------"

splitter=RecursiveCharacterTextSplitter(
    chunk_size=1000,  
    chunk_overlap=100
)

text=splitter.split_documents(pdf)

"------------------------------embed_model-----------------------------------------------------"

model=OllamaEmbeddings(model='nomic-embed-text:v1.5')


"-------------------------------------vectore_store---------------------------------------------"


vector_store=Chroma.from_documents(
    embedding=model,
    documents=text
)


'--------------------------------retriver---------------------------------------------------'

retriver=vector_store.as_retriever(search_type='similarity',search_kwargs={'k':4})



"--------------------------------chat_model-----------------------------------------------"
model2=ChatOllama(model='llama3:latest')


'----------------prompt--------------------------------------------------------------------'

prompt=PromptTemplate(
    template='you are helpful assistant.answer only from the provided transcript content if content is inffusent just say you dont know{context}question:{question}'
    ,input_variables=['context','question']
)
"------------------------------------------docs---------------------------------------------"

def format_docs(retrived_docs):
    context_text="\n\n".join(doc.page_content for doc in retrived_docs)

    return context_text


"-------------------------------------lamabda_runabble------------------------------------------"

from langchain_core.runnables import RunnableLambda,RunnableParallel,RunnablePassthrough


parallel_chain=RunnableParallel({
    'context':retriver|RunnableLambda(format_docs),
    'question':RunnablePassthrough()
})
"--------------------------------parser--------------------------------------------------"
parser=StrOutputParser()

chain=parallel_chain|prompt|model2|parser

question = ""
response = chain.invoke(question)

print(response)