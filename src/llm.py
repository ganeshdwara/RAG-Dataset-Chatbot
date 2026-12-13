
import os
from dotenv import load_dotenv
from groq import Groq

# Load API key
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")

# Connect to Groq
client = Groq(api_key=api_key)


def generate_answer(question, context):

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",

        messages=[
            {
                "role": "system",
                "content": """
                You are a college FAQ chatbot.
                Answer using ONLY the provided context.
                Do not use general knowledge.
                Do not invent information.
                If the answer is unavailable, say:
                I could not find this information in the provided dataset.
                """
            },
            {
                "role": "user",
                "content": f"""
                Context:
                {context}

                Question:
                {question}
                """
            }
        ],

        temperature=0.2,
        max_completion_tokens=300
    )

    return response.choices[0].message.content


# Test the LLM
if __name__ == "__main__":

    question = "How can I apply for admission?"

    context = """
    Students can apply through the college admission
    portal by completing the application form and
    uploading the required documents.
    """

    answer = generate_answer(question, context)

    print("\nUser Question:", question)
    print("\nLLM Answer:", answer)
