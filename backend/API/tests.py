# API/tests.py

import datetime
from decimal import Decimal


from django.contrib.auth.models import User
from django.urls import reverse
from django.utils import timezone
from django.db import IntegrityError
from rest_framework import status
from rest_framework.test import APITestCase, APIClient
from rest_framework_simplejwt.tokens import RefreshToken
from import_export.formats import base_formats
import openpyxl

from .models import Genre, Author, Book, Order, OrderItem, News, ContactMessage
from .admin import BookResource


class BookStoreAPITests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpass123')
        self.admin = User.objects.create_superuser(username='admin', password='adminpass123')

        self.genre = Genre.objects.create(name='Фантастика')
        self.author = Author.objects.create(name='Джон Толкин')
        self.book = Book.objects.create(
            title='Властелин колец',
            author=self.author,
            genre=self.genre,
            year=1954,
            price=Decimal('599.00'),
            cover='https://example.com/cover.jpg',
            summary='Эпическая сага',
            preview_text=['Глава 1', 'Глава 2']
        )

        self.news = News.objects.create(
            title='Новая акция!',
            content='Скидка 20%',
            image='https://example.com/news.jpg'
        )

        self.client = APIClient()
        self.admin_client = APIClient()
        self.anon_client = APIClient()

        self.user_token = RefreshToken.for_user(self.user).access_token
        self.admin_token = RefreshToken.for_user(self.admin).access_token

        self.client.credentials(HTTP_AUTHORIZATION='Bearer ' + str(self.user_token))
        self.admin_client.credentials(HTTP_AUTHORIZATION='Bearer ' + str(self.admin_token))

    def test_model_creation_and_auto_fields(self):
        self.assertEqual(Book.objects.count(), 1)
        self.assertIsNotNone(self.book.created_at)
        self.assertIsNotNone(self.book.updated_at)
        self.assertAlmostEqual(self.book.created_at, timezone.now(), delta=datetime.timedelta(minutes=1))

    def test_model_relationships(self):
        self.assertEqual(self.book.author, self.author)
        self.assertEqual(self.book.genre, self.genre)
        self.assertIn(self.book, self.author.books.all())

    def test_model_validation_unique(self):
        with self.assertRaises(IntegrityError):
            Genre.objects.create(name='Фантастика')


    def test_registration_validation(self):
        url = reverse('register-register')
        data = {'username': 'newuser', 'email': 'new@example.com', 'password': 'pass123', 'password2': 'pass123'}
        response = self.anon_client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        data['password2'] = 'wrong'
        response = self.anon_client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_contact_validation(self):
        data = {'name': 'Иван', 'email': 'ivan@example.com', 'message': 'Привет'}
        response = self.anon_client.post('/api/contact/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        data['email'] = 'notemail'
        response = self.anon_client.post('/api/contact/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)


    def test_authentication(self):
        url = reverse('token_obtain_pair')
        response = self.anon_client.post(url, {'username': 'testuser', 'password': 'testpass123'}, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access', response.data)

        response = self.anon_client.post(url, {'username': 'testuser', 'password': 'wrong'}, format='json')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

        response = self.anon_client.get('/api/orders/')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_password_hashing(self):
        user = User.objects.get(username='testuser')
        self.assertTrue(user.check_password('testpass123'))
        self.assertNotEqual(user.password, 'testpass123')

    def test_order_full_cycle(self):
        initial_count = Order.objects.count()
        data = {
            'order_items': [
                {'book_id': self.book.id, 'quantity': 2, 'price': str(self.book.price)}
            ]
        }
        response = self.client.post('/api/orders/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Order.objects.count(), initial_count + 1)

        order = Order.objects.latest('id')
        self.assertEqual(order.total_price, Decimal('1198.00'))
        self.assertEqual(order.items.count(), 1)

    def test_search_and_filters(self):
        response = self.client.get('/api/books/?search=Властелин')
        self.assertEqual(len(response.data['results']), 1)

        response = self.client.get(f'/api/books/?author={self.author.id}')
        self.assertEqual(len(response.data['results']), 1)


    def test_pagination(self):
        for i in range(10):
            Book.objects.create(
                title=f'Книга {i}',
                author=self.author,
                genre=self.genre,
                year=2000 + i,
                price=Decimal('300.00')
            )
        response = self.client.get('/api/books/')
        self.assertEqual(response.data['count'], 11)
        self.assertEqual(len(response.data['results']), 9)
        self.assertIsNotNone(response.data['next'])