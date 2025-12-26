<!-- LoginView.vue -->
<template>
  <section class="max-w-md mx-auto">
    <h2 class="text-3xl font-bold mb-6">Вход</h2>
    <form @submit.prevent="login">
      <input v-model="username" placeholder="Логин" required class="border p-2 w-full mb-4 rounded" />
      <input v-model="password" type="password" placeholder="Пароль" required class="border p-2 w-full mb-4 rounded" />
      <button type="submit" class="bg-blue-600 text-white px-6 py-3 rounded w-full">Войти</button>
    </form>
  </section>
</template>

<script>
export default {
  data() { return { username: '', password: '' } },
  methods: {
    async login() {
      await this.$store.dispatch('login', { username: this.username, password: this.password })
      this.$router.push('/')
    }
  }
}
</script>