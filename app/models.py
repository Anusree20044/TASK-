from django.db import models

# Create your models here.

class User(models.Model):

    name = models.CharField(max_length= 25)

    def __str__(self):

        return self.name

class Task(models.Model):

    title = models.CharField(max_length=50)

    description = models.TextField()

    user = models.ForeignKey(User,on_delete=models.CASCADE)

    due_date = models.DateField()

    status = models.CharField(max_length=36)

    def __str__(self):

        return self.name

    