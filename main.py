from src.loader import load_idols
from src.query_wrapper import QueryWrapper
from src.memory_manager import MemoryManager

def main():
    idols = load_idols()
    memory = MemoryManager()
    q = QueryWrapper(memory=memory)

    name = input("请输入你想要聊天的对象：")

    idol = idols[name]
    memory.load(name)

    print(f"Chatting with {name}")

    while True:
        user_input = input("You: ")
        if user_input.lower() in {"quit", "exit"}:
            break
        reply = q.send(idol, user_input)
        print(f"{name}: {reply}")

if __name__ == "__main__":
    main()
