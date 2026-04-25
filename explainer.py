"""
This agent will help to explan the docker container status
on the system. It will act as Docker expert to help you in your
docker related activites

"""
#Import package to talk to Ollama api's

import ollama

#provide the system prompt so model will be aware about its role
SYSTEM_PROMPT=""" You are docker expert and you will help to get docker details and explain as below:
1. What is the issue (Explain)
2. What is the root cause of issue (reason)
3. What is the resolution steps (Solution)
Provide summary and give point to point answer and don't over explain.
Ensure you are not performing any updates or deletion activities"""

#take the input from user of docker question

print(f"\nEnter your docker error here(Press Enter twice to exit):\n")

lines = []

while True:
    line = input()
    if line == "":
        break
    lines.append(line)

error = "\n".join(lines)

print("\nThinking....\n")

response = ollama.chat(
    model="gemma4",
    messages=[
        {'role': 'system', 'content': SYSTEM_PROMPT},
        {'role': 'user', 'content': error },
    ],
    options={"temperature": 0.3}

)

print(response["message"])

