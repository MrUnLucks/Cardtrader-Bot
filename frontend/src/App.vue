<script setup lang="ts">
import { ref } from 'vue'
import Searchbar from './components/Searchbar.vue'
import BoxTile from './components/BoxTile.vue'

import axios from 'axios'

const selectCard = async (card: Card) => {
  // console.log('selected card:', card)
  if (userCards.value.findIndex((el) => el.id === card.id) !== -1) return
  userCards.value.push({ ...card, price: 0 })
}

const userCards = ref<UserCard[]>([])

const setPrice = (card: UserCard, price: number) => {
  userCards.value.find((boxtile) => card.id === boxtile.id)!.price = price
}

const isRunning = ref(false)

const submitCard = async (card: UserCard) => {
  isRunning.value = true
  try {
    const response = await axios.post('http://localhost:5000/api/submitCard', card)
    console.log(response)
  } catch (error) {
    console.error('Error submitting cards:', error)
  }
}
const pauseCard = (card: UserCard) => {
  isRunning.value = false
}
</script>

<template>
  <main class="min-h-[100vh] p-4 flex flex-col items-center gap-4 text-white">
    <Searchbar @select-card="selectCard" />
    <div class="w-[300px] flex flex-col gap-6">
      <BoxTile
        v-for="card in userCards"
        :key="card.id"
        :is-running="isRunning"
        :card="card"
        @set-price="(price) => setPrice(card, price)"
        @start="submitCard(card)"
        @pause="pauseCard(card)"
      />
    </div>
  </main>
</template>

<style scoped lang="scss">
main {
  background-image: linear-gradient(to top, #0f000d, #1b1012, #221b19, #282623, #30302f);
}
</style>
