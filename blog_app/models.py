from django.db import models
from django.contrib.auth.models import AbstractUser

class BlogUserModel(AbstractUser):
    ROLE=[
        ('Author','Author'),
        ('Viewer','Viewer'),
    ]
    role=models.CharField(choices=ROLE, max_length=200,null=True)
    profile_image=models.ImageField(upload_to='profile_images',null=True,blank=True)

class CategoryModel(models.Model):
    name=models.CharField(max_length=200,null=True)
    def __str__(self):
        return f'{self.name}'
    
class PostModel(models.Model):
    title=models.CharField(max_length=200,null=True)
    banner_image=models.ImageField(upload_to='post_images',null=True)
    content=models.TextField(null=True)
    category=models.ForeignKey(CategoryModel, on_delete=models.CASCADE,related_name='category_Post',null=True)
    published_date=models.DateField(auto_now_add=True,null=True)
    author=models.ForeignKey(BlogUserModel, on_delete=models.CASCADE,related_name='author_Post',null=True)
    def __str__(self):
        return f'{self.title}'
    
class CommentModel(models.Model):
    post=models.ForeignKey(PostModel, on_delete=models.CASCADE,related_name='post_Comment',null=True)
    author=models.ForeignKey(BlogUserModel, on_delete=models.CASCADE,related_name='author_Comment',null=True)
    Comment=models.TextField(null=True)
    created_at=models.DateField(auto_now_add=True,null=True)
    def __str__(self):
        return f'{self.Comment}'
