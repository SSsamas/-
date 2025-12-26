<template>
  <div class="max-w-7xl mx-auto">

    <!-- Герой-секция с приветствием -->
    <section class="relative py-16 md:py-24 bg-gradient-to-br from-blue-50 to-indigo-100 rounded-3xl overflow-hidden mb-16">
      <div class="container mx-auto px-6 text-center">
        <h1 class="text-4xl md:text-6xl font-bold mb-6">
          Добро пожаловать в «Твоя Книга»! 📚
        </h1>
        <p v-if="$store.getters.isAuthenticated" class="text-2xl md:text-3xl mb-4">
          Привет, {{ $store.state.user?.username || 'друг' }}! Готов к новым историям?
        </p>
        <p v-else class="text-2xl md:text-3xl mb-8">
          Тысячи электронных книг ждут тебя
        </p>
        <p class="text-lg md:text-xl text-gray-700 max-w-3xl mx-auto mb-10">
          Читайте в любом месте, в любое время — на телефоне, планшете или компьютере. Мгновенная покупка, удобный ридер и честные цены.
        </p>
        <div class="flex flex-col sm:flex-row gap-6 justify-center">
          <router-link to="/catalog" class="inline-block bg-blue-600 text-white px-8 py-4 rounded-xl text-xl font-semibold hover:bg-blue-700 transition">
            Перейти в каталог
          </router-link>
          <router-link v-if="!$store.getters.isAuthenticated" to="/register" class="inline-block bg-white text-blue-600 border-2 border-blue-600 px-8 py-4 rounded-xl text-xl font-semibold hover:bg-blue-50 transition">
            Зарегистрироваться
          </router-link>
        </div>
      </div>
    </section>

    <!-- Галерея атмосферных изображений -->
    <section class="mb-16">
      <h2 class="text-3xl font-bold text-center mb-10">Чтение — это удовольствие в любом месте</h2>
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
        <div class="rounded-xl overflow-hidden shadow-lg">
          <img src="https://i.ytimg.com/vi/2A1way5QfGg/maxresdefault.jpg" alt="Уютное чтение у окна с кофе" class="w-full h-64 object-cover">
        </div>
        <div class="rounded-xl overflow-hidden shadow-lg">
          <img src="https://static.vecteezy.com/system/resources/previews/001/991/545/non_2x/modern-flat-design-illustration-digital-bookstore-landing-page-and-web-banner-template-online-store-e-book-online-shop-online-education-reading-book-e-library-book-festival-buy-books-free-vector.jpg" alt="Современный онлайн-магазин книг" class="w-full h-64 object-cover">
        </div>
        <div class="rounded-xl overflow-hidden shadow-lg">
          <img src="https://blog.kotobee.com/wp-content/uploads/2025/06/what-is-a-digital-library-1024x537.jpg" alt="Цифровая библиотека на устройстве" class="w-full h-64 object-cover">
        </div>
        <div class="rounded-xl overflow-hidden shadow-lg">
          <img src="https://www.shutterstock.com/image-photo/young-asian-man-reading-ebook-600nw-2594574469.jpg" alt="Чтение электронной книги на смартфоне" class="w-full h-64 object-cover">
        </div>
      </div>
    </section>

    <!-- Преимущества -->
    <section class="mb-16 bg-white rounded-3xl shadow-xl p-10">
      <h2 class="text-3xl font-bold text-center mb-10">Почему читают с нами?</h2>
      <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-8 text-center">
        <div>
          <div class="text-6xl mb-4">⚡</div>
          <h3 class="text-xl font-semibold mb-2">Мгновенно</h3>
          <p class="text-gray-600">Купил — сразу читаешь</p>
        </div>
        <div>
          <div class="text-6xl mb-4">📱</div>
          <h3 class="text-xl font-semibold mb-2">Везде с тобой</h3>
          <p class="text-gray-600">На любом устройстве</p>
        </div>
        <div>
          <div class="text-6xl mb-4">💚</div>
          <h3 class="text-xl font-semibold mb-2">Экологично</h3>
          <p class="text-gray-600">Без бумаги и доставки</p>
        </div>
        <div>
          <div class="text-6xl mb-4">🔒</div>
          <h3 class="text-xl font-semibold mb-2">Безопасно</h3>
          <p class="text-gray-600">Защищённые платежи</p>
        </div>
      </div>
    </section>

    <!-- Финальный призыв -->
    <section class="text-center py-12">
      <p class="text-2xl mb-8">Готов погрузиться в мир книг?</p>
      <router-link to="/catalog" class="inline-block bg-green-600 text-white px-10 py-5 rounded-xl text-2xl font-bold hover:bg-green-700 transition">
        Начать читать прямо сейчас
      </router-link>
    </section>

  </div>
</template>