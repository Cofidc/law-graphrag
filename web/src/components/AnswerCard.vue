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

        <div class="disclaimer">⚠ 本回答仅供参考，不构成法律意见</div>

        <div v-if="turn.done" class="stats">
          首句 {{ sec(turn.done.first_sentence_seconds) }} · 总 {{ sec(turn.done.total_seconds) }} ·
          {{ turn.done.cache_hit === true ? '缓存命中' : turn.done.cache_hit === false ? '实时生成' : '缓存未知' }}
          <template v-if="turn.done.regenerated"> · 已重新生成一次</template>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.card {
  background: #fff;
  border: 1px solid var(--c-border);
  border-radius: 8px;
  padding: 14px 16px;
  margin-bottom: 14px;
  cursor: default;
  transition: border-color 0.2s;
}
.card.active {
  border-color: var(--el-color-primary-light-5);
  box-shadow: 0 1px 6px rgba(64, 158, 255, 0.12);
}
.q,
.a {
  display: flex;
  gap: 10px;
  align-items: flex-start;
  min-width: 0;
}
.q {
  margin-bottom: 12px;
  font-weight: 600;
}
.q .text {
  flex: 1;
  min-width: 0;
  word-break: break-all;
  line-height: 24px;
}
.who {
  flex: none;
  width: 24px;
  height: 24px;
  line-height: 24px;
  border-radius: 50%;
  text-align: center;
  font-size: 13px;
  color: #fff;
  background: #909399;
}
.who.ans {
  background: #1f3a5f;
}
.body {
  flex: 1;
  min-width: 0;
}
.answer {
  line-height: 1.9;
  font-size: 15px;
  word-break: break-all;
}
.answer.refusal {
  background: #fdf6e3;
  border: 1px solid #f3d19e;
  border-radius: 6px;
  padding: 10px 14px;
}
.block {
  margin-bottom: 8px;
}
.muted {
  color: #909399;
  font-size: 14px;
  line-height: 24px;
}
.cursor {
  color: var(--el-color-primary);
  animation: blink 1s steps(1) infinite;
}
@keyframes blink {
  50% {
    opacity: 0;
  }
}
.refs {
  margin-top: 8px;
  font-size: 13px;
  line-height: 1.8;
}
.refs.plain {
  margin-top: 4px;
}
.refs-title {
  color: #8a6d3b;
}
.ref {
  display: inline-block;
  margin-right: 12px;
}
.disclaimer {
  margin-top: 10px;
  font-size: 12px;
  color: #b88230;
}
.stats {
  margin-top: 4px;
  font-size: 12px;
  color: #909399;
}
</style>
