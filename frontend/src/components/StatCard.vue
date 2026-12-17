<template>
  <section class="card stat-card">
    <div class="card-label">{{ label }}</div>
    <div class="stat-value">{{ value }}</div>
    <div class="card-hint">{{ hint }}</div>
  </section>
</template>

<script setup lang="ts">
defineProps<{
  label: string;
  value: string | number;
  hint: string;
}>();
</script>

