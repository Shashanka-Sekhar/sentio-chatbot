from chatbot import get_response
from rich.console import Console
from rich.panel import Panel

console = Console()
chat_history = []

console.print(
    Panel(
        "🤍 Hey. I'm here for you.\nYou can talk to me about anything.\n\n"
        "Type 'exit' to leave.",
        title="Sentio",
        style="cyan"
    )
)

while True:
    user_input = console.input("\n[bold cyan]You:[/bold cyan] ")

    if user_input.lower() == "exit":
        console.print(
            Panel("Take care of yourself. I'm always here 🤍", style="green")
        )
        break

    chat_history.append({"role": "user", "content": user_input})

    reply = get_response(user_input, chat_history)
    chat_history.append({"role": "assistant", "content": reply})

    console.print(
        Panel(reply, title="Friend", style="magenta")
    )
