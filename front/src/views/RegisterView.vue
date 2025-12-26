<template>
  <section class="max-w-md mx-auto py-12">
    <h2 class="text-3xl font-bold mb-8 text-center">Регистрация</h2>
    <form @submit.prevent="register" class="bg-white shadow rounded-lg p-8 space-y-6">
      <div>
        <label class="block text-sm font-medium text-gray-700 mb-1">Логин</label>
        <input
          v-model="username"
          type="text"
          required
          placeholder="Введите логин"
          class="border border-gray-300 p-3 w-full rounded focus:outline-none focus:ring-2 focus:ring-blue-500"
        />
      </div>

      <div>
        <label class="block text-sm font-medium text-gray-700 mb-1">Email</label>
        <input
          v-model="email"
          type="email"
          placeholder="Введите email (необязательно)"
          class="border border-gray-300 p-3 w-full rounded focus:outline-none focus:ring-2 focus:ring-blue-500"
        />
      </div>

      <div>
        <label class="block text-sm font-medium text-gray-700 mb-1">Пароль</label>
        <input
          v-model="password"
          type="password"
          required
          placeholder="Введите пароль"
          class="border border-gray-300 p-3 w-full rounded focus:outline-none focus:ring-2 focus:ring-blue-500"
        />
      </div>

      <div>
        <label class="block text-sm font-medium text-gray-700 mb-1">Подтвердите пароль</label>
        <input
          v-model="password2"
          type="password"
          required
          placeholder="Повторите пароль"
          class="border border-gray-300 p-3 w-full rounded focus:outline-none focus:ring-2 focus:ring-blue-500"
        />
      </div>

      <div v-if="error" class="text-red-600 text-sm">{{ error }}</div>

      <button
        type="submit"
        class="w-full bg-blue-600 text-white py-3 rounded hover:bg-blue-700 transition duration-200 font-semibold"
      >
        Зарегистрироваться
      </button>

      <p class="text-center text-sm text-gray-600 mt-4">
        Уже есть аккаунт?
        <router-link to="/login" class="text-blue-600 hover:underline">Войти</router-link>
      </p>
    </form>
  </section>
</template>

<script>
export default {
  data() {
    return {
      username: '',
      email: '',
      password: '',
      password2: '',
      error: null
    }
  },
  methods: {
    async register() {
      if (this.password !== this.password2) {
        this.error = 'Пароли не совпадают'
        return
      }

      try {
        await this.$store.dispatch('register', {
          username: this.username,
          email: this.email,
          password: this.password,
          password2: this.password2
        })
        // После успешной регистрации сразу логиним
        await this.$store.dispatch('login', {
          username: this.username,
          password: this.password
        })
        this.$router.push('/')
      } catch (err) {
        this.error = 'Ошибка регистрации: ' + (err.response?.data?.detail || 'Попробуйте позже')
      }
    }
  }
}
</script>

<style scoped>
/* Дополнительные стили, если нужно — Tailwind уже покрывает всё */
</style>