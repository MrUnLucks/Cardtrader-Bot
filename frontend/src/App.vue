<script setup lang="ts">
import { onMounted, ref } from 'vue'
import axios from 'axios'
import Searchbar from './components/Searchbar.vue'
import BoxTileLogicWrapper from './components/BoxTileLogicWrapper.vue'
import IconDisconnect from './components/Icons/Disconnect.vue'
import QRCode from './components/QRCode.vue'

const userCards = ref<UserCards>({})

onMounted(() => {
  //Load cached user cards
  axios
    .get('http://localhost:5000/api/getUserCards')
    .then((res) => (userCards.value = res.data))
    .catch((err) => err)
})

const selectCard = async (card: Card) => {
  const cardId = card.id.toString()
  if (userCards.value[cardId]) return undefined
  userCards.value[cardId] = {
    ...card,
    price: 0,
    condition: 'Any Condition',
    language: 'any',
    is_active: false,
  }
  try {
    await updateUserCard({
      ...card,
      price: 0,
      condition: 'Any Condition',
      language: 'any',
      is_active: false,
    })
  } catch (err) {
    isError.value = true
  }
}

const setProperties = async (card: UserCard, properties: UserProperties) => {
  const cardId = card.id.toString()
  const updatedCard = {
    ...userCards.value[cardId],
    ...properties,
  }

  userCards.value[cardId] = updatedCard

  try {
    await updateUserCard(updatedCard)
  } catch (err) {
    //handleError(err) TODO: error handling
  }
}

const updateUserCard = (card: UserCard) => {
  isError.value = false
  return axios.post('http://localhost:5000/api/updateUserCard', card)
}

const errorMessage = 'Desync between client and server cache, cache may not work properly'
const isError = ref(false)
</script>

<template>
  <main class="min-h-[100vh] p-4 flex flex-col items-center gap-4 text-white">
    <Searchbar @select-card="selectCard" />
    <div class="flex flex-col gap-6">
      <BoxTileLogicWrapper
        v-for="card in userCards"
        :key="card.id"
        :card="card"
        @set-properties="setProperties(card, $event)"
        @delete-card="userCards = $event"
      />
    </div>
    <QRCode class="z-20 mt-2" />
    <div v-if="isError" class="group w-full relative flex justify-center">
      <IconDisconnect
        class="fill-red-500 cursor-pointer absolute group-hover:opacity-0 transition-opacity duration-300"
      />
      <p
        class="group-hover:opacity-100 opacity-0 absolute text-red-500 text-sm transition-opacity duration-300"
      >
        {{ errorMessage }}
      </p>
    </div>
    <div v-else class="pt-5" />
    <div class="mt-20"></div>
  </main>
</template>

<style scoped lang="scss">
main {
  background-image: linear-gradient(to top, #0f000d, #1b1012, #221b19, #282623, #30302f);
}
</style>
