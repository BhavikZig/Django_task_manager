from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Record(models.Model):
	created_at = models.DateTimeField(auto_now_add=True)
	first_name = models.CharField(max_length=50)
	last_name =  models.CharField(max_length=50)
	email =  models.CharField(max_length=100)
	phone = models.CharField(max_length=15)
	address =  models.CharField(max_length=100)
	city =  models.CharField(max_length=50)
	state =  models.CharField(max_length=50)
	zipcode =  models.CharField(max_length=20)
	created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)

	def __str__(self):
		return(f"{self.first_name} {self.last_name}")
	
class Task(models.Model):
    title = models.CharField(max_length=100, blank=False)
    description = models.TextField()
    due_date = models.DateField()
    
    PRIORITY_CHOICES = [('low', 'Low'), ('medium', 'Medium'), ('high', 'High')]
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='low')
    
    STATUS_CHOICES = [('pending', 'Pending'), ('completed', 'Completed')]
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    
    # is_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, null=True)

    def __str__(self):
        return self.title