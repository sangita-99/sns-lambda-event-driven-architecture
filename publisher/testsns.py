import boto3
import json

# Create SNS client with direct credentials
sns = boto3.client(
    "sns",
    aws_access_key_id="AKIAVMY3FQLCWARSHKUV",
    aws_secret_access_key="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",
    region_name="us-east-2"
)

TOPIC_ARN = "arn:aws:sns:us-east-2:371034784453:takeo"

def publish_message():
    message = {
        "event": "ETL_JOB",
        "status": "SUCCESS",
        "job_name": "sales-etl-job"
    }

    response = sns.publish(
        TopicArn=TOPIC_ARN,
        Subject="ETL Job Notification",
        Message=json.dumps(message)
    )

    print("Message published!")
    print("Message ID:", response["MessageId"])

publish_message()