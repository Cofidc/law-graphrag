<script setup>
defineProps({
  user: Object,
  items: { type: Array, default: () => [] },
  loading: Boolean,
  activeId: [Number, String],
})
const emit = defineEmits(['open', 'remove', 'login', 'new-conversation'])

const KIND = { answer: '回答', partial: '部分', refusal: '拒答' }
const KIND_TYPE = { answer: 'success', partial: 'warning', refusal: 'info' }

function fmt(t) {
  if (!t) return ''
  const d = new Date(t)
  if (isNaN(d)) return String(t)
  const p = (n) => String(n).padStart(2, '0')
  return `${p(d.getMonth() + 1)}-${p(d.getDate())} ${p(d.getHours())}:${p(d.getMinutes())}`
}
</script>

<template>
  <aside class="history">
    <div class="head">
      <span>历史记录</span>
      <el-button size="small" type="primary" plain @click="emit('new-conversation')">
        <span class="new-icon" aria-hidden="true">＋</span>新对话
      </el-button>
    </div>
    <div v-if="!user" class="hint">
      登录后保存历史
      <el-button link type="primary" @click="emit('login')">去登录</el-button>
    </div>
    <div v-else v-loading="loading" class="list">
      <div v-if="!items.length" class="hint">暂无记录</div>
      <div
        v-for="h in items"
        :key="h.id"
        class="item"
        :class="{ active: h.id === activeId }"
        :title="h.question"
        @click="emit('open', h.id)"
      >
        <div class="q">{{ h.question }}</div>
        <div class="meta">
          <el-tag size="small" :type="KIND_TYPE[h.kind] || 'info'" effect="plain">{{ KIND[h.kind] || h.kind }}</el-tag>
          <span class="time">{{ fmt(h.created_at) }}</span>
          <el-button class="del" link type="danger" size="small" @click.stop="emit('remove', h.id)">删除</el-button>
        </div>
      </div>
    </div>
  </aside>
</template>

<style scoped>
.history {
  display: flex;
  flex-direction: column;
}
.head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  height: 52px;
  padding: 0 14px 0 16px;
  font-weight: 600;
  font-size: 15px;
  color: var(--c-ink);
  border-bottom: 1px solid var(--c-border);
}
.head .el-button {
  font-weight: 500;
}
.new-icon {
  margin-right: 3px;
}
.hint {
  padding: 16px;
  color: var(--c-muted);
  font-size: 13px;
  line-height: 1.8;
}
.list {
  flex: 1;
  overflow-y: auto;
  overflow-x: hidden;
  min-height: 60px;
  padding: 6px 0;
}
.item {
  margin: 0 8px 2px;
  padding: 9px 10px 8px 11px;
  border-left: 3px solid transparent;
  border-radius: 3px;
  cursor: pointer;
}
.item:hover {
  background: #e9edf2;
}
.item.active {
  background: var(--c-surface);
  border-left-color: var(--c-primary);
  box-shadow: 0 0 0 1px var(--c-border);
}
.q {
  font-size: 13px;
  line-height: 1.55;
  color: var(--c-text);
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
  word-break: break-all;
}
.item.active .q {
  color: var(--c-ink);
  font-weight: 600;
}
.meta {
  margin-top: 5px;
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 12px;
  color: var(--c-faint);
}
.time {
  flex: 1;
  white-space: nowrap;
  font-variant-numeric: tabular-nums;
}
.del {
  padding: 0;
  opacity: 0.75;
}
.item:hover .del,
.del:focus-visible {
  opacity: 1;
}
</style>
