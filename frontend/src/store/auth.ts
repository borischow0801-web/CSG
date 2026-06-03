import { create } from 'zustand'

type AuthState = {
  isAuthed: boolean
  accessToken: string | null
  setToken: (token: string | null) => void
  logout: () => void
}

export const useAuthStore = create<AuthState>((set) => ({
  isAuthed: false,
  accessToken: null,
  setToken: (token) => set({ accessToken: token, isAuthed: Boolean(token) }),
  logout: () => set({ accessToken: null, isAuthed: false }),
}))

