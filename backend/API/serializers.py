from rest_framework import serializers
from .models import Book, Author, Genre, Order, OrderItem, ContactMessage, News
from django.contrib.auth.models import User


class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = '__all__'


class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = '__all__'


class BookSerializer(serializers.ModelSerializer):
    author = AuthorSerializer(read_only=True)
    genre = GenreSerializer(read_only=True, allow_null=True)

    class Meta:
        model = Book
        fields = '__all__'


class OrderItemSerializer(serializers.ModelSerializer):
    # Принимаем либо book (id книги), либо book_id — для гибкости
    book = serializers.PrimaryKeyRelatedField(
        queryset=Book.objects.all(), write_only=True, required=False, allow_null=True
    )
    book_id = serializers.PrimaryKeyRelatedField(
        queryset=Book.objects.all(), source='book', write_only=True, required=False
    )

    # Для чтения — полная информация о книге
    book_details = BookSerializer(source='book', read_only=True)

    class Meta:
        model = OrderItem
        fields = ('id', 'order', 'book', 'book_id', 'book_details', 'quantity', 'price')
        read_only_fields = ('order',)

    def validate(self, data):
        # Проверяем, что хотя бы одно из полей book или book_id пришло
        if 'book' not in data and 'book_id' not in data and 'book' not in data.get('source', {}):
            raise serializers.ValidationError({"book": "Это поле обязательно."})
        return data

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    
    # Принимаем элементы заказа
    order_items = OrderItemSerializer(many=True, write_only=True, required=False)

    class Meta:
        model = Order
        fields = ('id', 'user', 'status', 'total_price', 'created_at', 'updated_at', 'items', 'order_items')
        read_only_fields = ('user', 'status', 'created_at', 'updated_at')

    def create(self, validated_data):
        order_items_data = validated_data.pop('order_items', [])
        # Совместимость со старым фронтендом
        if not order_items_data:
            order_items_data = validated_data.pop('items', [])

        order = Order.objects.create(**validated_data)

        total_price = 0
        for item_data in order_items_data:
            # Извлекаем книгу правильно
            book = item_data.pop('book', None)
            if not book:
                book = item_data.pop('book_id', None)

            if book is None:
                raise serializers.ValidationError("Каждый элемент должен содержать book или book_id")

            item = OrderItem.objects.create(order=order, book=book, **item_data)
            total_price += item.price * item.quantity

        order.total_price = total_price or validated_data.get('total_price', 0)
        order.save()

        return order


# Восстанавливаем сериалайзер для регистрации
class UserRegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True)
    password2 = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = User
        fields = ('username', 'email', 'password', 'password2')

    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({"password": "Пароли не совпадают"})
        return attrs

    def create(self, validated_data):
        validated_data.pop('password2')
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password']
        )
        return user


class NewsSerializer(serializers.ModelSerializer):
    class Meta:
        model = News
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')


class ContactMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at', 'is_processed')