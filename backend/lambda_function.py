import json
import boto3
import os

MODEL_ID = os.environ.get(
    "MODEL_ID",
    "arn:aws:bedrock:ap-south-1:265932703928:inference-profile/apac.amazon.nova-micro-v1:0"
)

def lambda_handler(event, context):
    try:
        # Parse incoming request body
        body = json.loads(event.get("body", "{}"))
        message = body.get("message", "")

        if not message:
            return {
                "statusCode": 400,
                "body": json.dumps({"error": "No message provided"})
            }

        # Create Bedrock client
        client = boto3.client("bedrock-runtime", region_name="ap-south-1")

        messages = [
            {
                "role": "user",
                "content": [{"text": message}]
            }
        ]

        # Call the Amazon Bedrock model
        response = client.invoke_model(
            modelId=MODEL_ID,
            body=json.dumps({"messages": messages}),
            contentType="application/json",
            accept="application/json"
        )

        # Parse model response
        response_body = json.loads(response["body"].read().decode())
        # ai_reply = response_body.get("messages", [])[0]["content"][0]["text"]

        ai_reply = None

        # Nova usually responds like: {"output": {"message": {"content": [{"text": "..."}]}}}
        if "output" in response_body and "message" in response_body["output"]:
            content = response_body["output"]["message"].get("content", [])
            if content and "text" in content[0]:
                ai_reply = content[0]["text"]

        # Or sometimes directly under messages
        elif "messages" in response_body:
            msgs = response_body["messages"]
            if msgs and "content" in msgs[0] and msgs[0]["content"]:
                ai_reply = msgs[0]["content"][0].get("text", None)

        if not ai_reply:
            ai_reply = "Sorry, I couldn't understand the response from the AI model."


        return {
            "statusCode": 200,
            "headers": {
                "Content-Type": "application/json",
                "Access-Control-Allow-Origin": "*"
            },
            "body": json.dumps({"reply": ai_reply})
        }

    except Exception as e:
        print(e)
        return {
            "statusCode": 500,
            "body": json.dumps({"error": "Failed to process request"})
        }
