from agno.models.groq import Groq
from agno.models.message import Message
from dotenv import load_dotenv

load_dotenv()


model = Groq(id="llama-3.3-70b-versatile")
 

user_message = Message(role="user", content="Olá, meu nome é Isabelle.")

assistant_message = Message(role="assistant", content="")

response = model.invoke(
    messages=[user_message],
    assistant_message=assistant_message)
print(response.content)