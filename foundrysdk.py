from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

conn_str = "eastus2.api.azureml.ms;4a2adcd4-18a2-4807-a19c-a25e1895956a;rg-souvikbhanja29-0325_ai;souvikbhanja29-4717"

project = AIProjectClient.from_connection_string(
    conn_str=conn_str,
    credential=DefaultAzureCredential()
)

chat_client = project.inference.get_chat_completions_client()

response = chat_client.complete(
    model="DeepSeek-R1",
    messages=[
        {"role": "user", "content": "Hello from Azure AI Foundry"}
    ]
)

print(response.choices[0].message.content)