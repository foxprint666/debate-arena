import gradio as gr
import requests

# Function to call Hugging Face API
def call_hugging_face_api(model_name, query):
    url = f"https://api-inference.huggingface.co/models/{model_name}"
    headers = {"Authorization": f"Bearer YOUR_HUGGING_FACE_API_TOKEN"}
    response = requests.post(url, headers=headers, json={"inputs": query})
    return response.json()

# Debate logic
class DebateAgent:
    def __init__(self, name, model_name):
        self.name = name
        self.model_name = model_name

    def debate(self, query):
        return call_hugging_face_api(self.model_name, query)

# Initialize agents
agent1 = DebateAgent("Agent 1", "gpt-2")
agent2 = DebateAgent("Agent 2", "gpt-2")

# Gradio Interface
def debate_system(query):
    response1 = agent1.debate(query)
    response2 = agent2.debate(query)
    return response1, response2

iface = gr.Interface(fn=debate_system,
                     inputs=gr.inputs.Textbox(lines=2, placeholder="Enter your debate topic here..."),
                     outputs=["text", "text"],
                     title="Multi-Agent Debate System",
                     description="A debate system using Gradio and Hugging Face Inference API.")

# Launch the app
iface.launch()