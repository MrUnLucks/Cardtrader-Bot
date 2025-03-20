<script setup lang="ts">
import { ref } from 'vue'
import IconQrCode from './Icons/QrCode.vue'
import IconsArrowUp from './Icons/ArrowUp.vue'
import axios from 'axios'

let imageUrl = ref('')
let isOpen = ref(false)
let isLoading = ref(false)

const generateQrCode = async () => {
  isOpen.value = true
  if (imageUrl.value !== '') return
  const response = await axios.get('http://localhost:5000/api/generateQrCode', {
    responseType: 'blob', // Ensure the response is treated as a Blob
  })
  imageUrl.value = URL.createObjectURL(response.data)
}

const registerAuthToken = async () => {
  isLoading.value = true
  const response = await axios.post('http://localhost:5000/api/registerToken')
  if (response.status === 200) {
  } else {
    console.error('Failed to register token')
    //TODO: Error handling
  }
  isLoading.value = false
}
</script>
<template>
  <div>
    <div
      class="qr-code__button hover:-translate-y-4 hover:cursor-pointer transition-all duration-300 relative h-10 w-10"
      @click="generateQrCode"
    >
      <IconQrCode class="h-full w-full" />
      <IconsArrowUp class="absolute h-6 w-full" />
    </div>
    <div
      :class="[isOpen ? '' : 'translate-y-full']"
      class="qr-code__alpha-layer fixed inset-0 transition-all duration-300"
    >
      <div
        class="flex flex-col justify-center items-center h-full backdrop-blur-lg border border-gray-800 m-20 rounded-xl gap-3 p-2 z-50"
      >
        <button @click="isOpen = false" class="absolute top-0 cursor-pointer">
          <IconsArrowUp
            class="fill-white rotate-180 hover:translate-y-1 transition-all duration-300"
          />
        </button>
        <p class="qr-code__info-text text-center text-sm flex flex-col">
          <span> Scan this QR Code to link the Telegram bot to your cards. </span>
          <span> After sending the "/start" command click the button below </span>
        </p>
        <button
          @click="registerAuthToken"
          class="rounded-lg bg-emerald-500 p-2 hover:cursor-pointer"
        >
          Link Bot!
        </button>
        <img class="max-w-[20vw]" :src="imageUrl" alt="QR Code" />
      </div>
    </div>
  </div>
</template>
