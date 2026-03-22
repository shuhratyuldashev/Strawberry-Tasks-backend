from django.db import models

class Task(models.Model):
    id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=200)
    user = models.ForeignKey('api.User', on_delete=models.CASCADE)
    status = models.CharField(
        max_length=20, 
        choices=[('todo', 'Todo'), ('in-progress', 'In Progress'), ('done', 'Done')],
        default='todo'
    )
    priority = models.CharField(
        max_length=10, 
        choices=[('high', 'High'), ('medium', 'Medium'), ('low', 'Low')],
        default='medium'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    