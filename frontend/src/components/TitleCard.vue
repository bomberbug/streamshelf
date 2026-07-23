<script setup>
defineProps({
  title: { type: Object, required: true },
  inWatchlist: { type: Boolean, default: false },
  showActions: { type: Boolean, default: true },
})
defineEmits(['add', 'remove'])
</script>

<template>
  <article class="card">
    <h3>{{ title.name }}</h3>
    <div class="meta">
      <span>{{ title.type === 'movie' ? 'Movie' : 'Show' }}</span>
      <span>{{ title.genre }}</span>
      <span>{{ title.release_year }}</span>
      <span class="rating">★ {{ title.rating.toFixed(1) }}</span>
    </div>
    <p>{{ title.description }}</p>
    <footer v-if="showActions">
      <button v-if="!inWatchlist" class="primary" @click="$emit('add', title.id)">
        Add to watchlist
      </button>
      <button v-else class="danger-ghost" @click="$emit('remove', title.id)">
        Remove from watchlist
      </button>
    </footer>
  </article>
</template>
