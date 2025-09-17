
<template>
  <div class="min-h-screen flex flex-col">
    <header class="p-4 border-b">My CMS</header>
    <main class="flex-1">
      <slot />
    </main>
    <footer class="p-4 border-t text-sm opacity-60">© {{ new Date().getFullYear() }}</footer>
  </div>
</template>
