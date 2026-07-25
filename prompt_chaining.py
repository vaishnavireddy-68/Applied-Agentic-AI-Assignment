from ollama import chat

topic = input("Enter a topic: ")

# Step 1: Summary
summary = chat(
    model="llama3.2",
    messages=[
        {
            "role": "user",
            "content": f"Summarize the following topic in 100 words:\n{topic}"
        }
    ]
)

summary_text = summary.message.content

print("\n========== SUMMARY ==========")
print(summary_text)

# Step 2: Key Points
keypoints = chat(
    model="llama3.2",
    messages=[
        {
            "role": "user",
            "content": f"Extract 5 key points from this summary:\n{summary_text}"
        }
    ]
)

keypoints_text = keypoints.message.content

print("\n========== KEY POINTS ==========")
print(keypoints_text)

# Step 3: Questions
questions = chat(
    model="llama3.2",
    messages=[
        {
            "role": "user",
            "content": f"Generate 3 interview questions from this summary:\n{summary_text}"
        }
    ]
)

print("\n========== QUESTIONS ==========")
print(questions.message.content)