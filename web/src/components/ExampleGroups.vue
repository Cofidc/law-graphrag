<script setup>
import { computed } from 'vue'

const props = defineProps({
  examples: { type: Array, required: true },
})
const emit = defineEmits(['select'])

const groups = computed(() => {
  const byGroup = new Map()
  for (const example of props.examples) {
    const group = byGroup.get(example.group) ?? []
    group.push(example)
    byGroup.set(example.group, group)
  }
  return [...byGroup]
})
</script>

<template>
  <div class="example-groups">
    <section
      v-for="[name, items] in groups"
      :key="name"
      class="example-group"
      :class="{ limitation: items.some((example) => example.limitation) }"
    >
      <h3>{{ name }}</h3>
      <el-tooltip
        v-for="example in items"
        :key="example.qid"
        placement="top"
        :trigger="['hover', 'focus']"
        :show-after="250"
      >
        <template #content>
          <div class="example-tooltip">
            <div>{{ example.question }}</div>
            <div v-if="example.limitation" class="limitation-note">局限说明：{{ example.limitation }}</div>
          </div>
        </template>
        <button type="button" class="example-card" @click="emit('select', example.question)">
          {{ example.title }}
        </button>
      </el-tooltip>
    </section>
  </div>
</template>

<style scoped>
.example-groups {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 20px 16px;
}
.example-group {
  display: grid;
  align-content: start;
  gap: 8px;
  min-width: 0;
}
h3 {
  margin: 0;
  padding-left: 8px;
  border-left: 3px solid var(--c-ink);
  font-size: 13px;
  font-weight: 600;
  line-height: 1.3;
  color: var(--c-ink);
}
.example-card {
  width: 100%;
  min-height: 40px;
  padding: 8px 12px;
  border: 1px solid var(--c-border);
  border-radius: 4px;
  background: var(--c-surface);
  color: var(--c-text);
  text-align: left;
  font: inherit;
  font-size: 14px;
  line-height: 1.5;
  cursor: pointer;
  overflow-wrap: anywhere;
  transition: border-color 0.15s, background-color 0.15s, color 0.15s;
}
.example-card:hover,
.example-card:focus-visible {
  border-color: var(--c-primary);
  background: var(--c-primary-soft);
  color: var(--c-primary);
}
.limitation {
  grid-column: 1 / -1;
  grid-template-columns: subgrid;
}
.limitation h3 {
  grid-column: 1 / -1;
  border-left-color: var(--c-expanded);
  color: var(--c-amber);
}
.limitation .example-card {
  background: var(--c-amber-soft);
  border-color: var(--c-amber-line);
  border-style: dashed;
  color: var(--c-amber);
}
.limitation .example-card:hover,
.limitation .example-card:focus-visible {
  background: #faeccc;
  border-color: var(--c-expanded);
  border-style: solid;
  color: #7a4708;
}
.example-tooltip {
  max-width: min(400px, calc(100vw - 40px));
  line-height: 1.6;
  overflow-wrap: anywhere;
}
.limitation-note {
  margin-top: 6px;
  color: #ffd98f;
}
</style>
