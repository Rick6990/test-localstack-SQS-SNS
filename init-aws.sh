#!/bin/bash

TOPIC_ARN=$(awslocal sns create-topic --name email-topic --query 'TopicArn' --output text)
echo "Topic: $TOPIC_ARN"

QUEUE_URL=$(awslocal sqs create-queue --queue-name email-queue --query 'QueueUrl' --output text)
echo "Queue: $QUEUE_URL"

QUEUE_ARN=$(awslocal sqs get-queue-attributes --queue-url $QUEUE_URL --attribute-names QueueArn --query 'Attributes.QueueArn' --output text)

awslocal sqs set-queue-attributes --queue-url $QUEUE_URL --attributes '{
  "Policy": "{\"Statement\":[{\"Effect\":\"Allow\",\"Principal\":\"*\",\"Action\":\"sqs:SendMessage\",\"Resource\":\"'$QUEUE_ARN'\"}]}"
}'

awslocal sns subscribe --topic-arn $TOPIC_ARN --protocol sqs --notification-endpoint $QUEUE_ARN

echo "Setup completato!"