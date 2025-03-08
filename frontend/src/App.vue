<script setup lang="ts">
import Searchbar from './components/Searchbar.vue'
import axios from 'axios'

const selectCard = async (card: Card) => {
  console.log(card)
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
  </main>
</template>

<style scoped></style>
