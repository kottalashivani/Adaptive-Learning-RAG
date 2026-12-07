
from langchain_ollama import ChatOllama
from rag.vector_store import get_vector_store


class AdaptiveRAG:

    def __init__(self):
        self.vector_store = get_vector_store()

        self.llm = ChatOllama(
            model="qwen2.5:1.5b",
            temperature=0.3
        )

    def ask_question(self, question, student_level="Beginner"):

        # Retrieve relevant textbook content
        relevant_docs = self.vector_store.similarity_search(
            question,
            k=3
        )

        if not relevant_docs:
            return "No textbook content found. Please upload and process a PDF first."

        # Combine retrieved content
        context = "\n\n".join(
            doc.page_content for doc in relevant_docs
        )

        # Prepare prompt
        prompt = f"""
You are a personalized learning assistant.

Student level: {student_level}

Answer the question using the textbook context below.

If the answer is not available in the context,
clearly say that the textbook does not provide the answer.

Explain in simple language with examples when useful.

Textbook context:
{context}

Student question:
{question}

Answer:
"""

        # Generate answer using local AI
        response = self.llm.invoke(prompt)

        return response.content


def get_rag_chain():
    return AdaptiveRAG()

def get_performance_summary(student_name):

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            COUNT(*),
            AVG(percentage),
            MAX(percentage)
        FROM quiz_results
        WHERE student_name = ?
    """, (student_name,))

    result = cursor.fetchone()
    conn.close()

    return result
