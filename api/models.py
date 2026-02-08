from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Profile(models.Model):
    id = models.BigAutoField(primary_key = True)
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    nom = models.CharField(max_length=65)
    tel = models.CharField( max_length=65)
    role = models.CharField(max_length=65,default="user")

class Categories(models.model):
    id = models.AutoField(primary_key = True)
    category_name = models.CharField( max_length=50)

class Type(models.Model):
    id = models.AutoField(primary_key=True)
    type = models.CharField(max_length=35)

class Product(models.model):
    id = models.AutoField(primary_key = True)
    categories = models.ForeignKey(Categories, on_delete=models.PROTECT),
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    product_name = models.CharField(max_length=128,unique=True)
    description = models.CharField(max_length=320,blank=True)
    price = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

class Movement_product(models.Model):
    id = models.BigAutoField(primary_key = True)
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    user = models.ForeignKey(User, on_delete=models.PROTECT)
    type = models.ForeignKey(Type, on_delete=models.CASCADE) #Out or In 
    date = models.DateTimeField(auto_now_add=True)

class Current_stock(models.model):
    id = models.AutoField(primary_key = True)
    product_id = models.ForeignKey( Product, on_delete=models.CASCADE)
    quantity = models.IntegerField()

# class Alert(models.Model):
#     id = models.AutoField(primary_key = True)
#     is_expired = models.BooleanField(default=False)
#     message = models.CharField( max_length=50)

