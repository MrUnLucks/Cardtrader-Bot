<script setup lang="ts">
import { ref, watch } from 'vue'
import BoxTile from './BoxTile.vue'
import axios from 'axios'

const props = defineProps<{ card: UserCard }>()
const emit = defineEmits<{
  (e: 'set-properties', properties: UserProperties): void
  (e: 'delete-card', remainingCards: UserCards): void
}>()

const cardRef = ref(props.card)
watch(
  () => props.card,
  () => {
    cardRef.value = props.card
  },
)

const isRunning = ref(props.card.is_active)
const isServerError = ref(false)
const isLoading = ref(false)

const submitCard = async (isActive: boolean) => {
  isLoading.value = true
  isRunning.value = isActive
  isServerError.value = false
  try {
    await axios.post('http://localhost:5000/api/updateUserCard', {
      ...cardRef.value,
      is_active: isActive,
    })
  } catch (error) {
    isServerError.value = true
    isRunning.value = !isActive
  }
  isLoading.value = false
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
    @start="submitCard(true)"
    @pause="submitCard(false)"
    @set-properties="emit('set-properties', $event)"
    @delete="deleteCard"
    :is-running="isRunning"
    :is-server-error="isServerError"
    :is-loading="isLoading"
    :card="card"
  />
</template>
