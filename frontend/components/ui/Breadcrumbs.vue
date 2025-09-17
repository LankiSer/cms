
<script setup lang="ts">
const props = defineProps<{ items: { title: string; slug: string }[] }>()
</script>

<template>
  <nav aria-label="Breadcrumbs" class="text-sm p-2">
    <ol class="flex gap-2">
      <li><NuxtLink to="/">Home</NuxtLink></li>
      <li v-for="(item, idx) in props.items" :key="idx" class="flex gap-2">
        <span>/</span>
        <NuxtLink :to="`/${item.slug}`">{{ item.title }}</NuxtLink>
      </li>
    </ol>
  </nav>
</template>
