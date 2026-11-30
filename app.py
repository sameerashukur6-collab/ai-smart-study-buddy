import streamlit as st
import PyPDF2
import random

st.set_page_config(page_title="AI Smart Study Buddy", page_icon="📚")
st.title("📚 AI Smart Study Buddy")
st.write("Upload your study PDF and get Summary, Quiz & Flashcards!")

uploaded_file = st.file_uploader("Upload PDF file", type="pdf")

def get_text(pdf_file):
    reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text

if uploaded_file:
    text = get_text(uploaded_file)
    st.success("PDF uploaded successfully!")
    st.write(f"Total characters: {len(text)}")

    tab1, tab2, tab3, tab4 = st.tabs(["Summary", "Quiz", "Flashcards", "Chat"])

    with tab1:
        st.subheader("📝 Summary")
        st.write(text[:3000])
        st.info("This is the main content from your PDF. Read this for quick revision.")

    with tab2:
        st.subheader("❓ Quiz")
        sentences = [s.strip() for s in text.replace("\n", " ").split(".") if len(s.strip()) > 40]
        if len(sentences) >= 3:
            for i in range(3):
                q = sentences[i]
                st.write(f"**Q{i+1}. What is the main idea of:** {q[:150]}... ?")
                st.text_input(f"Your answer {i+1}", key=f"q{i}")
        else:
            st.write("Upload a bigger PDF for quiz questions.")

    with tab3:
        st.subheader("🃏 Flashcards")
        sentences = [s.strip() for s in text.replace("\n", " ").split(".") if len(s.strip()) > 40]
        for i, s in enumerate(sentences[:5]):
            with st.expander(f"Flashcard {i+1}"):
                st.write(s[:300])

    with tab4:
        st.subheader("💬 Chat with PDF")
        question = st.text_input("Ask anything about your PDF")
        if question:
            words = question.lower().split()
            found = [s for s in text.split(".") if any(w in s.lower() for w in words if len(w) > 3)]
            if found:
                st.write(found[0][:500])
            else:
                st.write("Sorry, I could not find this in your PDF. Try other keywords.")
else:
    st.info("Please upload a PDF to start learning!")
