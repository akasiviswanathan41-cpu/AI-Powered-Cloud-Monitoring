import boto3
import json
import os

bedrock = boto3.client(
    "bedrock-runtime",
    region_name="ap-south-1"
)

MODEL_ID = os.getenv("BEDROCK_MODEL_ID")

def analyze_metrics(cpu, memory, disk):

    prompt = f"""
    You are an AWS Cloud Monitoring Assistant.

    Analyze these EC2 metrics:

    CPU Usage: {cpu}%
    Memory Usage: {memory}%
    Disk Usage: {disk}%

    Identify infrastructure risks.
    Classify server status as Healthy, Warning, or Critical.
    Recommend troubleshooting actions.
    Suggest preventive measures.
    """

    response = bedrock.invoke_model(
        modelId=MODEL_ID,
        contentType="application/json",
        accept="application/json",
        body=json.dumps({
            "anthropic_version": "bedrock-2023-05-31",
            "max_tokens": 500,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        })
    )

    result = json.loads(response["body"].read())

    return result["content"][0]["text"]
