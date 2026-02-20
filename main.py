import pandas as pd
from agent import DataAgent

path = input("Enter dataset path: ").strip()

df = pd.read_csv(path)

agent = DataAgent(df)

print("\nAgent Ready. Ask questions about dataset.")
print("Type 'exit' to stop.\n")

while True:
    q = input("You: ")

    if q.lower() == "exit":
        break

    answer = agent.run(q)
    print("\nAgent:\n", answer, "\n")