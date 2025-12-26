<template>
  <section class="py-24 text-center">
    <h1 class="text-6xl md:text-8xl font-bold text-gray-800 mb-8">404</h1>
    <h2 class="text-3xl md:text-4xl font-semibold mb-6">Страница не найдена</h2>
    <p class="text-xl text-gray-600 mb-10 max-w-2xl mx-auto">
      К сожалению, запрошенная страница не существует. Возможно, вы ввели неправильный адрес или страница была удалена.
    </p>
    <div class="space-x-4">
      <router-link to="/" class="inline-block bg-blue-600 text-white px-8 py-4 rounded-lg text-xl font-semibold hover:bg-blue-700 transition">
        На главную
      </router-link>
      <router-link to="/catalog" class="inline-block bg-gray-200 text-gray-800 px-8 py-4 rounded-lg text-xl font-semibold hover:bg-gray-300 transition">
        В каталог
      </router-link>
    </div>

    <!-- Красивая иллюстрация (опционально) -->
    <div class="mt-16">
      <img src="https://illustrations.popsy.co/gray/searching-for-map-location.svg" alt="Страница не найдена" class="mx-auto max-w-lg">
    </div>
  </section>
</template>
