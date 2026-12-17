<template>
  <section class="card section-panel">
    <div class="section-header">
      <div>
        <div class="section-title">{{ title }}</div>
        <div v-if="description" class="section-description">{{ description }}</div>
      </div>
      <slot name="actions" />
    </div>
    <slot />
  </section>
</template>

<script setup lang="ts">
defineProps<{
  title: string;
  description?: string;
}>();
</script>

