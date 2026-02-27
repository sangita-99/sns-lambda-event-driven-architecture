import boto3
import json

# Create SNS client with direct credentials
sns = boto3.client(
    "sns",
    aws_access_key_id="#youraccesskeyid",
    aws_secret_access_key="yoursecretacesskey",
    region_name="us-east-2"
)

TOPIC_ARN = "yourtopic"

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