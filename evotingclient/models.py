from django.db import models
from django.utils import timezone

# Create your models here.

class States(models.Model):
    sname=models.CharField(max_length=40)

class Users(models.Model):
    adhar_card=models.CharField(max_length=20,null=True,blank=True)
    password=models.CharField(max_length=200)
    key=models.CharField(max_length=50,null=True,blank=True)
    sid_id=models.ForeignKey(States,on_delete=models.CASCADE)
    created_at=models.DateField(auto_now=True)

class UserImages(models.Model):
    user=models.ForeignKey(Users, on_delete=models.CASCADE)
    face_image=models.ImageField(upload_to="user_faces/")

    def __str__(self):
        return self.user.adhar_card

class Announcement(models.Model):
    title=models.CharField(max_length=20)
    description=models.CharField(max_length=100)
    created_at=models.DateField(auto_now=True)
    sid=models.ForeignKey(States,on_delete=models.CASCADE,null=True,blank=True)

class Parties(models.Model):
    pname=models.CharField(max_length=30)
    short_form=models.CharField(max_length=3)
    pphoto=models.ImageField(upload_to="static/images/",blank=True,null=True)

class Candidates(models.Model):
    cname=models.CharField(max_length=30)
    cphoto=models.ImageField(upload_to="static/images/")
    description=models.TextField()
    pid=models.ForeignKey(Parties,on_delete=models.CASCADE)

class Election(models.Model):
    pid=models.ForeignKey(Parties,on_delete=models.CASCADE)
    sid=models.ForeignKey(States,on_delete=models.CASCADE)
    vid=models.TextField(blank=True,null=True)
    vote_count=models.IntegerField(default=0)
    start_date=models.DateTimeField()
    end_date=models.DateTimeField()