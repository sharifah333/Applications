from django.db import models
from django.conf import settings
from django.contrib.auth.models import AbstractUser
# Create your models here.
# 'subject','description ','priority',' status',' assigned_to','created_by','created_at'
class CustomUser(AbstractUser):
    phone = models.CharField(max_length=15,null=True,blank=True)
    
    ROLE_CHOICES = [
        ('admin', 'Admin'),
        ('user', 'User'),
        ('support','Support')
    ]
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)


class Ticket(models.Model):
    STATUS_CHOICE=[
        ('open','Open'),
        ('pending','Pending'),
        ('closed','Closed')
    ]

    PRIORITY_CHOICES=[
        ('low','Low'),
        ('medium','Medium'),
        ('high','High'),
    ]

    subject = models.CharField(max_length=225)
    description = models.TextField()
    status =models.CharField(max_length=10,choices=STATUS_CHOICE,default='Open')
    priority = models.CharField(max_length=10,choices=PRIORITY_CHOICES,default='high')

    created_by = models.ForeignKey(
    settings.AUTH_USER_MODEL,
    related_name='created_tickets',
    on_delete=models.CASCADE
    )

    assigned_to = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        related_name='assigned_tickets',
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    escalated_to = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        related_name='escalated_tickets',
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    closed_at = models.DateTimeField(null=True, blank=True)

    

