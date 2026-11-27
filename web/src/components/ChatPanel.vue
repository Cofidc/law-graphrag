<script setup>
import { ref, watch, nextTick } from 'vue'
import AnswerCard from './AnswerCard.vue'
import ExampleGroups from './ExampleGroups.vue'

const props = defineProps({
  examples: { type: Array, default: () => [] },
  turns: { type: Array, default: () => [] },
  activeIndex: Number,
  busy: Boolean,
})
const emit = defineEmits(['ask', 'stop', 'select', 'cite'])

const input = ref('')
const inputBox = ref(null)
const scroller = ref(null)
const examplesVisible = ref(false)

async function resetComposer() {
  input.value = ''
  examplesVisible.value = false
  await nextTick()
  inputBox.value?.focus()
}

defineExpose({ resetComposer })

function submit(q) {
  const text = (q ?? input.value).trim()
  if (!text) return
  examplesVisible.value = false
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
    <div ref="scroller" class="turns" :class="{ 'empty-turns': !turns.length }">
      <section v-if="!turns.length" class="welcome">
        <p class="lede"><span>基于 8 部劳动法规、537 条法条的知识图谱问答，</span><span>回答附法条引用。</span></p>
        <ExampleGroups v-if="examples.length" :examples="examples" @select="submit" />
      </section>
      <div v-else class="turns-inner">
        <AnswerCard
          v-for="(t, i) in turns"
          :key="i"
          :turn="t"
          :active="i === activeIndex"
          @click="emit('select', i)"
          @cite="emit('cite', $event)"
        />
      </div>
    </div>
    <div class="composer">
      <div class="composer-inner">
        <el-popover
          v-if="turns.length && examples.length"
          v-model:visible="examplesVisible"
          trigger="click"
          placement="top-start"
          :width="520"
          :disabled="busy"
        >
          <template #reference>
            <el-button :disabled="busy" :aria-expanded="examplesVisible">示例题</el-button>
          </template>
          <ExampleGroups :examples="examples" @select="submit" />
        </el-popover>
        <el-input
          ref="inputBox"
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
    </div>
  </section>
</template>

<style scoped>
.chat {
  display: flex;
  flex-direction: column;
  background: var(--c-paper);
}
.turns {
  flex: 1;
  overflow-y: auto;
  overflow-x: hidden;
  padding: 24px 28px 8px;
}
.turns-inner {
  max-width: 880px;
  margin: 0 auto;
}
.empty-turns {
  display: flex;
  flex-direction: column;
  padding: 32px 28px;
}
.welcome {
  width: 100%;
  max-width: 640px;
  margin: auto;
}
.lede {
  margin: 0 0 32px;
  padding-bottom: 22px;
  border-bottom: 1px solid var(--c-border);
  font-family: var(--font-serif);
  font-size: 22px;
  font-weight: 600;
  line-height: 1.7;
  color: var(--c-ink);
  text-align: center;
}
.lede span {
  display: inline-block;
}
.composer {
  padding: 12px 28px 16px;
  border-top: 1px solid var(--c-border);
  background: var(--c-surface);
}
.composer-inner {
  display: flex;
  gap: 10px;
  align-items: flex-end;
  max-width: 880px;
  margin: 0 auto;
}
.composer :deep(.el-textarea__inner) {
  font-size: 15px;
  line-height: 1.6;
  padding: 8px 12px;
}
.composer > .composer-inner > .el-button,
.actions .el-button {
  height: 40px;
  padding: 0 18px;
  font-size: 15px;
}
.actions {
  display: flex;
  gap: 6px;
}
.actions .el-button {
  margin: 0;
}
</style>
