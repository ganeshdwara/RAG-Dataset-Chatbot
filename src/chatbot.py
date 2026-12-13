
from src.retriever import retrieve_documents
from src.llm import generate_answer

FALLBACK = (
    "I could not find this information "
    "in the provided dataset."
)


def get_chatbot_response(question):

    # Retrieve relevant documents
    relevant_documents = retrieve_documents(question)

    # Check whether relevant documents exist
    if not relevant_documents:
        return FALLBACK, []

    # Prepare context for the LLM
    context = "\n\n".join(
        item["text"] for item in relevant_documents
    )

    # Generate answer using Groq
    answer = generate_answer(question, context)

    return answer, relevant_documents
