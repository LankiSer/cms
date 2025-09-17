
<script setup lang="ts">
/**
 * Receives `props` from the page_blocks.props payload.
 */
const props = defineProps<{ props?: any }>()
</script>

<template>
  <section class="p-8 border rounded-xl my-6">
    <h1 class="text-3xl font-bold">{{ props?.props?.headline }}</h1>
    <p class="opacity-80">{{ props?.props?.subheadline }}</p>
    <img v-if="props?.props?.image" :src="props.props.image" class="my-4 max-w-full" />
    <button v-if="props?.props?.cta" class="px-4 py-2 border rounded">{{ props.props.cta }}</button>
  </section>
</template>
