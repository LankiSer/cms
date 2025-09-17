
export async function usePageMeta(slugOrId: string, site?: string, region?: string) {
  const config = useRuntimeConfig()
  const api = useApi()
  const _site = site || config.public.site
  const _region = region || config.public.region
  return await api.get(`/pages/${slugOrId}`, { site: _site, region: _region })
}
