from agent import Agent
from prompts import SYSTEM_PROMPT


def main():
    agent = Agent(model="gemma3:4b", system_prompt=SYSTEM_PROMPT)

    print("Agent ReAct local — tapez 'exit' ou 'quit' pour quitter.\n")

    while True:
        user_input = input("> ")
        if user_input.lower() in {"exit", "quit"}:
            break
        if not user_input.strip():
            continue

        response = agent.run(user_input)
        print(f"\n{response}\n")


if __name__ == "__main__":
    main()
