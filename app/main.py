from app.agent.agent_loop import run_agent

def main():
    print("Agentic Assistant Started. Type 'exit' to quit.")

    while True:
        user_input = input(">> ")

        if user_input.lower() == "exit":
            print("Exiting...")
            break

        result = run_agent(user_input)
        print(result)

if __name__ == "__main__":
    main()
