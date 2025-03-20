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
  (e: 'set-properties', properties: UserProperties): void
  (e: 'start'): void
  (e: 'pause'): void
  (e: 'delete'): void
}>()

const price = ref(props.card.price)
const condition = ref<Condition>(props.card.condition || 'Any Condition')
const language = ref<Language>(props.card.language || 'Any')

const conditionOptions = [
  'Any Condition',
  'Near Mint',
  'Slightly Played',
  'Moderately Played',
  'Played',
]
const conditionColors = ['#464c4e', '#567517', '#818801', '#9e7100', '#722505']
const languageOptions = [
  { label: 'Any', value: 'any' },
  { label: 'En', value: 'en' },
  { label: 'It', value: 'it' },
] as const

watchDebounced(
  [price, condition, language],
  () => {
    emit('set-properties', {
      price: price.value,
      condition: condition.value,
      language: language.value,
    })
  },
  { debounce: 5000, maxWait: 3000 },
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
    <div class="box-tile__paragraphs-container p-2 flex gap-4 w-full">
      <img class="w-fit h-38 rounded-md z-10 no-select" :src="card.image_url" />

      <div class="box-tile__name_set_price flex flex-col gap-1 grow max-w-[162px]">
        <a
          class="z-10 hover:underline hover:cursor-pointer"
          :href="`https://www.cardtrader.com/en/cards/${card.image_url.split('/')[card.image_url.split('/').length - 1].split('_')[1].split('.')[0]}`"
          target="_blank"
        >
          <p class="truncate">
            {{ card.name }}
          </p>
        </a>
        <p class="italic text-sm text-cyan-200 z-10 truncate">{{ card.expansion.name }}</p>
        <div class="flex gap-2 z-10 items-center mt-4">
          <div class="w-[90px] relative no-select">
            <input
              type="text"
              v-model="price"
              class="w-full p-2 pr-5 border border-gray-400 rounded-sm outline-0 z-10"
              :class="[isRunning ? 'text-gray-500 cursor-not-allowed' : '']"
              :disabled="isRunning"
            />
            <p class="absolute top-1/2 right-0 -translate-y-1/2 mr-2 text-gray-500">€</p>
          </div>
          <select
            v-model="language"
            class="grow p-1 outline-0 border border-gray-400 rounded-md h-10 z-10;"
          >
            <option
              v-for="lang in languageOptions"
              :value="lang.value"
              class="text-black bg-transparent opacity-50"
            >
              {{ lang.label }}
            </option>
          </select>
        </div>
        <select
          class="p-1 outline-0 border border-gray-400 rounded-md h-10 z-10"
          name="condition"
          id="condition"
          v-model="condition"
        >
          <option
            class="text-black opacity-50"
            :class="`bg-[${conditionColors[index]}]`"
            v-for="(condition, index) in conditionOptions"
            :value="condition"
          >
            {{ condition }}
          </option>
        </select>
      </div>
      <div class="box-tile__icons-container flex flex-col gap-2 items-center justify-between">
        <button
          @click="clickHandler"
          class="cursor-pointer h-full w-full self-center items-center flex justify-center z-10 rounded-lg group"
        >
          <PlayPause
            class="h-8 w-8 fill-white transition-colors duration-300"
            :is-running="isRunning"
            :class="[isRunning ? '' : 'group-hover:fill-green-300/70']"
          />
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
    <div
      class="box-tile__background-image overflow-hidden z-0 absolute inset-0 rounded-lg no-select"
    >
      <img
        :src="card.image_url"
        class="opacity-50 scale-250 translate-y-1/30 translate-x-1/2 blur-xxs"
      />
    </div>
    <div
      class="box-tile__background-drop absolute inset-0 transition-all duration-1000"
      :class="[isLoading ? 'bg-orange-300/30' : isRunning ? 'bg-green-300/30' : 'bg-red-400/30']"
    />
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

.no-select {
  -moz-user-select: none;
  -khtml-user-select: none;
  -webkit-user-select: none;
  -ms-user-select: none;
  user-select: none;
}
</style>
