# AWS File Metadata Extraction using Lambda

## 📖 Project Overview
This project demonstrates a simple AWS serverless architecture where an AWS Lambda function is triggered whenever a file is uploaded to an Amazon S3 bucket. The Lambda function extracts metadata from the uploaded file and logs it using Amazon CloudWatch.

This project is beginner-friendly and focuses on understanding AWS core services such as S3, Lambda, IAM, and CloudWatch.

---

## 🛠️ AWS Services Used
- **Amazon S3** – File storage and event triggering
- **AWS Lambda** – Serverless function to process file metadata
- **AWS IAM** – Permissions and execution role
- **Amazon CloudWatch** – Monitoring and logs

---

## ⚙️ Project Architecture
1. A file is uploaded to an S3 bucket
2. S3 triggers the Lambda function
3. Lambda reads file metadata
4. Metadata is logged in CloudWatch

---

## 🧠 What Metadata is Captured?
- File name
- File size (bytes)
- File type
- Upload timestamp

---

## 🧾 Lambda Function Code

```python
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
