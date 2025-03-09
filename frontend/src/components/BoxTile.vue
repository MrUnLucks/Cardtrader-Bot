<script setup lang="ts">
import { ref, defineProps, defineEmits, watch } from 'vue'
const props = defineProps<{ card: UserCard }>()
const emit = defineEmits<{
  (e: 'set-price', price: number): void
  (e: 'start'): void
}>()
const price = ref(props.card.price)
watch(price, () => {
  emit('set-price', price.value)
})
</script>
<template>
  <div
    class="p-2 rounded-lg border-gray-500 border-2 outline-gray-900 outline-2 border w-fit flex gap-2"
  >
    <p>
      {{ card.name }}
      <span>({{ card.expansion.name }})</span>
    </p>
    <input type="number" v-model="price" class="w-fit" />
    <svg
      @click="emit('start')"
      xmlns="http://www.w3.org/2000/svg"
      height="24px"
      viewBox="0 -960 960 960"
      width="24px"
    >
      <path
        d="M240-240v-480h80v480h-80Zm160 0 400-240-400-240v480Zm80-141v-198l165 99-165 99Zm0-99Z"
      />
    </svg>
  </div>
</template>
