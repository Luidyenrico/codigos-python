import requests
import json
from pprint import pprint


AGENT_ID = "agente_pdf"
ENDPOINT = f"http://localhost:7777/agents/{AGENT_ID}/runs"


def get_response_stream(message: str):
    response = requests.post(
        url=ENDPOINT,
        data={
            "message": message,
            "stream": True
        },
        stream=True
        )
    for line in response.iter_lines():
        if line:
            # Parse Server-Sent Events
            if line.startswith(b"data: "):
                data = line[6:]
                try:
                    event = json.loads(data)
                    yield event
                except json.JSONDecodeError:
                    continue

"""
RunStarted
ToolCallStarted
ToolCallCompleted
ModelRequestStarted
RunContent
ModelRequestCompleted
RunContentCompleted
MemoryUpdateStarted
MemoryUpdateCompleted
"""



def print_streaming_response(message: str):
    for event in get_response_stream(message):
        event_type = event.get("event", "")

        if event_type == "RunStarted":
            print("Execução iniciada...")
            print("-"*50)
        elif event_type == "RunContent":
            content = event.get("content", "")
            if content:
                print(content, end="", flush=True)

    
        elif event_type == "ModelRequestStarted":
            print("Solicitação ao modelo iniciada...")
        elif event_type == "ModelRequestCompleted":
            print("Solicitação ao modelo concluída.")
        elif event_type == "ToolCallStarted":
            tool = event.get("tool", {})
            tool_name = tool.get("tool_name", "Unknown")
            tool_args = tool.get("tool_args", {})
            print(f"TOOL INICIADA: {tool_name}")
            print(f"ARGUMENTOS: {json.dumps(tool_args, indent=2)}")
        elif event_type == "ToolCallCompleted":
            tool_name = event.get("tool", {}).get("tool_name")
            print(f"TOOL CONCLUÍDA: {tool_name}")
            print("-"*50)
        elif event_type == "RunCompleted":
            print("\nExecução concluída.")
            print("-"*50)


if __name__ == "__main__":
    message = input("Digite aqui: ")
    print_streaming_response(message)

    while True:    
        message = input("Digite aqui: ")
        print_streaming_response(message)