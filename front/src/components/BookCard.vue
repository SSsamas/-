<template>
  <div class="book-card bg-white rounded shadow overflow-hidden">
    <div class="relative">
      <img :src="book.cover" :alt="book.title" class="book-cover w-full">
      <div class="book-summary">{{ book.summary }}</div>
    </div>
    <div class="p-3">
      <h3 class="text-sm font-semibold truncate">{{ book.title }}</h3>
      <p class="text-xs text-gray-600 truncate">{{ book.author?.name || 'Неизвестный автор' }}</p>
      <p class="text-sm font-bold mt-1">{{ book.price }} ₽</p>
      <div class="flex space-x-2 mt-2">
        <button @click="$emit('preview', book)" class="flex-1 text-xs p-1 bg-blue-600 text-white rounded">Ознакомиться</button>
        <button @click="$emit('add-to-cart', book)" class="flex-1 text-xs p-1 bg-green-600 text-white rounded">В корзину</button>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  props: ['book']
}
</script>

<style scoped>
.book-card {
  transition: transform 0.3s ease;
  position: relative;
}
.book-card:hover {
  transform: scale(1.05);
}
.book-cover {
  aspect-ratio: 2/3;
  object-fit: cover;
}
.book-summary {
  position: absolute;
  top: 0; left: 0; right: 0; bottom: 0;
  background: rgba(0, 0, 0, 0.8);
  color: white;
  padding: 8px;
  opacity: 0;
  transform: translateY(10px);
  transition: opacity 0.3s ease, transform 0.3s ease;
  display: flex;
  align-items: center;
  justify-content: center;
  text-align: center;
  font-size: 0.875rem;
  overflow-y: auto;
}
.book-card:hover .book-summary {
  opacity: 1;
  transform: translateY(0);
}
</style>