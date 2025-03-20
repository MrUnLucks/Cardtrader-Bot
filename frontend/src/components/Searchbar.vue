<script setup lang="ts">
import { ref, computed } from 'vue'
import IconsAdd from '@/components/Icons/Add.vue'
import cardJSON from '@/assets/cards.json'

const searchQuery = ref('')
const cardsData = cardJSON as Card[]
const cards = ref(cardsData)

const isHidden = computed(() => searchQuery.value.length < 3)

const filteredCards = computed(() => {
  if (isHidden.value) return
  return cards.value.filter((card) =>
    card.name.toLowerCase().includes(searchQuery.value.toLowerCase()),
  )
})

const selectCard = (card: Card) => {
  searchQuery.value = ''
  emit('select-card', card)
}

const emit = defineEmits<{
  (e: 'select-card', card: Card): void
}>()
</script>
<template>
  <div class="w-full">
    <input
      class="p-2 border-gray-500 border rounded-md w-full outline-0"
      type="text"
      v-model="searchQuery"
      placeholder="Search for a card..."
    />
    <ul
      class="p-2 overflow-y-auto hide-scrollbar bg-gray-600 rounded-lg absolute z-100"
      :class="[isHidden ? 'hidden' : '']"
    >
      <li
        class="cursor-pointer p-1 px-2 hover:bg-gray-700 rounded-sm group"
        v-for="card in filteredCards"
        :key="card.id"
        @click="selectCard(card)"
      >
        <div class="flex justify-between items-center">
          <div>
            <p>{{ card.name }}</p>
            <p class="italic text-sm">{{ card.expansion.name }}</p>
          </div>
          <IconsAdd class="w-4 h-4 mr-2 group-hover:block hidden" />
        </div>
      </li>
    </ul>
  </div>
</template>
<style>
.hide-scrollbar::-webkit-scrollbar {
  display: none;
}
</style>
