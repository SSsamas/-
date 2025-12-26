<template>
  <section class="py-12 max-w-6xl mx-auto">
    <!-- Заголовок -->
    <div class="text-center mb-12">
      <h2 class="text-4xl font-bold mb-4">О нас</h2>
      <p class="text-xl text-gray-600 max-w-3xl mx-auto">
        Мы — современный интернет-магазин электронных книг, созданный для тех, кто любит читать удобно, быстро и в любом месте.
      </p>
    </div>

    <!-- Миссия и описание -->
    <div class="grid md:grid-cols-2 gap-12 items-center mb-16">
      <div>
        <h3 class="text-2xl font-semibold mb-4">Наша миссия</h3>
        <p class="text-lg leading-relaxed text-gray-700">
          Сделать качественную литературу доступной каждому. Мы верим, что чтение — это не только удовольствие, но и способ развиваться, 
          узнавать новое и отдыхать. Поэтому мы тщательно отбираем книги, предлагаем удобный формат и честные цены.
        </p>
        <p class="text-lg leading-relaxed text-gray-700 mt-4">
          С 2025 года мы помогаем тысячам читателей находить свои любимые книги в цифровом формате — без ожидания доставки и с возможностью 
          читать на любом устройстве.
        </p>
      </div>
      <div class="flex justify-center">
        <img src="https://external-content.duckduckgo.com/iu/?u=https%3A%2F%2Fwww.rabstol.net%2Fuploads%2Fgallery%2Fmain%2F178%2Frabstol_net_books_04.jpg&f=1&nofb=1&ipt=836fce0ee5ae5c906faa09c6b028378c4d2452d4488aaa866b8447db0ebdd98d" alt="Чтение книг" class="w-full max-w-md rounded-lg shadow-lg">
      </div>
    </div>

    <!-- Преимущества -->
    <div class="mb-16">
      <h3 class="text-3xl font-bold text-center mb-10">Почему выбирают нас?</h3>
      <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-8">
        <div class="text-center">
          <div class="text-5xl mb-4">📱</div>
          <h4 class="text-xl font-semibold mb-2">Мгновенный доступ</h4>
          <p class="text-gray-600">Купили — сразу читаете на телефоне, планшете или компьютере</p>
        </div>
        <div class="text-center">
          <div class="text-5xl mb-4">💰</div>
          <h4 class="text-xl font-semibold mb-2">Честные цены</h4>
          <p class="text-gray-600">Никаких наценок и скрытых платежей — только выгодные предложения</p>
        </div>
        <div class="text-center">
          <div class="text-5xl mb-4">🔒</div>
          <h4 class="text-xl font-semibold mb-2">Безопасность</h4>
          <p class="text-gray-600">Все платежи защищены, личные данные в надёжных руках</p>
        </div>
        <div class="text-center">
          <div class="text-5xl mb-4">🌍</div>
          <h4 class="text-xl font-semibold mb-2">Экологично</h4>
          <p class="text-gray-600">Электронные книги помогают сохранять деревья и природу</p>
        </div>
      </div>
    </div>

    <!-- Статистика -->
    <div class="bg-blue-50 rounded-xl p-10 text-center">
      <h3 class="text-3xl font-bold mb-8">Мы в цифрах</h3>
      <div class="grid sm:grid-cols-3 gap-8">
        <div>
          <p class="text-4xl font-bold text-blue-600">5000+</p>
          <p class="text-lg text-gray-700">Книг в каталоге</p>
        </div>
        <div>
          <p class="text-4xl font-bold text-blue-600">15 000+</p>
          <p class="text-lg text-gray-700">Довольных читателей</p>
        </div>
        <div>
          <p class="text-4xl font-bold text-blue-600">99%</p>
          <p class="text-lg text-gray-700">Положительных отзывов</p>
        </div>
      </div>
    </div>

    <!-- Призыв к действию -->
    <div class="text-center mt-16">
      <router-link to="/catalog" class="inline-block bg-blue-600 text-white px-8 py-4 rounded-lg text-xl font-semibold hover:bg-blue-700 transition">
        Перейти в каталог
      </router-link>
    </div>
  </section>
</template>