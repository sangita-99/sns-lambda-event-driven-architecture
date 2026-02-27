**Overview**



In this project, I implemented an event-driven architecture using Amazon SNS and AWS Lambda.



The goal was to understand how AWS services communicate asynchronously. When a message is published to an SNS topic, it automatically triggers a Lambda function, which processes the message and logs the output to CloudWatch.



I later extended this project by publishing messages programmatically using Python (boto3) from VS Code.



**Architecture**



Python Script (VS Code)

→ SNS Topic (takeo)

→ Lambda Function

→ CloudWatch Logs



**What I Did**



* Created an SNS topic named takeo
* Created a Lambda function using Python runtime
* Configured SNS as a trigger for Lambda
* Attached proper IAM roles and permissions
* Published test messages from:
* AWS Console

1. Local Python script using boto3
2. Verified execution through CloudWatch logs

* Confirmed email subscription delivery



**What I Learned**

Through this project, I gained a strong understanding of how event-driven architecture works in AWS. I learned how Amazon SNS enables asynchronous communication between services and how a Lambda function can automatically respond to events without direct coupling between components. Implementing the SNS trigger helped me understand how messages are structured and passed to Lambda, and how CloudWatch logs can be used to monitor and debug executions. I also learned the importance of IAM roles and permissions, especially why using IAM users instead of root credentials is a best practice for security. Extending the project by publishing messages from a local Python script using boto3 gave me hands-on experience with integrating AWS services programmatically. Overall, this project helped me understand how scalable, loosely coupled systems are designed and monitored in real-world cloud environments.

