from anthropic import AnthropicFoundry

endpoint = "https://bradellison-0755-resource.openai.azure.com/anthropic"
deployment_name = "claude-opus-4-6"
api_key = "<your-api-key>"

client = AnthropicFoundry(
    api_key=api_key,
    base_url=endpoint
)

message = client.messages.create(
    model=deployment_name,
    messages=[
        {"role": "user", "content": "What is the capital of France?"}
    ],
    max_tokens=1024,
)

print(message.content)