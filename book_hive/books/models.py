from django.db import models

import uuid

from rest_framework import serializers

from django.core.validators import MinValueValidator,MaxValueValidator

# Create your models here.

class Baseclass(models.Model):

    uuid = models.UUIDField(unique=True,default=uuid.uuid4)

    active_status = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    update_at = models.DateTimeField(auto_now=True)

    class Meta:

        abstract = True

class BookType(Baseclass):

    name = models.CharField(max_length=20)

    class Meta:

        verbose_name = 'BookType'

        verbose_name_plural = 'BookType'

    def __str__(self):
        
        return self.name
    
class Author(Baseclass):

    name = models.CharField(max_length=50)

    dob = models.DateField()

    class Meta:

        verbose_name = 'Authors'

        verbose_name_plural = 'Authors'

    def __str__(self):

        return self.name

class Book(Baseclass):

    title = models.CharField(max_length=50)

    photo = models.ImageField(upload_to='books/images')

    type = models.ForeignKey('BookType',on_delete=models.CASCADE)

    no_of_pages = models.IntegerField()

    published_year = models.IntegerField(validators=[MinValueValidator(1700),MaxValueValidator(2100)])

    author = models.ForeignKey('Author',on_delete=models.CASCADE)

    price = models.FloatField()

    class Meta:

        verbose_name = 'Books'

        verbose_name_plural = 'Books'

    def __str__(self):

        return self.title