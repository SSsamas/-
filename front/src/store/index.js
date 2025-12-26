import Vue from 'vue'
import Vuex from 'vuex'
import axios from '../api/axios'
import router from '../router/index'

Vue.use(Vuex)

export default new Vuex.Store({
  state: {
    accessToken: localStorage.getItem('access_token') || null,
    refreshToken: localStorage.getItem('refresh_token') || null,
    cart: JSON.parse(localStorage.getItem('cart') || '[]')
  },
  getters: {
    isAuthenticated: state => !!state.accessToken,
    cartItemsCount: state => state.cart.reduce((sum, item) => sum + item.quantity, 0),
    cartTotal: state => state.cart.reduce((sum, item) => sum + item.book.price * item.quantity, 0),
    cart: state => state.cart
  },
  mutations: {
    setTokens(state, { access, refresh }) {
      state.accessToken = access
      state.refreshToken = refresh
      localStorage.setItem('access_token', access)
      if (refresh) localStorage.setItem('refresh_token', refresh)
    },
    logout(state) {
      state.accessToken = null
      state.refreshToken = null
      state.cart = []
      localStorage.removeItem('access_token')
      localStorage.removeItem('refresh_token')
      localStorage.removeItem('cart')
    },
    addToCart(state, { book, quantity = 1 }) {
      const existingItem = state.cart.find(item => item.book.id === book.id)
      if (existingItem) {
        existingItem.quantity += quantity
      } else {
        state.cart.push({ book, quantity })
      }
      localStorage.setItem('cart', JSON.stringify(state.cart))
    },
    removeFromCart(state, bookId) {
      state.cart = state.cart.filter(item => item.book.id !== bookId)
      localStorage.setItem('cart', JSON.stringify(state.cart))
    },
    clearCart(state) {
      state.cart = []
      localStorage.removeItem('cart')
    }
  },
  actions: {
    async login({ commit }, { username, password }) {
      const response = await axios.post('/token/', { username, password })
      commit('setTokens', {
        access: response.data.access,
        refresh: response.data.refresh
      })
      router.push('/')
    },
    async register({ dispatch }, userData) {
      await axios.post('/register/register/', userData)
      // После регистрации сразу логиним
      await dispatch('login', { username: userData.username, password: userData.password })
    },
    async createOrder({ state, commit }) {
      if (!state.accessToken) {
        alert('Пожалуйста, войдите в аккаунт для оформления заказа')
        router.push('/login')
        return
      }

      if (state.cart.length === 0) {
        alert('Корзина пуста')
        return
      }

      try {
        const orderItems = state.cart.map(item => ({
          book: item.book.id,
          quantity: item.quantity,
          price: item.book.price
        }))

        const totalPrice = state.cart.reduce((sum, i) => sum + i.book.price * i.quantity, 0)

        await axios.post('/orders/', {
          total_price: totalPrice,
          order_items: orderItems  // теперь отправляем под ключом order_items
        })

        commit('clearCart')
        alert('Заказ успешно оформлен!')
        router.push('/orders')
      } catch (error) {
        console.error('Ошибка оформления заказа:', error.response?.data)
        const msg = error.response?.data?.detail || 
                    error.response?.data?.order_items || 
                    JSON.stringify(error.response?.data)
        alert('Ошибка при оформлении: ' + msg)
      }
    }
  }
})