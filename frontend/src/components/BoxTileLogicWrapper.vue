<script setup lang="ts">
import { ref, watch } from 'vue'
import BoxTile from './BoxTile.vue'
import axios from 'axios'

const props = defineProps<{ card: UserCard }>()
const emit = defineEmits<{
  (e: 'set-price', price: number): void
  (e: 'delete-card', remainingCards: UserCards): void
}>()

const cardRef = ref(props.card)
watch(
  () => props.card,
  () => {
    cardRef.value = props.card
  },
)

const isRunning = ref(false)
const isServerError = ref(false)
const isLoading = ref(false)

const submitCard = async () => {
  isLoading.value = true
  isRunning.value = true
  isServerError.value = false
  try {
    await axios.post('http://localhost:5000/api/updateUserCard', cardRef.value)
  } catch (error) {
    isServerError.value = true
    isRunning.value = false
  }
  isLoading.value = false
}

const pauseCard = () => {
  isRunning.value = false
}

const deleteCard = async () => {
  try {
    const remainingCards = await axios.post('http://localhost:5000/api/deleteCard', {
      ...cardRef.value,
    })
    emit('delete-card', remainingCards.data)
  } catch (error) {
    isServerError.value = true
  }
}
</script>
<template>
  <BoxTile
    @start="submitCard"
    @pause="pauseCard"
    @set-price="emit('set-price', $event)"
    @delete="deleteCard"
    :is-running="isRunning"
    :is-server-error="isServerError"
    :is-loading="isLoading"
    :card="card"
  />
</template>
