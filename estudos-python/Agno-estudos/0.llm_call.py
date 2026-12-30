from agno.models.groq import Groq
from agno.models.message import Message

from dotenv import load_dotenv
load_dotenv()


model = Groq(id="llama-3.3-70b-versatile")

user_message = Message(
    role="user",
    content=[{"type": "text", "text": "Write a poem about the sea in Portuguese."}]
    )
assistant_message = Message(
    role="assistant", 
    content=""
    ) 

response = model.invoke( 
	messages=[user_message], 
	assistant_message=assistant_message ) 
print(response.content)