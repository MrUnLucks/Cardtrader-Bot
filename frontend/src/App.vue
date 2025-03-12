<script setup lang="ts">
import { ref } from 'vue'
import Searchbar from './components/Searchbar.vue'
import BoxTileLogicWrapper from './components/BoxTileLogicWrapper.vue'

const selectCard = async (card: Card) => {
  // console.log('selected card:', card)
  if (userCards.value.findIndex((el) => el.id === card.id) !== -1) return
  userCards.value.push({ ...card, price: 0 })
}

const userCards = ref<UserCard[]>([])
const setPrice = (card: UserCard, price: number) => {
  userCards.value.find((boxtile) => card.id === boxtile.id)!.price = price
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
  </main>
</template>

<style scoped lang="scss">
main {
  background-image: linear-gradient(to top, #0f000d, #1b1012, #221b19, #282623, #30302f);
}
</style>
