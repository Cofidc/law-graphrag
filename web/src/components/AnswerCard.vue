<script setup>
import { computed } from 'vue'
import CitedText from './CitedText.vue'

const props = defineProps({
  turn: { type: Object, required: true },
  active: Boolean,
})
const emit = defineEmits(['cite', 'click'])

const evidence = computed(() => props.turn.retrieval?.evidence || [])
const kind = computed(() => props.turn.done?.kind)
const streaming = computed(() => ['retrieving', 'generating'].includes(props.turn.status))

function sec(v) {
  return v == null ? '—' : `${Number(v).toFixed(2)}s`
}
</script>

<template>
  <div class="card" :class="{ active }" @click="emit('click')">
    <div class="q">
      <span class="who">问</span>
      <span class="text">{{ turn.question }}</span>
      <el-tag v-if="turn.fromHistory" size="small" type="info" effect="plain">历史记录</el-tag>
    </div>
    <div class="a">
      <span class="who ans">答</span>
      <div class="body">
        <div v-if="turn.status === 'retrieving'" class="muted">正在检索相关法条…</div>

        <el-alert
          v-if="turn.resetting"
          type="warning"
          :closable="false"
          show-icon
          title="引用核对未通过，正在重新生成"
          class="block"
        />

        <el-alert
          v-if="turn.status === 'error'"
          type="error"
          :closable="false"
          show-icon
          title="生成服务不可用，以下为检索到的相关法条"
          :description="turn.error || ''"
          class="block"
        />

        <div v-if="kind === 'partial'" class="block">
          <el-tag type="warning" effect="dark" size="small">部分问题依据不足</el-tag>
        </div>

        <div v-if="turn.sentences.length" class="answer" :class="{ refusal: kind === 'refusal' }">
          <template v-for="(s, i) in turn.sentences" :key="i">
            <CitedText :sentence="s" :evidence="evidence" @cite="emit('cite', $event)" />
          </template>
          <span v-if="streaming && turn.status === 'generating'" class="cursor">▍</span>
          <div v-if="kind === 'refusal' && evidence.length" class="refs">
            <div class="refs-title">参考条文：</div>
            <span v-for="e in evidence" :key="e.id" class="ref">
              <a class="cite-link" @click.stop="emit('cite', e.id)">[{{ e.n }}] {{ e.cite }}</a>
            </span>
          </div>
        </div>
        <div v-else-if="turn.status === 'generating' && !turn.resetting" class="muted">正在生成回答…</div>

        <div v-if="turn.status === 'error' && evidence.length" class="refs plain">
          <span v-for="e in evidence" :key="e.id" class="ref">
            <a class="cite-link" @click.stop="emit('cite', e.id)">[{{ e.n }}] {{ e.cite }}</a>
          </span>
        </div>

        <div v-if="turn.status === 'aborted'" class="muted">已中断。</div>

        <div class="foot">
          <div class="disclaimer">⚠ 本回答仅供参考，不构成法律意见</div>

          <div v-if="turn.done" class="stats">
            首句 {{ sec(turn.done.first_sentence_seconds) }} · 总 {{ sec(turn.done.total_seconds) }} ·
            {{ turn.done.cache_hit === true ? '缓存命中' : turn.done.cache_hit === false ? '实时生成' : '缓存未知' }}
            <template v-if="turn.done.regenerated"> · 已重新生成一次</template>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.card {
  background: var(--c-surface);
  border: 1px solid var(--c-border);
  border-left: 3px solid var(--c-border);
  border-radius: 4px;
  padding: 20px 24px 16px 21px;
  margin-bottom: 16px;
  cursor: default;
  transition: border-color 0.2s;
}
.card.active {
  border-left-color: var(--c-primary);
}
.q,
.a {
  display: flex;
  gap: 14px;
  align-items: flex-start;
  min-width: 0;
}
.q {
  padding-bottom: 14px;
  margin-bottom: 14px;
  border-bottom: 1px dashed var(--c-border);
  font-weight: 600;
  color: var(--c-ink);
}
.q .text {
  flex: 1;
  min-width: 0;
  word-break: break-all;
  font-size: 16px;
  line-height: 28px;
}
.q :deep(.el-tag) {
  margin-top: 3px;
}
.who {
  flex: none;
  width: 28px;
  height: 28px;
  display: grid;
  place-items: center;
  border: 1.5px solid var(--c-ink);
  border-radius: 3px;
  font-family: var(--font-serif);
  font-size: 15px;
  font-weight: 700;
  color: var(--c-ink);
  background: var(--c-surface);
}
.who.ans {
  background: var(--c-ink);
  color: #fff;
}
.body {
  flex: 1;
  min-width: 0;
}
.answer {
  font-family: var(--font-serif);
  font-size: 16.5px;
  line-height: 2;
  color: var(--c-text);
  word-break: break-all;
  margin-top: -2px;
}
.answer :deep(.cite-link) {
  font-family: var(--font-sans);
  font-size: 0.86em;
  color: var(--c-primary);
  padding: 0 1px;
}
.answer.refusal {
  margin-top: 0;
  background: var(--c-amber-soft);
  border: 1px solid var(--c-amber-line);
  border-left: 3px solid var(--c-expanded);
  border-radius: 4px;
  padding: 10px 16px;
}
.block {
  margin-bottom: 10px;
}
.muted {
  color: var(--c-muted);
  font-size: 14px;
  line-height: 28px;
}
.cursor {
  color: var(--c-primary);
  animation: blink 1s steps(1) infinite;
}
@keyframes blink {
  50% {
    opacity: 0;
  }
}
.refs {
  margin-top: 8px;
  padding-top: 6px;
  border-top: 1px dashed var(--c-amber-line);
  font-family: var(--font-sans);
  font-size: 13px;
  line-height: 1.9;
}
.refs.plain {
  margin-top: 4px;
  padding-top: 0;
  border-top: 0;
}
.refs-title {
  color: var(--c-amber);
  font-weight: 600;
}
.ref {
  display: inline-block;
  margin-right: 14px;
}
.foot {
  display: flex;
  flex-wrap: wrap;
  align-items: baseline;
  justify-content: space-between;
  gap: 4px 16px;
  margin-top: 14px;
  padding-top: 10px;
  border-top: 1px solid var(--c-rule);
  font-size: 12.5px;
}
.disclaimer {
  color: var(--c-amber);
}
.stats {
  color: var(--c-muted);
  font-variant-numeric: tabular-nums;
}
</style>
