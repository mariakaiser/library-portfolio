from django.db import models

from django.utils.text import slugify
# Create your models here.


class Category(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name
    
class Author(models.Model):
    name = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.name


class Publisher(models.Model):
    name = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.name


class Language(models.Model):
    name = models.CharField(max_length=255, unique=True)

    def __str__(self):
        return self.name
    


class Book(models.Model):
    FORMAT_CHOICES = [
        ('PB', 'Paperback'),
        ('HC', 'Hardcover'),
    ]

    name = models.CharField(max_length=255)
    categories = models.ManyToManyField(Category) #Many-to-Many relationship
    image = models.ImageField(upload_to='static/images/')
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    price =  models.DecimalField(max_digits=8, decimal_places=2)
    publisher = models.ForeignKey(Publisher, on_delete=models.CASCADE)
    language = models.ForeignKey(Language, on_delete=models.CASCADE)
    date_published = models.DateField()
    description = models.TextField()
    format = models.CharField(max_length=2, choices=FORMAT_CHOICES)

    slug = models.SlugField(unique=True, blank=True)  # new field

    # This code auto-fills the slug field based on the book’s name the 
    # first time you save it, making your URLs look nice like /books/the-great-gatsby/
    # instead of /books/17/.

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class Review(models.Model):
    book = models.ForeignKey(Book, related_name='reviews', on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    email = models.EmailField()
    body = models.TextField()
    date_added = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['date_added']


class Message(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField()
    body = models.TextField()
    date_added = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['date_added']

class AboutSection(models.Model):
    mission_title = models.CharField(max_length=255, default="Our Mission")
    mission_content = models.TextField(default="We aim to bring the joy of books to everyone...")
    mission_image = models.ImageField(upload_to='static/about-images/', blank=True, null=True)

    history_title = models.CharField(max_length=255, default="Company History")
    history_content = models.TextField(default="Founded in 2020, we have been serving book lovers worldwide...")
    history_image = models.ImageField(upload_to='static/about-images/', blank=True, null=True)

    facebook_link = models.URLField(blank=True, null=True)
    twitter_link = models.URLField(blank=True, null=True)
    linkedin_link = models.URLField(blank=True, null=True)
    instagram_link = models.URLField(blank=True, null=True)

    def __str__(self):
        return "About Section"