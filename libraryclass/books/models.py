from django.db import models

# Create your models here.
class Books(models.Model):
    title=models.CharField(max_length=20)
    author=models.CharField(max_length=20)
    price=models.IntegerField()
    pages=models.IntegerField()
    language=models.CharField(max_length=20)
    image=models.ImageField(upload_to='employee')
