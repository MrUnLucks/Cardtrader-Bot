<script setup lang="ts">
import { onMounted, ref } from 'vue'
import axios from 'axios'
import Searchbar from './components/Searchbar.vue'
import BoxTileLogicWrapper from './components/BoxTileLogicWrapper.vue'

const userCards = ref<{ [id: string]: UserCard }>({})

onMounted(() => {
  //Load cached user cards
  axios
    .get('http://localhost:5000/api/getUserCards')
    .then((res) => (userCards.value = res.data))
    .catch((err) => err)
})

const selectCard = (card: Card) => {
  if (userCards.value[card.id.toString()]) return undefined
  userCards.value[card.id.toString()] = { ...card, price: 0 }
  updateUserCard({ ...card, price: 0 })
}

const setPrice = (card: UserCard, price: number) => {
  userCards.value[card.id].price = price
  updateUserCard({ ...card, price })
}

const updateUserCard = (card: UserCard) => {
  axios.post('http://localhost:5000/api/updateUserCard', card)
}
</script>

<template>
  <main class="min-h-[100vh] p-4 flex flex-col items-center gap-4 text-white">
    <Searchbar @select-card="selectCard" />
    <div class="w-[300px] flex flex-col gap-6">
      <BoxTileLogicWrapper
        v-for="card in userCards"
        :key="card.id"
        :card="card"
        @set-price="setPrice(card, $event)"
      />
    </div>
    {{ userCards }}
  </main>
</template>

<style scoped lang="scss">
main {
  background-image: linear-gradient(to top, #0f000d, #1b1012, #221b19, #282623, #30302f);
}
</style>
