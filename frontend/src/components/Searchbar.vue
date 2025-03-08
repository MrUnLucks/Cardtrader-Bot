<script setup lang="ts">
import { ref, computed } from 'vue'
import cardJSON from '@/assets/cards.json'

interface Card {
  name: string
  image_url: string
  id: number
  expansion: {
    code: string
    game_id: number
    id: number
    name: string
  }
}

const searchQuery = ref('')
const cardsData = cardJSON as Card[]
const cards = ref(cardsData)

const filteredCards = computed(() => {
  if (searchQuery.value.length < 2) return
  return cards.value.filter((card) =>
    card.name.toLowerCase().includes(searchQuery.value.toLowerCase()),
  )
})

const selectCard = (card: Card) => {
  searchQuery.value = ''
  emit('click', card)
}

const emit = defineEmits<{
  (e: 'click', card: Card): void
}>()
</script>
<template>
  <div>
    <input type="text" v-model="searchQuery" placeholder="Search for a card..." />
    <ul>
      <li
        class="cursor-pointer"
        v-for="card in filteredCards"
        :key="card.id"
        @click="selectCard(card)"
      >
        {{ card.name }}({{ card.expansion.name }})
      </li>
    </ul>
  </div>
</template>
