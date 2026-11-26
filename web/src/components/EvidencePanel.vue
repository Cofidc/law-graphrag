<script setup>
import { computed } from 'vue'
import { INTENT_LABEL, ROLE_LABEL, RELATION_LABEL } from '../api.js'
import SubGraph from './SubGraph.vue'

const props = defineProps({ turn: Object })
const emit = defineEmits(['open'])

const retrieval = computed(() => props.turn?.retrieval || null)
const evidence = computed(() => retrieval.value?.evidence || [])
const byId = computed(() => new Map(evidence.value.map((e) => [e.id, e])))

const ROLE_TAG = { seed: 'primary', hybrid: 'success', expanded: 'warning', demoted: 'info' }

const controlLine = computed(() => {
  const c = retrieval.value?.control
  if (!c) return ''
  const v = (x) => (x == null ? '—' : x)
  return `种子 ${v(c.seeds)} · 度数上限 ${v(c.degree_cap)} · 证据预算 M=${v(c.budget)} · 扩展候选 ${v(c.candidates)} · 度数超限过滤 ${v(c.filtered_by_degree)} · 扩展拉入 ${v(c.expanded_in)}`
})

function roleText(e) {
  if (e.role === 'expanded') return `${ROLE_LABEL.expanded}（混合第 ${e.hybrid_rank ?? '?'} 名）`
  return ROLE_LABEL[e.role] || e.role
}

function refName(id) {
  const e = byId.value.get(id)
  return e ? `[${e.n}]` : id
}

function expandNote(e) {
  if (e.role !== 'expanded' || !e.seed_id) return ''
  const rel = e.relation ? RELATION_LABEL[e.relation] || e.relation : ''
  return `由种子 ${refName(e.seed_id)}${rel ? ` 经“${rel}”` : ''}扩展${e.layer ? `（第 ${e.layer} 层）` : ''}`
}
</script>

<template>
  <aside class="panel">
    <div class="head">证据与子图</div>
    <div v-if="!turn" class="hint">提问后在此显示检索证据与命中子图。</div>
    <div v-else-if="!retrieval" v-loading="true" class="hint loading">正在检索…</div>
    <div v-else class="content">
      <div class="row">
        <span class="k">意图：</span>
        <template v-if="retrieval.intents.length">
          <el-tag v-for="i in retrieval.intents" :key="i" size="small" effect="plain" class="tag">
            {{ INTENT_LABEL[i] || i }}
          </el-tag>
        </template>
        <span v-else class="muted">未识别</span>
        <el-tag v-if="retrieval.out_of_scope" size="small" type="danger" effect="plain" class="tag">可能超出范围</el-tag>
        <span v-if="retrieval.seconds != null" class="muted right">检索 {{ Number(retrieval.seconds).toFixed(2) }}s</span>
      </div>
      <div v-if="controlLine" class="control" :title="controlLine">{{ controlLine }}</div>

      <div class="section-title">证据 [1]～[{{ evidence.length }}]</div>
      <ul class="evidence">
        <li v-for="e in evidence" :key="e.id" :class="['ev', e.role]" @click="emit('open', e.id)">
          <span class="n">[{{ e.n }}]</span>
          <span class="cite" :title="e.cite">{{ e.cite }}</span>
          <el-tag size="small" :type="ROLE_TAG[e.role] || 'info'" effect="light" class="role">{{ roleText(e) }}</el-tag>
          <div v-if="expandNote(e)" class="note">{{ expandNote(e) }}</div>
          <div v-if="e.superseded_by.length" class="note">被 {{ e.superseded_by.map((id) => byId.get(id)?.cite || id).join("、") }} 取代</div>
        </li>
      </ul>

      <div class="section-title">命中子图</div>
      <SubGraph v-if="turn.graph" :graph="turn.graph" @open="emit('open', $event)" />
      <div v-else class="muted">暂无子图</div>
    </div>
  </aside>
</template>

<style scoped>
.panel {
  display: flex;
  flex-direction: column;
}
.head {
  padding: 12px 16px;
  font-weight: 600;
  border-bottom: 1px solid var(--c-border);
}
.hint {
  padding: 16px;
  color: #909399;
  font-size: 13px;
}
.hint.loading {
  min-height: 120px;
}
.content {
  flex: 1;
  overflow-y: auto;
  overflow-x: hidden;
  padding: 10px 16px 16px;
}
.row {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 4px;
  font-size: 13px;
}
.k {
  color: #606266;
}
.tag {
  margin: 0;
}
.muted {
  color: #909399;
  font-size: 12px;
}
.right {
  margin-left: auto;
}
.control {
  margin-top: 6px;
  font-size: 12px;
  color: #606266;
  background: #f4f4f5;
  border-radius: 4px;
  padding: 4px 8px;
  line-height: 1.6;
}
.section-title {
  margin: 12px 0 6px;
  font-weight: 600;
  font-size: 14px;
}
.evidence {
  list-style: none;
  margin: 0;
  padding: 0;
}
.ev {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 6px;
  padding: 5px 8px;
  border-left: 3px solid transparent;
  border-radius: 4px;
  cursor: pointer;
  font-size: 13px;
}
.ev:hover {
  background: #f5f7fa;
}
.ev.seed {
  border-left-color: var(--c-seed);
}
.ev.hybrid {
  border-left-color: var(--c-hybrid);
}
.ev.expanded {
  border-left-color: var(--c-expanded);
}
.ev.demoted {
  border-left-color: var(--c-demoted);
  color: #909399;
}
.n {
  font-weight: 600;
  color: var(--el-color-primary);
}
.cite {
  flex: 1;
  min-width: 0;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}
.role {
  flex: none;
}
.note {
  flex-basis: 100%;
  padding-left: 30px;
  font-size: 12px;
  color: #909399;
}
</style>
