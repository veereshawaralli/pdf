import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fsd.settings')
django.setup()

from books.models import Book

Book.objects.bulk_create([
    Book(title='1984', author='George Orwell', publication_date='1949-06-08'),
])

print("Book data added successfully!")