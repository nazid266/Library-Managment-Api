from rest_framework import serializers
from .models import Book,Auther,Category,Member,Borrow
from rest_framework.response import Response


class AutherSerializer(serializers.ModelSerializer):
    class Meta:
        model=Auther
        fields=['id','name','biography']
        
class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model=Category
        fields=['id','name','description']

class BookSerializer(serializers.ModelSerializer):
    auther_id=serializers.IntegerField()
    category_id=serializers.IntegerField()
    class Meta:
        model=Book
        fields=['id','title','auther_id','availability_status','category_id']
        
    def save(self,**kwargs):
        auther_id=self.validated_data.pop('auther_id')
        category_id=self.validated_data.pop('category_id')
        
        book=Book.objects.create(auther_id=auther_id,category_id=category_id,**self.validated_data)
        self.instance=book
        return self.instance
    
class MemberSerializer(serializers.ModelSerializer):
    membership_date=serializers.DateTimeField(read_only=True,format="%Y-%m-%d %H:%M:%S")
    class Meta:
        model=Member
        fields=['id','name','email','membership_date']
        
   
class BorrowSerializer(serializers.ModelSerializer):
    book_id=serializers.IntegerField()
    member_id=serializers.IntegerField()
    borrow_date=serializers.DateTimeField(read_only=True,format="%Y-%m-%d %H:%M:%S")
    is_returned=serializers.BooleanField(read_only=True)
    class Meta:
        model=Borrow
        fields=['id','book_id','member_id','borrow_date','is_returned']   
        
    def create(self,validated_date):
        book_id=validated_date.pop('book_id')
        member_id=validated_date.pop('member_id')
        
        try:
            book=Book.objects.get(id=book_id)
        except Book.DoesNotExist:
            raise serializers.ValidationError({"error": "Book not found"})
        
        try:
            member=Member.objects.get(id=member_id)
        except Member.DoesNotExist:
            raise serializers.ValidationError({"error": "Member not found"})
        
        if Borrow.objects.filter(book_id=book_id,is_returned=False).exists():
            raise serializers.ValidationError({"error": "This book is already borrowed"})
        
        borrow=Borrow.objects.create(book=book,member=member,**validated_date)
        
        book.availability_status=False
        book.save()
        
        return borrow
        

class ReturnSerializer(serializers.ModelSerializer):
    is_returned=serializers.BooleanField(read_only=True)
    return_date=serializers.DateTimeField(read_only=True,format="%Y-%m-%d %H:%M:%S")
    book_id=serializers.IntegerField()
    member_id=serializers.IntegerField()
    class Meta:
        model=Borrow
        fields=['id','book_id','member_id','return_date','is_returned']
        
    def create(self, validated_data):
        book_id=validated_data.get('book_id')
        member_id=validated_data.get('member_id')
        
        try:
            book=Book.objects.get(id=book_id)
        except Book.DoesNotExist:
            raise serializers.ValidationError({"error": "Book id is not valid"})
        
        try:
            member=Member.objects.get(id=member_id)
        except Member.DoesNotExist:
            raise serializers.ValidationError({"error": "Member id is not valid"})
        
        try:
            borrow=Borrow.objects.get(book_id=book_id,member_id=member_id,is_returned=False)
        except Borrow.DoesNotExist:
            raise serializers.ValidationError({"error": "Book is not borrowed"})
        
        borrow.is_returned=True
        borrow.return_date=serializers.timezone.now()
        borrow.save()
        
        book.availability_status=True
        book.save()
        
        return borrow        
        
    