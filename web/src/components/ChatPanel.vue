<script setup>
import { ref, watch, nextTick } from 'vue'
import AnswerCard from './AnswerCard.vue'

const props = defineProps({
  examples: { type: Array, default: () => [] },
  turns: { type: Array, default: () => [] },
  activeIndex: Number,
  busy: Boolean,
})
const emit = defineEmits(['ask', 'stop', 'select', 'cite'])

const input = ref('')
const scroller = ref(null)

function submit(q) {
  const text = (q ?? input.value).trim()
  if (!text) return
  emit('ask', text)
  input.value = ''
}

function onKey(e) {
  if (e.key === 'Enter' && !e.shiftKey && !e.isComposing) {
    e.preventDefault()
    submit()
  }
}

// 新内容出现时滚到底
watch(
  () => {
    const t = props.turns[props.turns.length - 1]
    return [props.turns.length, t?.sentences.length, t?.status]
  },
  async () => {
    await nextTick()
    const el = scroller.value
    if (el) el.scrollTop = el.scrollHeight
  },
)
</script>

<template>
  <section class="chat">
    <div class="examples">
      <span class="label">示例题：</span>
      <template v-for="ex in examples" :key="ex.qid">
        <el-tooltip v-if="ex.limitation" placement="bottom" :content="`局限示例：${ex.limitation}`" :show-after="200">
          <el-button size="small" type="warning" plain :disabled="busy" @click="submit(ex.question)">
            {{ ex.question }}
          </el-button>
        </el-tooltip>
        <el-button v-else size="small" type="primary" plain :disabled="busy" :title="ex.type" @click="submit(ex.question)">
          {{ ex.question }}
        </el-button>
      </template>
    </div>
    <div ref="scroller" class="turns">
      <div v-if="!turns.length" class="empty">
        输入劳动争议相关问题，或点击上方示例题。回答中的 [n] 可点击查看法条原文。
      </div>
      <AnswerCard
        v-for="(t, i) in turns"
        :key="i"
        :turn="t"
        :active="i === activeIndex"
        @click="emit('select', i)"
        @cite="emit('cite', $event)"
      />
    </div>
    <div class="composer">
      <el-input
        v-model="input"
        type="textarea"
        :autosize="{ minRows: 2, maxRows: 4 }"
        resize="none"
        maxlength="500"
        placeholder="请输入问题，Enter 提问，Shift+Enter 换行"
        @keydown="onKey"
      />
      <div class="actions">
        <el-button v-if="busy" type="danger" plain @click="emit('stop')">停止</el-button>
        <el-button type="primary" :disabled="!input.trim()" @click="submit()">提问</el-button>
      </div>
    </div>
  </section>
</template>

<style scoped>
.chat {
  display: flex;
  flex-direction: column;
}
.examples {
  padding: 10px 16px;
  border-bottom: 1px solid var(--c-border);
  background: #fff;
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  align-items: center;
  max-height: 120px;
  overflow-y: auto;
}
.examples .el-button {
  margin: 0;
  max-width: 100%;
}
.examples .el-button :deep(span) {
  overflow: hidden;
  text-overflow: ellipsis;
}
.label {
  font-size: 13px;
  color: #606266;
}
.turns {
  flex: 1;
  overflow-y: auto;
  overflow-x: hidden;
  padding: 16px;
}
.empty {
  color: #909399;
  text-align: center;
  margin-top: 60px;
  font-size: 14px;
}
.composer {
  display: flex;
  gap: 10px;
  align-items: flex-end;
  padding: 10px 16px 14px;
  border-top: 1px solid var(--c-border);
  background: #fff;
}
.actions {
  display: flex;
  gap: 6px;
}
.actions .el-button {
  margin: 0;
}
</style>
