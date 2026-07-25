import PyPDF2
from ollama import chat

# Load PDF
pdf_path = "notes.pdf"

try:
    with open(pdf_path, "rb") as file:
        reader = PyPDF2.PdfReader(file)

        document_text = ""

        for page in reader.pages:
            text = page.extract_text()
            if text:
                document_text += text

except FileNotFoundError:
    print("Error: notes.pdf file not found.")
    exit()

# User Question
question = input("Ask a question from the PDF: ")

# Prompt
prompt = f"""
You are a helpful AI assistant.

Answer the user's question ONLY using the information from the document below.

DOCUMENT:
{document_text}

QUESTION:
{question}

If the answer is not available in the document, reply:
'The answer is not available in the document.'
"""

# Send to Ollama
response = chat(
    model="llama3.2",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ]
)

print("\n========== ANSWER ==========\n")
print(response.message.content)