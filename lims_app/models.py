from django.db import models

# Create your models here.
class reader(models.Model):
    def __str__(self):
        return self.reader_name
    reference_id=models.CharField(max_length=200)
    reader_name=models.CharField(max_length=200)
    reader_contact=models.CharField(max_length=200)
    reader_address=models.TextField()
    active=models.BooleanField(default=True)
#book model
'''class addbooks(models.Model):
    def __str__(self):
        return self.reference_title
    reference_title=models.CharField(max_length=200)
    addbooks_description=models.CharField(max_length=200)
    addbooks_addremove=models.CharField(max_length=200)
    active=models.BooleanField(default=True)'''
class addbooks(models.Model):
    reference_title = models.CharField(max_length=200)
    addbooks_description = models.CharField(max_length=200)
    addbooks_addremove = models.CharField(max_length=200)
    active = models.BooleanField(default=True)

    def __str__(self):
        return self.reference_title

class backbooks(models.Model):
    def __str__(self):
        return self.reader_name
    reference_id=models.CharField(max_length=200)
    reader_name=models.CharField(max_length=200)
    reader_contact=models.CharField(max_length=200)
    reader_return=models.CharField(max_length=200)
    active=models.BooleanField(default=True)
   



