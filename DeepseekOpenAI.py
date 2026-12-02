from openai import OpenAI
from dotenv import load_dotenv
import os

endpoint = "https://souvikbhanja29-9632-resource.services.ai.azure.com/openai/v1"
deployment_name = "DeepSeek-V4-Flash"
load_dotenv()
api_key = os.getenv("AZURE_AI_API_KEY")
client = OpenAI(
    base_url=endpoint,
    api_key=api_key
)

# completion = client.chat.completions.create(
#     model=deployment_name,
#     messages=[
#         {
#             "role": "user",
#             "content": "What is the capital of India?",
#         }
#     ],
# )


# # Generate a response using the OpenAI-compatible client
# response = client.responses.create(
#     model=deployment_name,  # Your model deployment name
#     instructions="You are a helpful AI assistant that answers questions clearly and concisely.",
#     input="Write a creative story about AI.",
#     temperature=0.8,  # Higher temperature for more creativity
#     max_output_tokens=200  # Limit response length
# )

# print(response.output_text)


# # Get a response
# response = client.responses.create(
#              model=deployment_name,
#              instructions="You are a helpful AI assistant that answers questions and provides information.",
#              input=input_text
# )
# print(response.output_text)

# Get a response
# completion = client.chat.completions.create(
#      model=deployment_name,
#      messages=[
#          {
#              "role": "system",
#              "content": "You are a helpful AI assistant that answers questions and provides information."
#          },
#          {
#              "role": "user",
#              "content": "How are you?"
#          }

#      ]
# )
# print(completion.choices[0].message.content)

last_response_id = None

print("Chat started. Type 'quit' to exit.\n")

while True:
    input_text = input("You: ")
    if input_text.lower() in ["quit", "exit"]:
        break
        
    # Build arguments dynamically based on conversation state
    kwargs = {
        "model": deployment_name,
        "input": input_text,
        # Instructions MUST be provided on every turn if you want them to persist
        "instructions": "You are a helpful AI assistant that answers questions and provides information." 
    }
    
    if last_response_id:
        kwargs["previous_response_id"] = last_response_id

    # Create the model response
    response = client.responses.create(**kwargs)
    
    # Print the output text directly using the SDK convenience property
    print(f"\nAI: {response.output_text}\n")
    
    # Update the ID to stitch the next turn onto this response
    last_response_id = response.id