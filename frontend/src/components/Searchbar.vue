<script setup lang="ts">
import { ref, computed } from 'vue'
import IconsAdd from '@/components/Icons/Add.vue'
import CancelIcon from '@/components/Icons/Cancel.vue'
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
  const link_url = `https://www.cardtrader.com/en/cards/${card.image_url.split('/')[card.image_url.split('/').length - 1].split('_')[1].split('.')[0]}`
  emit('select-card', { ...card, link_url })
}

const emit = defineEmits<{
  (e: 'select-card', card: Card): void
}>()
</script>
<template>
  <div class="w-full">
    <div class="relative">
      <input
        class="p-2 border-gray-500 border rounded-md w-full outline-0 pr-6"
        type="text"
        v-model="searchQuery"
        placeholder="Search for a card..."
      />
      <div class="searchbar__input-icon absolute right-3 top-1/2 -translate-y-1/2">
        <CancelIcon
          class="hover:cursor-pointer"
          @click="searchQuery = ''"
          v-if="searchQuery != ''"
        />
      </div>
    </div>
    <ul
      class="p-2 hide-scrollbar overflow-y-auto max-h-[85vh] w-full bg-gray-600 rounded-lg absolute z-100"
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
