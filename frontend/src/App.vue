<script setup>
import { useRouter } from 'vue-router'
import { auth } from './auth.js'

const router = useRouter()

function logout() {
  auth.clear()
  router.push({ name: 'catalog' })
}
</script>

<template>
  <nav class="nav">
    <div class="container nav-inner">
      <router-link to="/" class="brand">Stream<span class="tick">Shelf</span></router-link>
      <div class="nav-links">
        <router-link to="/">Catalog</router-link>
        <router-link to="/watchlist">My Watchlist</router-link>
        <template v-if="auth.isLoggedIn()">
          <span class="nav-user">{{ auth.state.email }}</span>
          <button class="ghost" @click="logout">Log out</button>
        </template>
        <router-link v-else to="/login">Log in</router-link>
      </div>
    </div>
  </nav>
  <main class="container">
    <router-view />
  </main>
</template>
