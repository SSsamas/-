from django.db import models
from django.contrib.auth.models import User

class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

class Genre(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'Жанр'
        verbose_name_plural = 'Жанры'

class Author(models.Model):
    name = models.CharField(max_length=200, unique=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Автор'
        verbose_name_plural = 'Авторы'

class Book(BaseModel):
    title = models.CharField(max_length=300)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='books')
    genre = models.ForeignKey(Genre, on_delete=models.SET_NULL, null=True, blank=True)
    year = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    cover = models.URLField(blank=True, null=True)
    summary = models.TextField(blank=True)
    preview_text = models.JSONField(default=list, blank=True)  # список строк для превью

    def __str__(self):
        return f"{self.title} - {self.author}"
    
    class Meta:
        verbose_name = 'Книга'
        verbose_name_plural = 'Книги'

class CartItem(BaseModel):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    class Meta:
        verbose_name = 'Предмет корзины'
        verbose_name_plural = 'Предметы корзины'

class Order(BaseModel):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    status = models.CharField(max_length=50, default='new')
    total_price = models.DecimalField(max_digits=12, decimal_places=2, default=0.00)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Заказ'
        verbose_name_plural = 'Заказы'

class OrderItem(BaseModel):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        verbose_name = 'Предмет заказа'
        verbose_name_plural = 'Предметы заказов'


class News(BaseModel):
    title = models.CharField(max_length=300)
    content = models.TextField()
    image = models.URLField(blank=True, null=True)  # Можно потом заменить на ImageField

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Новость'
        verbose_name_plural = 'Новости'

    def __str__(self):
        return self.title


class ContactMessage(BaseModel):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    message = models.TextField()
    is_processed = models.BooleanField(default=False)  # Чтобы отмечать обработанные

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Сообщение с формы контактов'
        verbose_name_plural = 'Сообщения с формы контактов'

    def __str__(self):
        return f"Сообщение от {self.name} ({self.email})"