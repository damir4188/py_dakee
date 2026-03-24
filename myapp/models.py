from django.db import models

class Dake(models.Model):
    name= models.CharField(max_length=50)
    surname = models.CharField(max_length=50)
    age = models.IntegerField()
    phone_num = models.CharField(max_length=15)

    def __str__(self):
        return self.name + ' ' + self.surname
    class Meta:
        verbose_name = 'Student'
        verbose_name_plural = 'Sudentler'
class Fotolar(models.Model):
    brand = models.CharField(max_length=50)
    model = models.CharField(max_length=50)
    price = models.IntegerField()
    photo = models.ImageField(upload_to='fotolar/')
    description = models.TextField()
    def __str__(self):
        return self.model
    class Meta:
        verbose_name = 'Telefon'
        verbose_name_plural = 'Telefonlar'