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
  gap: 16px 14px;
}
.example-group {
  display: grid;
  align-content: start;
  gap: 6px;
  min-width: 0;
}
h3 {
  margin: 0 0 2px;
  font-size: 13px;
  color: #465b73;
}
.example-card {
  width: 100%;
  min-height: 36px;
  padding: 7px 10px;
  border: 1px solid #d7e1ed;
  border-radius: 6px;
  background: #fff;
  color: #264566;
  text-align: left;
  font: inherit;
  font-size: 14px;
  line-height: 1.5;
  cursor: pointer;
  overflow-wrap: anywhere;
}
.example-card:hover,
.example-card:focus-visible {
  border-color: #7fa5d2;
  background: #edf5ff;
}
.limitation {
  grid-column: 1 / -1;
  grid-template-columns: subgrid;
}
.limitation h3 {
  grid-column: 1 / -1;
  color: #8a571a;
}
.limitation .example-card {
  background: #fff8eb;
  border-color: #efdbb8;
  color: #815319;
}
.limitation .example-card:hover,
.limitation .example-card:focus-visible {
  background: #ffefd0;
  border-color: #c89550;
}
.example-tooltip {
  max-width: min(400px, calc(100vw - 40px));
  line-height: 1.6;
  overflow-wrap: anywhere;
}
.limitation-note {
  margin-top: 6px;
  color: #ffdb9d;
}
</style>
