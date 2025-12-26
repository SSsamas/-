<template>
  <div class="min-h-screen flex flex-col">
    <Header />
    <main class="flex-grow container mx-auto px-4 py-8">
      <router-view />
    </main>
    <footer class="bg-white shadow py-4">
      <div class="container mx-auto px-4 text-center">
        <p>© 2025 твоя книга. Все права защищены.</p>
      </div>
    </footer>
    <BookReaderModal />
  </div>
</template>

<script>
import Header from './components/Header.vue'
import BookReaderModal from './components/BookReaderModal.vue'

export default {
  components: { Header, BookReaderModal }
}
</script>