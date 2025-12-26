<template>
  <header class="bg-white shadow">
    <div class="container mx-auto px-4 py-4 flex justify-between items-center">
      <div class="flex items-center cursor-pointer" @click="$router.push('/')">
        <svg class="w-12 h-12" viewBox="0 0 100 100">
          <path :class="{ flipping: isAnimating }" d="M10 10 H50 V90 H10 Z" fill="#f0f0f0"/>
          <path :class="{ flipping: isAnimating }" d="M30 10 H70 V90 H30 Z" fill="#e0e0e0"/>
          <path :class="{ flipping: isAnimating }" d="M50 10 H90 V90 H50 Z" fill="#d0d0d0"/>
        </svg>
        <h1 class="text-2xl font-bold ml-2">твоя <span class="text-blue-600">книга</span></h1>
      </div>
      <nav class="flex items-center space-x-6">
        <router-link to="/" class="text-gray-600 hover:text-blue-600">Главная</router-link>
        <router-link to="/catalog" class="text-gray-600 hover:text-blue-600">Каталог</router-link>
        <router-link to="/about" class="text-gray-600 hover:text-blue-600">О нас</router-link>
        <router-link to="/contacts" class="text-gray-600 hover:text-blue-600">Контакты</router-link>
        <router-link to="/news" class="text-gray-600 hover:text-blue-600">Новости</router-link>
        <router-link v-if="isAuthenticated" to="/orders" class="text-gray-600 hover:text-blue-600">Мои заказы</router-link>
        <router-link to="/cart" class="relative text-gray-600 hover:text-blue-600">
          Корзина
          <span v-if="cartCount > 0" class="absolute -top-3 -right-5 bg-red-500 text-white text-xs rounded-full w-5 h-5 flex items-center justify-center">
            {{ cartCount }}
          </span>
        </router-link>
        <template v-if="!isAuthenticated">
          <router-link to="/login" class="text-gray-600 hover:text-blue-600">Войти</router-link>
          <router-link to="/register" class="bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700">Регистрация</router-link>
        </template>
        <button v-else @click="logout" class="text-gray-600 hover:text-blue-600">Выйти</button>
      </nav>
    </div>
  </header>
</template>

<script>
export default {
  data() {
    return {
      isAnimating: false,
      timer: null
    }
  },
  computed: {
    isAuthenticated() { return this.$store.getters.isAuthenticated },
    cartCount() { return this.$store.getters.cartItemsCount }
  },
  methods: {
    startAnimation() {
      this.isAnimating = true
      setTimeout(() => this.isAnimating = false, 1400)
    },
    resetTimer() {
      clearTimeout(this.timer)
      this.timer = setTimeout(this.startAnimation, 10000)
    },
    logout() {
      this.$store.commit('logout')
      this.$router.push('/')
    }
  },
  mounted() {
    this.resetTimer()
    document.addEventListener('mousemove', this.resetTimer)
    document.addEventListener('click', this.resetTimer)
  },
  beforeDestroy() {
    clearTimeout(this.timer)
    document.removeEventListener('mousemove', this.resetTimer)
    document.removeEventListener('click', this.resetTimer)
  }
}
</script>

<style scoped>
.flipping {
  animation: page-flip 1s ease forwards;
  transform: scale(1.1);
  filter: drop-shadow(3px 3px 10px rgba(0, 0, 0, 0.4));
}
@keyframes page-flip {
  0% { transform: perspective(1000px) rotateY(0deg); }
  100% { transform: perspective(1000px) rotateY(-180deg); }
}
</style>