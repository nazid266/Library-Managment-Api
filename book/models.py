from django.db import models



# Create your models here.



class Auther(models.Model):
    name=models.CharField(max_length=20)
    biography=models.TextField()
    
    def __str__(self):
        return self.name
    


class Category(models.Model):
    name=models.CharField(max_length=20)
    description=models.TextField()
    
    def __str__(self):
        return self.name
   

 

class Book(models.Model):
    title=models.CharField(max_length=20)
    auther=models.ForeignKey(Auther, on_delete=models.CASCADE,related_name='auther')
    isbn=models.CharField(max_length=20)
    category=models.ForeignKey(Category,on_delete=models.CASCADE,related_name='category')
    availability_status=models.BooleanField(default=True)
    
    def __str__(self):
        return self.title
    
    
    
    
class Member(models.Model):
    name=models.CharField(max_length=20)
    email=models.EmailField(unique=True)
    membership_date=models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name
    


    
class Borrow(models.Model):
    book=models.ForeignKey(Book,on_delete=models.CASCADE,related_name='book')
    member=models.ForeignKey(Member,on_delete=models.CASCADE,related_name='member')
    borrow_date=models.DateTimeField(auto_now_add=True)
    return_date=models.DateTimeField(null=True,blank=True)
    is_returned=models.BooleanField(default=False)