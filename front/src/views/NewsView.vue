<template>
  <section class="py-12 max-w-7xl mx-auto px-6">
    <!-- Заголовок -->
    <div class="text-center mb-12">
      <h2 class="text-4xl md:text-5xl font-bold mb-6">Новости магазина</h2>
      <p class="text-xl text-gray-600 max-w-3xl mx-auto">
        Следите за новинками, акциями и событиями в мире книг!
      </p>
    </div>

    <!-- Loading -->
    <div v-if="loading" class="text-center py-16">
      <p class="text-2xl">Загрузка новостей...</p>
    </div>

    <!-- Empty -->
    <div v-else-if="!news.length" class="text-center py-16">
      <p class="text-2xl text-gray-600">Пока нет новостей. Заходите позже!</p>
    </div>

    <!-- Error -->
    <div v-if="error" class="text-center py-8 text-red-600 text-xl mb-8">
      {{ error }}
    </div>

    <!-- Список новостей -->
    <div v-else class="grid md:grid-cols-2 lg:grid-cols-3 gap-8">
      <div v-for="item in news" :key="item.id" class="bg-white rounded-2xl shadow-xl overflow-hidden hover:shadow-2xl transition">
        <img 
          :src="item.image || 'https://via.placeholder.com/600x400?text=Новости+книг'" 
          alt="Обложка новости" 
          class="w-full h-64 object-cover"
        >
        <div class="p-8">
          <p class="text-sm text-gray-500 mb-2">
            {{ new Date(item.created_at || item.date).toLocaleDateString('ru-RU') }}
          </p>
          <h3 class="text-2xl font-bold mb-4">{{ item.title }}</h3>
          <p class="text-gray-700 leading-relaxed">{{ item.content }}</p>
        </div>
      </div>
    </div>

    <!-- Пагинация (если есть) -->
    <div class="flex justify-center mt-12 space-x-4" v-if="totalPages > 1">
      <button @click="changePage(previousPage)" :disabled="!previousPage" 
        class="px-6 py-3 bg-blue-600 text-white rounded-lg disabled:opacity-50 hover:bg-blue-700 transition">
        Назад
      </button>
      <span class="text-lg self-center">Страница {{ currentPage }} из {{ totalPages }}</span>
      <button @click="changePage(nextPage)" :disabled="!nextPage" 
        class="px-6 py-3 bg-blue-600 text-white rounded-lg disabled:opacity-50 hover:bg-blue-700 transition">
        Вперёд
      </button>
    </div>
  </section>
</template>

<script>
import axios from '../api/axios'

export default {
  data() {
    return {
      news: [],
      loading: true,
      error: null,
      nextPage: null,
      previousPage: null,
      totalPages: 1,
      currentPage: 1
    }
  },
  methods: {
    async loadNews(url = '/news/') {
      this.loading = true
      this.error = null
      try {
        const response = await axios.get(url)
        this.news = response.data.results || response.data
        this.nextPage = response.data.next
        this.previousPage = response.data.previous
        this.totalPages = response.data.count ? Math.ceil(response.data.count / 9) : 1
        
        // Вычисляем текущую страницу из URL
        const pageParam = new URLSearchParams(url.split('?')[1] || '').get('page')
        this.currentPage = pageParam ? Number(pageParam) : 1
      } catch (err) {
        console.error('Ошибка загрузки новостей:', err)
        this.error = 'Не удалось загрузить новости. Попробуйте позже.'
      } finally {
        this.loading = false
      }
    },
    changePage(url) {
      if (url) {
        // Убираем домен, если он есть (как в CatalogView)
        const cleanUrl = url.includes('http') ? url.split('/api')[1] : url
        this.loadNews(cleanUrl)
      }
    }
  },
  mounted() {
    this.loadNews()
  }
}
</script>