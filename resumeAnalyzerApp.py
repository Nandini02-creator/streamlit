import streamlit as st
from utils import extract_pdf, create_vector_text

from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

st.set_page_config(page_title="Help4Code Placement RAG")
st.title("Help4Code Placement Ready AI")

resume_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
jd_text = st.text_area("Paste Job Description")

if st.button("Analyze"):

    if resume_file and jd_text:

        # Extract resume
        resume_text = extract_pdf(resume_file)

        # Combine resume + JD
        combine_text = resume_text + "\n\n" + jd_text

        # Create vector store
        vectorstore = create_vector_text(combine_text)
        retriever = vectorstore.as_retriever()

        # Load Ollama LLM
        llm = OllamaLLM(model="gemma2:latest")

        # Prompt
        prompt = ChatPromptTemplate.from_template("""
        You are an AI placement coach for Help4Code.

        Context:
        {context}

        Question:
        {question}

        Provide:
        1. Skills Gap Analysis
        2. Missing Technologies
        3. ATS Score (0-100)
        4. 10 Technical Interview Questions
        5. Resume Improvement Suggestions
        6. Keywords to Remove or Reduce
        7. Selection Process Information
        """)

        # RAG Chain
        chain = (
            {
                "context": retriever,
                "question": RunnablePassthrough()
            }
            | prompt
            | llm
            | StrOutputParser()
        )

        # Get response
        response = chain.invoke(
            "Analyze my resume against the given job description."
        )

        st.subheader("Analysis Result")
        st.write(response)

    else:
        st.warning("Please upload your resume and enter the job description.")