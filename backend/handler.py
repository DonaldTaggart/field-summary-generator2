import json
import base64
import pandas as pd
from utils.process_image import extract_table_data

def lambda_handler(event, context):
    """
    AWS Lambda function to handle image upload, process it,
    and return the table as JSON.
    """

    try:
        # 1️⃣ Parse image data from POST body
        body = json.loads(event["body"])
        image_data = base64.b64decode(body["image_base64"])

        # 2️⃣ Process image → extract data → create DataFrame
        df = extract_table_data(image_data)

        # 3️⃣ Convert DataFrame to JSON (list of records)
        json_result = df.to_json(orient="records")

        # 4️⃣ Return JSON response to frontend
        return {
            "statusCode": 200,
            "headers": {
                "Access-Control-Allow-Origin": "*",
                "Content-Type": "application/json"
            },
            "body": json_result
        }

    except Exception as e:
        return {
            "statusCode": 500,
            "body": json.dumps({"error": str(e)})
        }
