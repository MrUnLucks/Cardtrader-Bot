<script setup lang="ts">
defineProps<{ isRunning: boolean }>()
</script>
<template>
  <svg
    width="20px"
    height="20px"
    :viewBox="isRunning ? '0 0 24 24' : '0 0 14 16'"
    xmlns="http://www.w3.org/2000/svg"
    class="fill-black w-4 h-4"
  >
    <path
      v-if="isRunning"
      d="M8 5V19M16 5V19"
      stroke="#000000"
      stroke-width="2"
      stroke-linecap="round"
      stroke-linejoin="round"
    />
    <path
      v-else
      d="m 2 2.5 v 11 c 0 1.5 1.269531 1.492188 1.269531 1.492188 h 0.128907 c 0.246093 0.003906 0.488281 -0.050782 0.699218 -0.171876 l 9.796875 -5.597656 c 0.433594 -0.242187 0.65625 -0.734375 0.65625 -1.226562 c 0 -0.492188 -0.222656 -0.984375 -0.65625 -1.222656 l -9.796875 -5.597657 c -0.210937 -0.121093 -0.453125 -0.175781 -0.699218 -0.175781 h -0.128907 s -1.269531 0 -1.269531 1.5 z m 0 0"
    />
  </svg>
</template>
