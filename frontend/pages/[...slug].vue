
<script setup lang="ts">
import { resolveBlock } from '~/utils/blockRegistry'

const route = useRoute()
const slugPath = Array.isArray(route.params.slug) ? route.params.slug.join('/') : (route.params.slug || 'home')
const api = useApi()
const config = useRuntimeConfig()

const page = await usePageMeta(slugPath as string)

// Breadcrumbs
const breadcrumbs:any = await api.get(`/breadcrumbs/${slugPath}`, { site: config.public.site })
useHead({
  title: page?.seo?.title || page?.title,
  meta: [{ name: 'description', content: page?.seo?.description || '' }]
})
</script>

<template>
  <div>
    <Breadcrumbs :items="breadcrumbs" />
    <component
      v-for="(blk, i) in page.blocks"
      :is="resolveBlock(blk.component)"
      :key="blk.key + i"
      :props="blk.props"
    />
  </div>
</template>
