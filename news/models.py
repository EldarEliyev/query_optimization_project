from django.db import models


class Author(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name 
    

class Article(models.Model):
    title = models.CharField(max_length=200)
    author = models.ForeignKey(Author, on_delete=models.CASCADE,  related_name='articles')
    content = models.TextField()

    def __str__(self):
        return self.title 
    

class Category(models.Model):
    name = models.CharField(max_length=50)
    articles = models.ManyToManyField(Article, related_name="categories")

    def __str__(self):
        return self.name 
    

    