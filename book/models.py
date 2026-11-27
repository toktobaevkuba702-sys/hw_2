from django.db import models


from django.db import models


class Book(models.Model):
    title = models.CharField(max_length=255)
    image_1 = models.ImageField(upload_to='books/', blank=True, null=True)
    image_2 = models.ImageField(upload_to='books/', blank=True, null=True)
    description = models.TextField()
    genre = models.CharField(max_length=100)
    audio_book = models.FileField(upload_to='books/audio/', blank=True, null=True)
    author = models.CharField(max_length=150)
    count_pages = models.PositiveIntegerField()
    create_data_book = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
