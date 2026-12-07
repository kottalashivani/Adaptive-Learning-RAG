
import json
from langchain_ollama import ChatOllama
from rag.vector_store import get_vector_store


class QuizGenerator:

    def __init__(self):
        self.vector_store = get_vector_store()

        self.llm = ChatOllama(
            model="qwen2.5:1.5b",
            temperature=0.2
        )

    def generate_quiz(
        self,
        topic,
        student_level="Beginner",
        num_questions=5
    ):
        documents = self.vector_store.similarity_search(
            topic,
            k=5
        )

        if not documents:
            return []

        context = "\n\n".join(
            doc.page_content for doc in documents
        )

        prompt = f"""
Create {num_questions} multiple-choice questions.

Topic: {topic}
Student level: {student_level}

Use only this textbook content:
{context}

Return ONLY valid JSON in this exact format:
{{
  "questions": [
    {{
      "question": "Question text",
      "options": {{
        "A": "Option one",
        "B": "Option two",
        "C": "Option three",
        "D": "Option four"
      }},
      "correct_answer": "A",
      "explanation": "Short explanation"
    }}
  ]
}}

Do not include markdown or text outside JSON.
"""

        response = self.llm.invoke(prompt)

        try:
            content = response.content.strip()
            content = content.replace("```json", "")
            content = content.replace("```", "").strip()

            start = content.find("{")
            end = content.rfind("}") + 1

            if start == -1 or end == 0:
                return []

            result = json.loads(content[start:end])
            return result.get("questions", [])

        except (json.JSONDecodeError, KeyError, TypeError):
            return []


def get_quiz_generator():
    return QuizGenerator()
