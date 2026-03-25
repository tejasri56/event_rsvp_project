# your_app/tasks.py
from celery import shared_task
from django.core.mail import send_mail

@shared_task
def send_reminder_email(recipient_email, subject, message):
    send_mail(
        subject,
        message,
        'from@example.com',
        [recipient_email],
        fail_silently=False,
    )
