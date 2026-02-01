from langchain_chroma import Chroma
from langchain.chains import RetrievalQA
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.agents.middleware import dynamic_prompt, ModelRequest
from langchain_core.prompts import ChatPromptTemplate
from app.rag.llm import get_llm, get_embedding
from app.core.config import CHROMA_DIR

@dynamic_prompt
def prompt_with_context(request: ModelRequest , vectorstore) -> str:
    """Inject context into state messages."""
    last_query = request.state["messages"][-1].text
    retrieved_docs = vectorstore.similarity_search(last_query)

    docs_content = "\n\n".join(doc.page_content for doc in retrieved_docs)

    system_message = (
        "You are a helpful assistant. Use the following context in your response:"
        f"\n\n{docs_content}"
        )

    return system_message



class RAGChatBot:
    def __init__(self, api_key: str):
        embedding = get_embedding(api_key)

        vectorstore = Chroma(
            collection_name="kbase",
            embedding_function=embedding,
            persist_directory=str(CHROMA_DIR),
        )

        retriever = vectorstore.as_retriever(search_kwargs={"k": 4})
        llm = get_llm(api_key)



        system_prompt = (
            "Answer strictly from the context below. \n\n{context} "
            "If the answer is not present, say you don't know."
        )

        prompt = ChatPromptTemplate.from_messages(
            [("system", system_prompt), ("human", "{input}")]
        )

        agent = create_agent(model, tools=[], middleware=[prompt_with_context])


        chain_type_kwargs = {"prompt": prompt}
        self.chain = RetrievalQA.from_chain_type(llm , chain_type="stuff", retriever=retriever  , chain_type_kwargs=chain_type_kwargs)
        # chain = create_stuff_documents_chain(llm, prompt)
        #  = create_retrieval_chain(retriever, chain)

    def chat(self, question: str) -> str:
        res = self.chain.run({"query": question})
        return res["answer"]
