<script setup>
import { onMounted, reactive, ref, watch } from 'vue'
import { api } from '../api.js'
import { auth } from '../auth.js'
import TitleCard from '../components/TitleCard.vue'
import PaginationBar from '../components/PaginationBar.vue'

const filters = reactive({
  search: '',
  genre: '',
  type: '',
  sort: 'rating_desc',
  page: 1,
  page_size: 12,
})

const genres = ref([])
const result = ref({ items: [], total: 0 })
const watchlistIds = ref(new Set())
const loading = ref(false)
const error = ref('')

let debounceTimer = null

async function load() {
  loading.value = true
  error.value = ''
  try {
    const params = Object.fromEntries(
      Object.entries(filters).filter(([, v]) => v !== '' && v !== null)
    )
    result.value = await api.searchTitles(params)
  } catch (err) {
    error.value = err.message
  } finally {
    loading.value = false
  }
}

async function loadWatchlistIds() {
  if (!auth.isLoggedIn()) return
  try {
    const items = await api.getWatchlist()
    watchlistIds.value = new Set(items.map((i) => i.title.id))
  } catch {
    /* watchlist is optional context here */
  }
}

async function addToWatchlist(id) {
  try {
    await api.addToWatchlist(id)
    watchlistIds.value = new Set([...watchlistIds.value, id])
  } catch (err) {
    error.value = err.message
  }
}

async function removeFromWatchlist(id) {
  try {
    await api.removeFromWatchlist(id)
    const next = new Set(watchlistIds.value)
    next.delete(id)
    watchlistIds.value = next
  } catch (err) {
    error.value = err.message
  }
}

watch(
  () => [filters.genre, filters.type, filters.sort],
  () => {
    filters.page = 1
    load()
  }
)

watch(
  () => filters.search,
  () => {
    clearTimeout(debounceTimer)
    debounceTimer = setTimeout(() => {
      filters.page = 1
      load()
    }, 300)
  }
)

function changePage(page) {
  filters.page = page
  load()
}

onMounted(async () => {
  load()
  loadWatchlistIds()
  try {
    genres.value = await api.getGenres()
  } catch {
    /* genre dropdown just stays empty */
  }
})
</script>

<template>
  <section>
    <div class="controls">
      <input
        v-model="filters.search"
        type="search"
        placeholder="Search titles and descriptions"
        aria-label="Search catalog"
      />
      <select v-model="filters.genre" aria-label="Filter by genre">
        <option value="">All genres</option>
        <option v-for="g in genres" :key="g" :value="g">{{ g }}</option>
      </select>
      <select v-model="filters.type" aria-label="Filter by type">
        <option value="">Movies & shows</option>
        <option value="movie">Movies</option>
        <option value="show">Shows</option>
      </select>
      <select v-model="filters.sort" aria-label="Sort results">
        <option value="rating_desc">Top rated</option>
        <option value="year_desc">Newest first</option>
        <option value="year_asc">Oldest first</option>
        <option value="name_asc">A to Z</option>
      </select>
    </div>

    <p v-if="error" class="state error">{{ error }}</p>
    <p v-else-if="loading" class="state">Loading titles…</p>
    <p v-else-if="result.items.length === 0" class="state">
      No titles match these filters. Try clearing the search.
    </p>

    <div class="grid" v-else>
      <TitleCard
        v-for="t in result.items"
        :key="t.id"
        :title="t"
        :in-watchlist="watchlistIds.has(t.id)"
        :show-actions="auth.isLoggedIn()"
        @add="addToWatchlist"
        @remove="removeFromWatchlist"
      />
    </div>

    <PaginationBar
      :page="filters.page"
      :page-size="filters.page_size"
      :total="result.total"
      @change="changePage"
    />
  </section>
</template>
