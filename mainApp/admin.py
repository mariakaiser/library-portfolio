from django.contrib import admin

from .models import Book
from .models import Category
from .models import Author
from .models import Publisher
from .models import Language
from .models import Review
from .models import Message
from .models import AboutSection


# Register your models here.
admin.site.register(Book)

admin.site.register(Category)

admin.site.register(Author)

admin.site.register(Publisher)

admin.site.register(Language)

admin.site.register(Review)

admin.site.register(Message)

admin.site.register(AboutSection)

