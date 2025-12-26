from import_export import resources
from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from .models import Genre, Author, Book, Order, OrderItem, CartItem, News, ContactMessage


class BookResource(resources.ModelResource):
    class Meta:
        model = Book
        fields = ('id', 'title', 'author__name', 'genre__name', 'year', 'price', 'created_at', 'updated_at')

class AuthorResource(resources.ModelResource):
    class Meta:
        model = Author

class GenreResource(resources.ModelResource):
    class Meta:
        model = Genre

class OrderResource(resources.ModelResource):
    class Meta:
        model = Order
        fields = ('id', 'user__username', 'status', 'total_price', 'created_at')

class OrderItemResource(resources.ModelResource):
    class Meta:
        model = OrderItem
        fields = ('id', 'order__id', 'book__title', 'quantity', 'price')



@admin.register(Genre)
class GenreAdmin(ImportExportModelAdmin):
    resource_class = GenreResource

@admin.register(Author)
class AuthorAdmin(ImportExportModelAdmin):
    resource_class = AuthorResource

@admin.register(Book)
class BookAdmin(ImportExportModelAdmin):
    resource_class = BookResource
    list_display = ('title', 'author', 'genre', 'year', 'price')
    search_fields = ('title', 'author__name')

@admin.register(Order)
class OrderAdmin(ImportExportModelAdmin):
    resource_class = OrderResource
    list_display = ('id', 'user', 'status', 'total_price', 'created_at')

@admin.register(OrderItem)
class OrderItemAdmin(ImportExportModelAdmin):
    resource_class = OrderItemResource

@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ('user', 'book', 'quantity')

@admin.register(News)
class NewsAdmin(ImportExportModelAdmin):
    list_display = ('title', 'created_at')
    search_fields = ('title', 'content')
    readonly_fields = ('created_at', 'updated_at')


@admin.register(ContactMessage)
class ContactMessageAdmin(ImportExportModelAdmin):
    list_display = ('name', 'email', 'created_at', 'is_processed')
    list_filter = ('is_processed', 'created_at')
    search_fields = ('name', 'email', 'message')
    readonly_fields = ('created_at', 'updated_at')
    actions = ['mark_as_processed']

    def mark_as_processed(self, request, queryset):
        queryset.update(is_processed=True)
    mark_as_processed.short_description = "Отметить как обработанные"