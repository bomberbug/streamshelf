// Minimal auth store: token kept in module state (in-memory for the session).
import { reactive } from 'vue'

const state = reactive({ token: null, email: null })

export const auth = {
  state,
  isLoggedIn: () => Boolean(state.token),
  setSession(token, email) {
    state.token = token
    state.email = email
  },
  clear() {
    state.token = null
    state.email = null
  },
}
