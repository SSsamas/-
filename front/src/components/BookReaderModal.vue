<template>
  <transition name="modal">
    <div v-if="isOpen" class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 p-4" @click.self="close">
      <div class="bg-white rounded-lg shadow-2xl max-w-6xl w-full max-h-full overflow-hidden flex flex-col">
        <div class="p-4 border-b flex justify-between items-center">
          <h2 class="text-2xl font-bold">{{ currentBook?.title || '' }}</h2>
          <button @click="close" class="text-3xl text-gray-600 hover:text-gray-900">&times;</button>
        </div>
        
        <div class="flex-grow overflow-hidden flex items-center justify-center bg-gray-100">
          <div class="grid grid-cols-1 md:grid-cols-2 gap-8 p-8 max-w-5xl">
            <div class="bg-white shadow-lg p-8 min-h-96 text-lg leading-relaxed page-left">
              {{ leftPage }}
            </div>
            <div class="bg-white shadow-lg p-8 min-h-96 text-lg leading-relaxed page-right">
              {{ rightPage }}
            </div>
          </div>
        </div>
        
        <div class="p-4 border-t flex justify-between items-center">
          <button @click="prevPage" :disabled="currentPage === 0" class="px-6 py-3 bg-blue-600 text-white rounded disabled:opacity-50 disabled:cursor-not-allowed">
            ← Назад
          </button>
          <span class="text-lg font-medium">{{ pageNumber }}</span>
          <button @click="nextPage" :disabled="isLastPage" class="px-6 py-3 bg-blue-600 text-white rounded disabled:opacity-50 disabled:cursor-not-allowed">
            Вперед →
          </button>
        </div>
      </div>
    </div>
  </transition>
</template>

<script>
export default {
  data() {
    return {
      isOpen: false,
      currentBook: null,
      currentPage: 0,  // индекс левой страницы (чётный)
      wordsPerPage: 400  // примерно количество слов на страницу — можно подстроить
    }
  },
  computed: {
    textWords() {
      if (!this.currentBook?.summary) return []
      return this.currentBook.summary.trim().split(/\s+/)
    },
    totalPages() {
      return Math.ceil(this.textWords.length / this.wordsPerPage / 2) * 2  // всегда чётное
    },
    leftPage() {
      const start = this.currentPage * this.wordsPerPage
      const end = start + this.wordsPerPage
      return this.textWords.slice(start, end).join(' ')
    },
    rightPage() {
      const start = (this.currentPage + 1) * this.wordsPerPage
      const end = start + this.wordsPerPage
      return this.textWords.slice(start, end).join(' ')
    },
    pageNumber() {
      if (!this.currentBook) return '0 / 0'
      return `${this.currentPage + 1}–${this.currentPage + 2} / ${this.totalPages}`
    },
    isLastPage() {
      return this.currentPage + 2 >= this.totalPages
    }
  },
  methods: {
    open(book) {
      this.currentBook = book
      this.currentPage = 0
      this.isOpen = true
    },
    close() {
      this.isOpen = false
      this.currentBook = null
    },
    nextPage() {
      if (!this.isLastPage) {
        this.currentPage += 2
      }
    },
    prevPage() {
      if (this.currentPage > 0) {
        this.currentPage -= 2
      }
    }
  },
  created() {
    this.$root.$on('open-reader', this.open)
  }
}
</script>

<style scoped>
.modal-enter-active, .modal-leave-active {
  transition: opacity 0.3s;
}
.modal-enter, .modal-leave-to {
  opacity: 0;
}
.page-left, .page-right {
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
}
@media (max-width: 768px) {
  .page-left, .page-right {
    min-height: 60vh;
  }
}
</style>