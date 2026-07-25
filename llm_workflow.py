from ollama import chat

question = input("Ask anything: ")

response = chat(
    model="llama3.2",
    messages=[
        {
            "role": "user",
            "content": question
        }
    ]
)

print("\nResponse:\n")
print(response.message.content)