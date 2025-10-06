from django.db import models
from django.contrib.auth.models import User
import datetime
import os

def getFileName(request,filename):
    now_time=datetime.datetime.now().strftime("%Y%M%d%H:%M%S")
    new_filename="%s%s"%(now_time,filename)
    return os.path.join('uploads/',new_filename)

class catagory(models.Model):
    name=models.CharField(max_length=150,null=False,blank=False)
    image=models.ImageField(upload_to=getFileName,null=True,blank=True)
    description=models.TextField(max_length=500,null=False,blank=False)
    status=models.BooleanField(default=False,help_text="0-show,1-Hidden")
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
class product(models.Model):
    catagory=models.ForeignKey(catagory,on_delete=models.CASCADE)
    name=models.CharField(max_length=150,null=False,blank=False)
    vendor=models.CharField(max_length=150,null=False,blank=False)
    product_image=models.ImageField(upload_to=getFileName,null=True,blank=True)
    quantity=models.IntegerField(null=False,blank=False)
    original_price=models.FloatField(null=False,blank=False)
    selling_price=models.FloatField(null=False,blank=False)
    description=models.TextField(max_length=500,null=False,blank=False)
    status=models.BooleanField(default=False,help_text="0-show,1-Hidden")
    treanding=models.BooleanField(default=False,help_text="0-default,1-Trending")
    created_at=models.DateTimeField(auto_now_add=True)  



class Cart(models.Model):
    User = models.ForeignKey(User, on_delete=models.CASCADE)  # Capitalized to match your views
    product = models.ForeignKey('product', on_delete=models.CASCADE)  # Changed from Product to product
    product_qty = models.IntegerField(null=False, blank=False)  # Changed from Product_qty to product_qty
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.User.username} - {self.product.name} ({self.product_qty})"
    
    @property
    def total_cost(self):
        return self.product_qty * self.product.selling_price
    
    class Meta:
        # Prevent duplicate entries for same user and product
        unique_together = ['User', 'product']

class Fav(models.Model):
    User = models.ForeignKey(User, on_delete=models.CASCADE)  # Capitalized to match your views
    product = models.ForeignKey('product', on_delete=models.CASCADE)  # Changed from Product to product
    created_at = models.DateTimeField(auto_now_add=True)
            

