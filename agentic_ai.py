from ollama import chat

task = input("Enter your task: ")

# Step 1: Create a plan
plan = chat(
    model="llama3.2",
    messages=[
        {
            "role": "user",
            "content": f"Create a step-by-step plan for this task:\n{task}"
        }
    ]
)

plan_text = plan.message.content

print("\n========== PLAN ==========")
print(plan_text)

# Step 2: Execute the plan
result = chat(
    model="llama3.2",
    messages=[
        {
            "role": "user",
            "content": f"Execute this plan and provide the final answer:\n{plan_text}"
        }
    ]
)

print("\n========== FINAL OUTPUT ==========")
print(result.message.content)