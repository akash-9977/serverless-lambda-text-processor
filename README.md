# Serverless Text Processor using AWS Lambda

## Project Overview

This project is a simple serverless text-processing API built using **AWS Lambda**, **Amazon API Gateway**, and **Python**.

The Lambda function accepts text input through an API request, processes the text, and returns a JSON response with useful details such as uppercase text, reversed text, character count, and word count.

## Technologies Used

- AWS Lambda
- Amazon API Gateway
- Python
- JSON

## Project Structure

```text
serverless-lambda-text-processor/
|
|-- README.md
|-- lambda_function.py
|-- test_event.json
```

## Features

- Accepts text input from an API request
- Cleans extra spaces from the text
- Converts text to uppercase
- Reverses the text
- Counts total characters
- Counts total words
- Returns structured JSON response

## How the Project Works

1. The user sends text input through an API request.
2. API Gateway receives the request.
3. API Gateway triggers the AWS Lambda function.
4. Lambda processes the input text.
5. Lambda returns the processed result as a JSON response.

## Lambda Configuration

Use the following settings while creating the AWS Lambda function:

```text
Runtime: Python 3.12
Handler: lambda_function.lambda_handler
```

## Lambda Test Event

Use this test event inside AWS Lambda:

```json
{
  "body": "{\"text\":\"Hello from my first serverless AWS Lambda function\"}"
}
```

## Sample API Request

Send a `POST` request to the API Gateway endpoint with this JSON body:

```json
{
  "text": "Serverless computing with AWS Lambda is awesome"
}
```

## Sample API Response

```json
{
  "success": true,
  "message": "Text processed successfully.",
  "result": {
    "originalText": "Serverless computing with AWS Lambda is awesome",
    "cleanedText": "Serverless computing with AWS Lambda is awesome",
    "uppercaseText": "SERVERLESS COMPUTING WITH AWS LAMBDA IS AWESOME",
    "reversedText": "emosewa si adbmaL SWA htiw gnitupmoc sselrevreS",
    "characterCount": 47,
    "wordCount": 7
  }
}
```

## Deployment Steps

1. Open AWS Lambda in the AWS Console.
2. Create a new Lambda function.
3. Select Python as the runtime.
4. Add the code from `lambda_function.py`.
5. Deploy the Lambda function.
6. Create and run a test event using `test_event.json`.
7. Add API Gateway as a trigger.
8. Create an HTTP API endpoint.
9. Test the endpoint using a POST request.

## What I Learned

- How to create an AWS Lambda function
- How to connect Lambda with API Gateway
- How to send and receive JSON data
- How serverless functions work without managing servers
- How to test a cloud-based API endpoint

## Conclusion

This project demonstrates a basic serverless API using AWS Lambda and API Gateway. It shows how input can be processed in the cloud and returned as a response without managing any backend server manually.
