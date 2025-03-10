<script setup lang="ts">
import { ref } from 'vue'
import Searchbar from './components/Searchbar.vue'
import BoxTile from './components/BoxTile.vue'

import axios from 'axios'

const selectCard = async (card: Card) => {
  // console.log('selected card:', card)
  userCards.value.push({ ...card, price: 0 })
}

const userCards = ref<UserCard[]>([])

const setPrice = (card: UserCard, price: number) => {
  userCards.value.find((boxtile) => card.id === boxtile.id)!.price = price
}
const submitCard = async (card: UserCard) => {
  try {
    const response = await axios.post('http://localhost:5000/api/submitCard', card)
    console.log(response)
  } catch (error) {
    console.error('Error submitting cards:', error)
  }
}
</script>

<template>
  <header></header>

  <main>
    <Searchbar @select-card="selectCard" />
    <template v-for="card in userCards" :key="card.id">
      <BoxTile
        :card="card"
        @set-price="(price) => setPrice(card, price)"
        @start="submitCard(card)"
      />
    </template>
  </main>
</template>

<style scoped></style>
