import dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain.agents import create_agent


def get_weather(city: str) -> dict:
    '''
    Get weather for a city

    Parameters:
    city (str): Name of the city

    Returns:
    dict: Weather data
    '''
    return {"city": city, "temperature": "25°C", "condition": "Sunny"}


dotenv.load_dotenv()


class Agent:
    def __init__(self):
        self.llm = ChatGroq(
            model="openai/gpt-oss-20b",
            temperature=0.5,
        )

        self.messages = [
            SystemMessage(
                "Give short answers, use the provided tools whenever needed.")
        ]

        self.tools = [get_weather]

        self.agent = create_agent(
            model=self.llm,
            tools=self.tools,
        )

    def chat_loop(self):
        while True:
            user_input = input(
                "Ask something: (type 'q' to quit):\n").strip().lower()

            if user_input in ["q", "quit", "exit"]:
                print("Good Bye!")
                break

            self.messages.append(
                HumanMessage(content=user_input)
            )

            response = self.agent.invoke({"messages": self.messages})

            self.messages.append(
                AIMessage(content=response['messages'][-1].content)
            )

            print(response['messages'][-1].content)


def main():
    agent = Agent()
    agent.chat_loop()


if __name__ == "__main__":
    main()
