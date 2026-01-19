import boto3
import json

sns = boto3.client('sns', endpoint_url='http://localhost:4566', 
                   region_name='us-east-1',
                   aws_access_key_id='test', aws_secret_access_key='test')

response = sns.publish(
    TopicArn='arn:aws:sns:us-east-1:000000000000:email-topic',
    Message=json.dumps({
        'email': 'test@example.com',
        'subject': 'Ciao',
        'body': 'Messaggio di prova'
    })
)

print(f"Inviato: {response['MessageId']}")
