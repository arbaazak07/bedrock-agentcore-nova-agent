# Amazon Bedrock AgentCore Runtime Agent (ap-south-1)

Containerized Python AI agent deployed on Amazon Bedrock AgentCore Runtime in `ap-south-1` (Mumbai) using `bedrock-agentcore` and `boto3`, invoking `global.amazon.nova-2-lite-v1:0` via Bedrock `converse` and checking CloudWatch logs.

## Stack & Setup
- Region: `ap-south-1` (Mumbai)
- Model Inference Profile: `global.amazon.nova-2-lite-v1:0`
- Observability: Amazon CloudWatch Logs

## Commands
- `agentcore launch` — Deploy runtime
- `agentcore status` — Check `DEFAULT` endpoint status
- `agentcore invoke '{"prompt": "Hello"}'` — Invoke agent
