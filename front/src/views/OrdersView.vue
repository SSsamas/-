<template>
  <section class="mb-12">
    <h2 class="text-3xl font-bold mb-6">Мои заказы</h2>

    <div v-if="loading" class="text-center py-8">Пока что список пуст</div>
    <div v-else-if="!orders.length" class="text-center py-8">У вас пока нет заказов</div>
    <div v-else class="space-y-6">
      <div v-for="order in orders" :key="order.id" class="bg-white shadow rounded-lg p-6">
        <div class="flex justify-between items-center mb-4">
          <div>
            <p class="font-semibold">Заказ №{{ order.id }}</p>
            <p class="text-sm text-gray-600">Дата: {{ new Date(order.created_at).toLocaleDateString('ru-RU') }}</p>
            <p class="text-sm text-gray-600">Статус: {{ order.status === 'new' ? 'Новый' : order.status }}</p>
          </div>
          <p class="text-xl font-bold">{{ order.total_price }} ₽</p>
        </div>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div v-for="item in order.items" :key="item.id" class="flex items-center border-b py-2">
            <div v-for="item in order.items" :key="item.id" class="flex items-center border-b py-2">
              <img 
                :src="item.book_details?.cover || '/placeholder-book.jpg'" 
                class="w-16 h-20 object-cover mr-4 rounded" 
                alt="Обложка книги"
              >
              <div>
                <h4 class="font-medium">{{ item.book_details?.title || 'Книга' }}</h4>
                <p class="text-sm text-gray-600">
                  {{ item.book_details?.author?.name || 'Неизвестный автор' }} × {{ item.quantity }}
                </p>
              </div>
              <p class="ml-auto font-bold">{{ item.price * item.quantity }} ₽</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>

<script>
import axios from '../api/axios'

export default {
  data() {
    return {
      orders: [],
      loading: false
    }
  },
  methods: {
    async loadOrders() {
      this.loading = true
      try {
        const response = await axios.get('/orders/')
        this.orders = response.data.results || response.data
      } catch (error) {
        console.error('Ошибка загрузки заказов:', error)
      } finally {
        this.loading = false
      }
    }
  },
  mounted() {
    if (this.$store.getters.isAuthenticated) {
      this.loadOrders()
    } else {
      this.$router.push('/login')
    }
  }
}
</script>