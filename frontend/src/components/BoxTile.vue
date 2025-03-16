<script setup lang="ts">
import { ref, defineProps, defineEmits, watch } from 'vue'
import { watchDebounced } from '@vueuse/core'
import PlayPause from './Icons/PlayPause.vue'
import Bin from './Icons/Bin.vue'

const props = defineProps<{
  card: UserCard
  isRunning: boolean
  isServerError: boolean
  isLoading: boolean
}>()
const emit = defineEmits<{
  (e: 'set-price', price: number): void
  (e: 'start'): void
  (e: 'pause'): void
  (e: 'delete'): void
}>()

const price = ref(props.card.price)

watchDebounced(
  price,
  () => {
    emit('set-price', price.value)
  },
  { debounce: 5000, maxWait: 1000 },
)

watch(
  () => props.isServerError,
  (newVal) => {
    if (newVal) {
      error.value = true
      errorMessage.value = errorMessages.server
    }
  },
)

// Error Handling
const error = ref(false)

const errorMessages = {
  priceNotNull: 'Please specify a price',
  server: 'Server error (Error code: 01)',
}
const errorMessage = ref('')

//Click Handling
const clickHandler = () => {
  error.value = false
  if (props.isLoading) return
  if (!props.isRunning && !price.value) {
    errorMessage.value = errorMessages.priceNotNull
    return (error.value = true)
  }
  props.isRunning ? emit('pause') : emit('start')
}
</script>
<template>
  <div
    class="box-tile__main-container relative rounded-lg border-2 transition-all duration-1000"
    :class="[isLoading ? 'border-orange-300' : isRunning ? 'border-green-300 ' : 'border-red-400 ']"
  >
    <div class="box-tile__background-image overflow-hidden z-0 absolute inset-0 rounded-lg">
      <img
        :src="card.image_url"
        class="opacity-50 scale-200 translate-y-1/30 translate-x-1/3 blur-xxs grayscale rounded-lg"
      />
    </div>
    <div
      class="box-tile__background-drop absolute inset-0 transition-all duration-1000"
      :class="[isLoading ? 'bg-orange-300/30' : isRunning ? 'bg-green-300/30' : 'bg-red-400/30']"
    />
    <div class="box-tile__paragraphs-container p-2 flex gap-2 w-full">
      <img :src="card.image_url" class="w-20 h-28 rounded-md z-10" />
      <div class="box-tile__name_set_price flex flex-col gap-1 grow w-[152px]">
        <p class="z-10 truncate">
          {{ card.name }}
        </p>
        <p class="italic text-sm text-cyan-200 z-10 truncate">{{ card.expansion.name }}</p>
        <div class="mt-4 w-[90px] relative">
          <input
            type="text"
            v-model="price"
            class="w-full p-2 pr-5 bg-gray-700/80 rounded-sm outline-0 z-10"
            :class="[isRunning ? 'text-gray-500 cursor-not-allowed' : '']"
            :disabled="isRunning"
          />
          <p class="absolute top-1/2 right-0 -translate-y-1/2 mr-2 text-gray-500">€</p>
        </div>
      </div>
      <div class="box-tile__icons-container flex flex-col gap-2 items-center justify-between">
        <button
          @click="clickHandler"
          class="cursor-pointer h-8 w-8 self-center items-center flex justify-center opacity-70 hover:opacity-90 transition-opacity duration-300 z-10"
        >
          <PlayPause class="h-6 w-6" :is-running="isRunning" />
        </button>
        <button
          :disabled="isRunning"
          @click="emit('delete')"
          :class="[isRunning ? 'cursor-not-allowed' : 'hover:bg-red-500/50 cursor-pointer group']"
          class="flex justify-center items-center self-justify-end z-10 p-1 rounded-md transition-colors duration-300"
        >
          <Bin :class="isRunning ? 'fill-gray-800' : 'fill-black '" class="h-6 w-3" />
        </button>
      </div>
    </div>
    <Transition>
      <p
        v-if="error"
        class="box-tile__error-message text-xs text-center rounded-sm mx-2 absolute bottom-0 translate-y-full right-0 left-0"
      >
        {{ errorMessage }}
      </p>
    </Transition>
  </div>
</template>
<style scoped lang="scss">
.v-enter-active,
.v-leave-active {
  transition: opacity 0.3s ease;
}

.v-enter-from,
.v-leave-to {
  opacity: 0;
}

.blur-xxs {
  filter: blur(2px);
}
</style>
