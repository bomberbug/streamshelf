<script setup>
import { computed } from 'vue'

const props = defineProps({
  page: { type: Number, required: true },
  pageSize: { type: Number, required: true },
  total: { type: Number, required: true },
})
defineEmits(['change'])

const lastPage = computed(() => Math.max(1, Math.ceil(props.total / props.pageSize)))
</script>

<template>
  <div class="pager" v-if="total > pageSize">
    <button class="ghost" :disabled="page <= 1" @click="$emit('change', page - 1)">
      Previous
    </button>
    <span>Page {{ page }} of {{ lastPage }}</span>
    <button class="ghost" :disabled="page >= lastPage" @click="$emit('change', page + 1)">
      Next
    </button>
  </div>
</template>
