<script setup>
import { ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { api } from '../api.js'
import { auth } from '../auth.js'

const route = useRoute()
const router = useRouter()

const mode = ref('login') // 'login' | 'register'
const email = ref('')
const password = ref('')
const error = ref('')
const busy = ref(false)

async function submit() {
  error.value = ''
  busy.value = true
  try {
    const call = mode.value === 'login' ? api.login : api.register
    const { access_token } = await call(email.value, password.value)
    auth.setSession(access_token, email.value)
    router.push(route.query.redirect || { name: 'catalog' })
  } catch (err) {
    error.value = err.message
  } finally {
    busy.value = false
  }
}
</script>

<template>
  <div class="auth-card">
    <h2>{{ mode === 'login' ? 'Log in' : 'Create account' }}</h2>
    <p class="hint">Watchlists are saved to your account.</p>
    <input v-model="email" type="email" placeholder="Email" aria-label="Email" />
    <input
      v-model="password"
      type="password"
      placeholder="Password (8+ characters)"
      aria-label="Password"
      @keyup.enter="submit"
    />
    <p v-if="error" class="error" style="margin: 0; font-size: 0.85rem">{{ error }}</p>
    <button class="primary" :disabled="busy || !email || !password" @click="submit">
      {{ mode === 'login' ? 'Log in' : 'Register' }}
    </button>
    <p class="switch">
      <template v-if="mode === 'login'">
        New here? <a @click="mode = 'register'">Create an account</a>
      </template>
      <template v-else>
        Already registered? <a @click="mode = 'login'">Log in</a>
      </template>
    </p>
  </div>
</template>
