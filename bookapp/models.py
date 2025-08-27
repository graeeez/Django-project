from django.db import models

# Create your models here.
class BookRecord(models.Model):
    title = models.CharField(max_length=100) 
    author = models.CharField(max_length=100) 
    isbn = models.CharField(max_length=13)
    published_date = models.DateField()
    genre = models.CharField(max_length=20)
    date_added = models.DateField()

    def __str__(self):
        return self.title