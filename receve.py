import boto3
import json

sqs = boto3.client('sqs', endpoint_url='http://localhost:4566',
                   region_name='us-east-1',
                   aws_access_key_id='test', aws_secret_access_key='test')

queue_url = 'http://localhost:4566/000000000000/email-queue'

# Leggi messaggi
while True:
    response = sqs.receive_message(QueueUrl=queue_url, WaitTimeSeconds=10)
    
    if 'Messages' in response:
        for msg in response['Messages']:
            # Estrai il contenuto (SNS aggiunge un wrapper)
            body = json.loads(msg['Body'])
            email_data = json.loads(body['Message'])
            
            print(f"\n📧 Email ricevuta:")
            print(f"   A: {email_data['email']}")
            print(f"   Oggetto: {email_data['subject']}")
            print(f"   Testo: {email_data['body']}")
            
            # Elimina dalla coda
            sqs.delete_message(QueueUrl=queue_url, 
                             ReceiptHandle=msg['ReceiptHandle'])
            print(" Elaborata\n")
