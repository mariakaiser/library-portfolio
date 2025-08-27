from django.shortcuts import render,get_object_or_404,redirect
from .models import Book, Author, Publisher, Language,Review,AboutSection,Category

from .forms import ReviewForm
from .forms import MessageForm

# Create your views here.
def home(request):
    books = Book.objects.all().order_by('-date_published')[:8]
    bestsellers = Book.objects.filter(categories__name="Bestsellers")[:8]

    slider_size = 4
    book_chunks = [books[i:i+slider_size] for i in range(0, len(books), slider_size)] #list of sublists of size 4
    bestseller_chunks = [bestsellers[i:i+slider_size] for i in range(0, len(bestsellers), slider_size)]

    return render(request, 'mainApp/home.html',{'book_chunks': book_chunks ,'bestseller_chunks': bestseller_chunks})

def about(request):
    about_section = AboutSection.objects.first()

    if not about_section:
        # Defaults if nothing is in DB
        about_section = AboutSection(
            mission_title="Our Mission",
            mission_content="We aim to bring the joy of books to everyone...",
            history_title="Company History",
            history_content="Founded in 2020, we have been serving book lovers worldwide..."
        )
    
    return render(request, 'mainApp/about.html', {'about': about_section})
def shop(request):
    books = Book.objects.all()
    authors = Author.objects.all()
    publishers = Publisher.objects.all()
    languages = Language.objects.all()
    Categories = Category.objects.all()

    # for using table instead of grid 
    # chunk_size = 4
    # book_chunks = [books[i:i+chunk_size] for i in range(0, len(books), chunk_size)]

    context = {
        'books': books,
        'authors': authors,
        'publishers': publishers,
        'languages': languages,
        'Categories': Categories,
    }
    return render(request, 'mainApp/shop.html',context)

def contactUs(request):
    success = False
    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            form.save()
            success = True
            form = MessageForm()  # clear the form
    else:
        form = MessageForm()
    
    return render(request, 'mainApp/contactUs.html', {'form': form, 'success': success})


def bookPage(request, slug):
    book = get_object_or_404(Book, slug=slug)
    books = Book.objects.all()[:8]

    if request.method == 'POST':
        form = ReviewForm(request.POST)

        if form.is_valid():
            review = form.save(commit=False)
            review.book = book
            review.save()

            return redirect('bookPage', slug=slug)
    else:
        form = ReviewForm()

    slider_size = 4
    book_chunks = [books[i:i+slider_size] for i in range(0, len(books), slider_size)] #list of sublists of size 4

    return render(request, 'mainApp/bookPage.html', {'book': book ,'form': form, 'book_chunks': book_chunks})

def search(request):
    query = request.GET.get('mySearch')
    books = Book.objects.all()
    if query:
        books=books.filter(name__icontains= query)
    
    authors = Author.objects.all()
    publishers = Publisher.objects.all()
    languages = Language.objects.all()
    Categories = Category.objects.all()

    context = {
        'books': books,
        'authors': authors,
        'publishers': publishers,
        'languages': languages,
        'Categories': Categories,
    }
    return render(request, 'mainApp/shop.html',context)

def authorF(request):
    query = request.GET.get('author')
    books = Book.objects.all()
    if query:
        books=books.filter(author_id=query) #foreign key column automatically added to Book

    authors = Author.objects.all()
    publishers = Publisher.objects.all()
    languages = Language.objects.all()
    Categories = Category.objects.all()

    context = {
        'books': books,
        'authors': authors,
        'publishers': publishers,
        'languages': languages,
        'Categories': Categories,
    }
    return render(request, 'mainApp/shop.html',context)

def pubF(request):
    query = request.GET.get('pub')
    books = Book.objects.all()
    if query:
        books=books.filter(publisher_id=query) #foreign key column automatically added to Book

    authors = Author.objects.all()
    publishers = Publisher.objects.all()
    languages = Language.objects.all()
    Categories = Category.objects.all()

    context = {
        'books': books,
        'authors': authors,
        'publishers': publishers,
        'languages': languages,
        'Categories': Categories,
    }
    return render(request, 'mainApp/shop.html',context)
    
def langF(request):
    query = request.GET.get('lang')
    books = Book.objects.all()
    if query:
        books=books.filter(language_id=query) #foreign key column automatically added to Book

    authors = Author.objects.all()
    publishers = Publisher.objects.all()
    languages = Language.objects.all()
    Categories = Category.objects.all()

    context = {
        'books': books,
        'authors': authors,
        'publishers': publishers,
        'languages': languages,
        'Categories': Categories,
    }
    return render(request, 'mainApp/shop.html',context)

def catF(request):
    query = request.GET.get('cat')
    books = Book.objects.all()
    if query:
        books=books.filter(categories__id=query)

    authors = Author.objects.all()
    publishers = Publisher.objects.all()
    languages = Language.objects.all()
    Categories = Category.objects.all()

    context = {
        'books': books,
        'authors': authors,
        'publishers': publishers,
        'languages': languages,
        'Categories': Categories,
    }
    return render(request, 'mainApp/shop.html',context)

