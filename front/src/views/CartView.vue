<template>
  <section class="mb-12">
    <h2 class="text-3xl font-bold mb-6">Корзина</h2>
    <div v-if="!cart.length" class="text-center py-8">Корзина пуста</div>
    <div v-else>
      <div v-for="item in cart" :key="item.book.id" class="flex items-center border-b py-4">
        <img :src="item.book.cover" class="w-20 h-28 object-cover mr-4">
        <div class="flex-grow">
          <h3 class="font-semibold">{{ item.book.title }}</h3>
          <p class="text-gray-600">{{ item.book.author?.name || 'Неизвестный автор' }}</p>
        </div>
        <div class="text-right">
          <p>{{ item.book.price }} ₽ × {{ item.quantity }}</p>
          <p class="font-bold">{{ item.book.price * item.quantity }} ₽</p>
        </div>
        <button @click="$store.commit('removeFromCart', item.book.id)" class="ml-4 text-red-600">Удалить</button>
      </div>
      <div class="text-right mt-8">
        <p class="text-2xl font-bold">Итого: {{ total }} ₽</p>
        <button @click="$store.commit('clearCart')" class="mt-4 mr-4 bg-red-600 text-white px-6 py-3 rounded text-lg">Очистить корзину</button>
        <button @click="createOrder" class="mt-4 bg-green-600 text-white px-6 py-3 rounded text-lg">Оформить заказ</button>
      </div>
    </div>
  </section>
</template>

<script>
export default {
  computed: {
    cart() { return this.$store.state.cart },
    total() { return this.$store.getters.cartTotal }
  },
  methods: {
    createOrder() {
      this.$store.dispatch('createOrder')
    }
  }
}
</script>