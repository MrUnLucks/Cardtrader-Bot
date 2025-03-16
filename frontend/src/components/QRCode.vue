<script setup lang="ts">
import { ref } from 'vue'
import IconQrCode from './Icons/QrCode.vue'
import IconClose from './Icons/Close.vue'
import axios from 'axios'

let imageUrl = ref('')
let isOpen = ref(false)
const generateQrCode = async () => {
  isOpen.value = true
  if (imageUrl.value !== '') return
  const response = await axios.get('http://localhost:5000/api/generateQrCode', {
    responseType: 'blob', // Ensure the response is treated as a Blob
  })
  imageUrl.value = URL.createObjectURL(response.data)
}
</script>
<template>
  <div>
    <IconQrCode @click="generateQrCode" />
    <div
      :class="[isOpen ? '' : 'hidden']"
      class="qr-code__alpha-layer fixed inset-0"
      @click="isOpen = false"
    >
      <div
        class="flex flex-col justify-center items-center h-full bg-black/80 m-12 rounded-xl gap-3"
      >
        <button @click="isOpen = false" class="absolute top-13 right-13 cursor-pointer">
          <IconClose class="fill-white" />
        </button>
        <p class="qr-code__info-text">Scan this QR Code to link the Telegram bot to your cards</p>
        <img class="w-1/2" :src="imageUrl" alt="QR Code" />
      </div>
    </div>
  </div>
</template>
