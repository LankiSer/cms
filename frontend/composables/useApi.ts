
export function useApi() {
  const config = useRuntimeConfig()
  const apiBase = config.public.apiBase
  return {
    async get(path: string, params: Record<string, any> = {}) {
      const url = `${apiBase}${path}`
      return await $fetch(url, { params })
    }
  }
}
