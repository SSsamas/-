FROM node:18

WORKDIR /app

# Копируем только package файлы для кэша зависимостей
COPY package*.json ./

# Устанавливаем зависимости (включая dev, так как это dev-сервер)
RUN npm install

# Копируем остальной код
COPY . .

EXPOSE 8080

# Лучше использовать скрипт из package.json для правильной передачи флагов
CMD ["npm", "run", "dev"]