<script setup>
import { computed } from 'vue'
import { sentenceSegments } from '../citations.js'

const props = defineProps({
  sentence: { type: Object, required: true },
  evidence: { type: Array, default: () => [] },
})
const emit = defineEmits(['cite'])

const segs = computed(() => sentenceSegments(props.sentence.text, props.sentence.citations, props.evidence))
</script>

<template>
  <span>
    <template v-for="(s, i) in segs" :key="i">
      <template v-if="s.type === 'text'">{{ s.text }}</template>
      <span v-else class="cite">
        <template v-for="(p, j) in s.parts" :key="j">
          <button
            v-if="p.item"
            type="button"
            class="cite-link"
            :title="`查看第 ${p.item.n} 条证据原文`"
            @click.stop="emit('cite', p.item.id)"
          >{{ p.text }}</button>
          <template v-else>{{ p.text }}</template>
        </template>
      </span>
    </template>
  </span>
</template>

<style scoped>
.cite {
  white-space: nowrap;
}
.cite-link {
  appearance: none;
  border: 0;
  background: none;
  font: inherit;
  font-weight: 600;
}
</style>
