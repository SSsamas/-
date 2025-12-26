<template>
  <section class="mb-12">
    <h2 class="text-3xl font-bold mb-6">Каталог книг</h2>

    <!-- Фильтры -->
    <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 mb-8">
      <!-- Поиск по названию -->
      <div class="relative">
        <input
          v-model="searchQuery"
          @input="onSearchInput"
          type="text"
          placeholder="Поиск по названию..."
          class="border border-gray-300 p-3 pl-10 w-full rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
        />
        <svg class="absolute left-3 top-3 h-5 w-5 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
        </svg>
      </div>

      <select v-model="filters.author" @change="resetAndLoad" class="border border-gray-300 p-3 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500">
        <option value="">Все авторы</option>
        <option v-for="a in authors" :key="a.id" :value="a.id">{{ a.name }}</option>
      </select>

      <select v-model="filters.genre" @change="resetAndLoad" class="border border-gray-300 p-3 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500">
        <option value="">Все жанры</option>
        <option v-for="g in genres" :key="g.id" :value="g.id">{{ g.name }}</option>
      </select>

      <input
        v-model.number="filters.year"
        @change="resetAndLoad"
        type="number"
        placeholder="Год"
        class="border border-gray-300 p-3 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
      />
    </div>

    <!-- Состояния -->
    <div v-if="loading" class="text-center py-16 text-xl">Загрузка...</div>
    <div v-else-if="!books.length" class="text-center py-16 text-xl text-gray-600">Книги не найдены</div>

    <!-- Список книг -->
    <div v-else class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
      <BookCard
        v-for="book in books"
        :key="book.id"
        :book="book"
        @preview="openReader"
        @add-to-cart="addToCart"
      />
    </div>

    <!-- Пагинация -->
    <div class="flex justify-center mt-8 space-x-4" v-if="totalPages > 1">
      <button @click="changePage(previousPage)" :disabled="!previousPage" class="px-6 py-3 bg-blue-600 text-white rounded-lg disabled:opacity-50 hover:bg-blue-700 transition">
        Назад
      </button>
      <span class="text-lg self-center">Страница {{ currentPage }} из {{ totalPages }}</span>
      <button @click="changePage(nextPage)" :disabled="!nextPage" class="px-6 py-3 bg-blue-600 text-white rounded-lg disabled:opacity-50 hover:bg-blue-700 transition">
        Вперёд
      </button>
    </div>
  </section>
</template>

<script>
import BookCard from '../components/BookCard.vue'
import axios from '../api/axios'

export default {
  components: { BookCard },
  data() {
    return {
      books: [],
      authors: [],
      genres: [],
      loading: false,
      currentPageUrl: '/books/',
      nextPage: null,
      previousPage: null,
      totalPages: 1,
      currentPage: 1,

      searchQuery: '',
      filters: {
        author: '',
        genre: '',
        year: null
      },

      // Для debounce
      searchTimeout: null
    }
  },
  methods: {
    async loadData(url = this.currentPageUrl) {
      this.loading = true
      try {
        const params = new URLSearchParams()
        if (this.searchQuery.trim()) params.append('search', this.searchQuery.trim())
        if (this.filters.author) params.append('author', this.filters.author)
        if (this.filters.genre) params.append('genre', this.filters.genre)
        if (this.filters.year) params.append('year', this.filters.year)

        const response = await axios.get(url, { params })
        this.books = response.data.results
        this.nextPage = response.data.next
        this.previousPage = response.data.previous
        this.totalPages = response.data.count ? Math.ceil(response.data.count / 9) : 1

        // Текущая страница из параметров запроса
        const pageParam = new URLSearchParams(new URL(response.config.url).search).get('page')
        this.currentPage = pageParam ? Number(pageParam) : 1
      } catch (error) {
        console.error('Ошибка загрузки книг:', error)
      } finally {
        this.loading = false
      }
    },

    async loadFilters() {
      try {
        const [authorsRes, genresRes] = await Promise.all([
          axios.get('/authors/'),
          axios.get('/genres/')
        ])
        this.authors = authorsRes.data.results || authorsRes.data
        this.genres = genresRes.data.results || genresRes.data
      } catch (error) {
        console.error('Ошибка загрузки фильтров:', error)
      }
    },

    changePage(url) {
      if (url) {
        const cleanUrl = url.replace('http://backend:8000/api', '')
        this.currentPageUrl = cleanUrl
        this.loadData(cleanUrl)
      }
    },

    openReader(book) {
      this.$root.$emit('open-reader', book)
    },

    addToCart(book) {
      this.$store.commit('addToCart', { book })
    },

    // Ручной debounce для поиска
    onSearchInput() {
      clearTimeout(this.searchTimeout)
      this.searchTimeout = setTimeout(() => {
        this.resetAndLoad()
      }, 500)  // 500 мс задержка
    },

    // Сброс на первую страницу и загрузка при любом изменении фильтров
    resetAndLoad() {
      this.currentPageUrl = '/books/'
      this.loadData('/books/')
    }
  },

  mounted() {
    this.loadFilters()
    this.loadData()
  }
}
</script>