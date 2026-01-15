import json
import datetime

def lambda_handler(event, context):
    record = event['Records'][0]
    s3 = record['s3']

    file_name = s3['object']['key']
    file_size = s3['object']['size']

    metadata = {
        "file_name": file_name,
        "file_size_bytes": file_size,
        "file_type": "unknown",
        "uploaded_at": datetime.datetime.utcnow().isoformat()
    }

    print("File metadata:", json.dumps(metadata))

    return {
        "statusCode": 200,
        "body": json.dumps("Metadata captured successfully")
    }
