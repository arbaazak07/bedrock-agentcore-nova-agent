import boto3
from bedrock_agentcore.runtime import BedrockAgentCoreApp

app = BedrockAgentCoreApp()
bedrock_runtime = boto3.client("bedrock-runtime", region_name="ap-south-1")
logs_client = boto3.client("logs", region_name="ap-south-1")

@app.entrypoint
def invoke(payload):
    prompt = payload.get("prompt", "Hello")
    log_groups = logs_client.describe_log_groups(limit=5).get("logGroups", [])
    log_group_names = [lg["logGroupName"] for lg in log_groups]

    response = bedrock_runtime.converse(
        modelId="global.amazon.nova-2-lite-v1:0",
        messages=[{"role": "user", "content": [{"text": prompt}]}],
    )
    reply_text = response["output"]["message"]["content"][0]["text"]
    return {
        "response": reply_text,
        "sample_log_groups": log_group_names,
    }

if __name__ == "__main__":
    app.run()
