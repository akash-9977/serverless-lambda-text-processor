import json


def build_response(status_code, body):
    return {
        "statusCode": status_code,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*",
        },
        "body": json.dumps(body),
    }


def lambda_handler(event, context):
    try:
        body = event.get("body", {})

        if isinstance(body, str):
            body = json.loads(body or "{}")

        text = body.get("text", "")

        if not isinstance(text, str) or not text.strip():
            return build_response(
                400,
                {
                    "success": False,
                    "message": "Please send non-empty text in the request body.",
                    "example": {"text": "Hello from AWS Lambda"},
                },
            )

        cleaned_text = " ".join(text.split())
        words = cleaned_text.split()

        result = {
            "originalText": text,
            "cleanedText": cleaned_text,
            "uppercaseText": cleaned_text.upper(),
            "reversedText": cleaned_text[::-1],
            "characterCount": len(cleaned_text),
            "wordCount": len(words),
        }

        return build_response(
            200,
            {
                "success": True,
                "message": "Text processed successfully.",
                "result": result,
            },
        )

    except json.JSONDecodeError:
        return build_response(
            400,
            {
                "success": False,
                "message": "Invalid JSON. Send a body like: {\"text\":\"Hello\"}",
            },
        )
    except Exception as error:
        return build_response(
            500,
            {
                "success": False,
                "message": "Something went wrong while processing the request.",
                "error": str(error),
            },
        )
