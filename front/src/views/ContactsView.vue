<template>
  <div class="max-w-7xl mx-auto py-12 px-6">

    <!-- Герой-секция -->
    <section class="text-center mb-16">
      <h2 class="text-4xl md:text-5xl font-bold mb-6">Свяжитесь с нами</h2>
      <p class="text-xl text-gray-600 max-w-3xl mx-auto">
        Мы всегда рады помочь! Задайте вопрос, поделитесь отзывом или просто скажите привет — ответим как можно скорее.
      </p>
    </section>

    <!-- Атмосферные изображения -->
    <section class="grid grid-cols-1 md:grid-cols-3 gap-8 mb-16">
      <div class="rounded-2xl overflow-hidden shadow-xl">
        <img src="https://thumbs.dreamstime.com/b/modern-bookstore-interior-cozy-reading-nook-large-windows-stunning-photorealistic-view-inviting-floor-to-ceiling-419355080.jpg" alt="Уютный уголок для чтения в книжном магазине" class="w-full h-64 object-cover">
      </div>
      <div class="rounded-2xl overflow-hidden shadow-xl">
        <img src="https://external-content.duckduckgo.com/iu/?u=https%3A%2F%2Ftse1.mm.bing.net%2Fth%2Fid%2FOIP.FnbMHXPZpINcKzzQW1NG4QHaDt%3Fcb%3Ducfimg2%26pid%3DApi%26ucfimg%3D1&f=1&ipt=65e3867b874d1237958bffaf7a95bbb68c1b637db7d30055af6dd48e45d3e0a3" alt="Красивое место для чтения книг" class="w-full h-64 object-cover">
      </div>
      <div class="rounded-2xl overflow-hidden shadow-xl">
        <img src="https://cdn.decorilla.com/online-decorating/wp-content/uploads/2022/02/cozy-reading-room-ideas.jpeg?width=900" alt="Современный интерьер для любителей книг" class="w-full h-64 object-cover">
      </div>
    </section>

    <!-- Контактная информация -->
    <section class="grid md:grid-cols-2 gap-12 mb-16">
      <div class="bg-white rounded-2xl shadow-xl p-10">
        <h3 class="text-3xl font-bold mb-8">Наши контакты</h3>
        <div class="space-y-8">
          <div class="flex items-center">
            <div>
              <p class="font-semibold text-lg">Email</p>
              <p class="text-gray-600">support@tvoyakniga.ru</p>
            </div>
          </div>
          <div class="flex items-center">
            <div>
              <p class="font-semibold text-lg">Телефон</p>
              <p class="text-gray-600">+7 (999) 123-45-67</p>
            </div>
          </div>
          <div class="flex items-center">
            <div>
              <p class="font-semibold text-lg">Время работы</p>
              <p class="text-gray-600">Пн–Пт с 10:00 до 18:00 (МСК)</p>
            </div>
          </div>
        </div>
      </div>

      <!-- Форма обратной связи -->
      <div class="bg-white rounded-2xl shadow-xl p-10">
        <h3 class="text-3xl font-bold mb-8">Напишите нам</h3>
        <form @submit.prevent="sendMessage" class="space-y-6">
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-2">Ваше имя</label>
            <input v-model="form.name" type="text" required placeholder="Иван Иванов"
              class="border border-gray-300 p-4 w-full rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500" />
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-2">Email</label>
            <input v-model="form.email" type="email" required placeholder="ivan@example.com"
              class="border border-gray-300 p-4 w-full rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500" />
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-2">Сообщение</label>
            <textarea v-model="form.message" required rows="6" placeholder="Ваш вопрос или отзыв..."
              class="border border-gray-300 p-4 w-full rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"></textarea>
          </div>
          <div v-if="success" class="text-green-600 font-semibold">Сообщение отправлено! Мы свяжемся с вами скоро.</div>
          <div v-if="error" class="text-red-600 font-semibold">{{ error }}</div>
          <button type="submit" :disabled="loading"
            class="w-full bg-blue-600 text-white py-4 rounded-lg text-xl font-semibold hover:bg-blue-700 transition disabled:opacity-50">
            {{ loading ? 'Отправка...' : 'Отправить сообщение' }}
          </button>
        </form>
      </div>
    </section>

    <!-- Поддержка изображение -->
    <section class="text-center mb-16">
      <img src="https://cxskills.com.au/wp-content/uploads/2022/11/Live-Chat-course-for-Customer-Service-staff.jpg" alt="Наша команда поддержки всегда готова помочь" class="mx-auto rounded-2xl shadow-xl max-w-4xl">
      <p class="text-lg text-gray-600 mt-6">Мы ценим каждого читателя и стремимся к быстрому решению любых вопросов</p>
    </section>

  </div>
</template>

<script>
import axios from '../api/axios'

export default {
  data() {
    return {
      form: {
        name: '',
        email: '',
        message: ''
      },
      loading: false,
      success: false,
      error: null
    }
  },
  methods: {
    async sendMessage() {
      this.loading = true
      this.success = false
      this.error = null

      try {
        await axios.post('/contact/', this.form)  // ← именно этот эндпоинт мы создали
        this.success = true
        this.form = { name: '', email: '', message: '' }
      } catch (err) {
        console.log(err);
        this.error = err.response?.data?.detail || 
                  Object.values(err.response?.data || {})[0] || 
                  'Ошибка отправки. Попробуйте позже.'
      } finally {
        this.loading = false
      }
    }
  }
}
</script>