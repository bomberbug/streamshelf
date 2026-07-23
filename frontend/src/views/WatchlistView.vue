<script setup>
import { onMounted, ref } from 'vue'
import { api } from '../api.js'
import TitleCard from '../components/TitleCard.vue'

const items = ref([])
const loading = ref(true)
const error = ref('')

async function load() {
  loading.value = true
  try {
    items.value = await api.getWatchlist()
  } catch (err) {
    error.value = err.message
  } finally {
    loading.value = false
  }
}

async function remove(titleId) {
  try {
    await api.removeFromWatchlist(titleId)
    items.value = items.value.filter((i) => i.title.id !== titleId)
  } catch (err) {
    error.value = err.message
  }
}

onMounted(load)
</script>

<template>
  <section>
    <h2>My Watchlist</h2>
    <p v-if="error" class="state error">{{ error }}</p>
    <p v-else-if="loading" class="state">Loading watchlist…</p>
    <p v-else-if="items.length === 0" class="state">
      Your shelf is empty — browse the catalog and add something to watch.
    </p>
    <div class="grid" v-else>
      <TitleCard
        v-for="item in items"
        :key="item.id"
        :title="item.title"
        :in-watchlist="true"
        @remove="remove"
      />
    </div>
  </section>
</template>
