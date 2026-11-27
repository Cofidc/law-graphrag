<script setup>
import { ref, watch, computed } from 'vue'
import { getArticle } from '../api.js'

const props = defineProps({ articleId: String })
const emit = defineEmits(['update:articleId'])

const article = ref(null)
const loading = ref(false)
const error = ref('')
const cache = new Map()

const visible = computed({
  get: () => !!props.articleId,
  set: (v) => {
    if (!v) emit('update:articleId', null)
  },
})

const STATUS_LABEL = { repealed: '已失效', partially_repealed: '部分失效' }

watch(
  () => props.articleId,
  async (id) => {
    if (!id) return
    error.value = ''
    if (cache.has(id)) {
      article.value = cache.get(id)
      return
    }
    loading.value = true
    article.value = null
    try {
      const a = await getArticle(id)
      cache.set(id, a)
      if (props.articleId === id) article.value = a
    } catch (e) {
      if (props.articleId === id) error.value = e.message
    } finally {
      loading.value = false
    }
  },
)

function go(id) {
  emit('update:articleId', id)
}
</script>

<template>
  <el-drawer
    v-model="visible"
    :title="article?.cite || '法条原文'"
    size="480px"
    direction="rtl"
    class="article-drawer"
  >
    <div v-loading="loading" class="drawer-body">
      <el-alert v-if="error" type="error" :closable="false" :title="`加载失败：${error}`" />
      <template v-if="article">
        <div class="meta">
          <div>{{ article.law }}</div>
          <div v-if="article.chapter" class="chapter">{{ article.chapter }}</div>
        </div>
        <div v-if="article.superseded_by.length" class="rel warn">
          本条已被新法取代：
          <a v-for="s in article.superseded_by" :key="s.id" class="cite-link" @click="go(s.id)">{{ s.cite || s.id }}</a>
        </div>
        <div v-if="article.supersedes.length" class="rel">
          本条取代了：
          <a v-for="s in article.supersedes" :key="s.id" class="cite-link" @click="go(s.id)">{{ s.cite || s.id }}</a>
        </div>
        <div
          v-for="p in article.paragraphs"
          :key="p.no"
          class="para"
          :class="{ invalid: p.status !== 'valid' }"
        >
          <div class="para-head">
            第 {{ p.no }} 款
            <el-tag v-if="p.status !== 'valid'" size="small" type="info">{{ STATUS_LABEL[p.status] || p.status }}</el-tag>
          </div>
          <p>{{ p.text }}</p>
          <p v-for="(it, i) in p.items" :key="i" class="item">{{ it }}</p>
        </div>
      </template>
    </div>
  </el-drawer>
</template>

<style scoped>
.drawer-body {
  min-height: 120px;
}
.meta {
  color: var(--c-muted);
  font-size: 13px;
  line-height: 1.6;
  margin-bottom: 16px;
  padding-bottom: 12px;
  border-bottom: 1px solid var(--c-rule);
}
.chapter {
  color: var(--c-faint);
  margin-top: 2px;
}
.rel {
  font-size: 13px;
  line-height: 1.7;
  margin-bottom: 10px;
  padding: 7px 12px;
  background: var(--c-sunken);
  border-left: 3px solid var(--c-border);
  border-radius: 3px;
}
.rel.warn {
  background: var(--c-seal-soft);
  border-left-color: var(--c-seal);
  color: var(--c-seal);
}
.rel .cite-link {
  margin-right: 8px;
}
.para {
  margin-bottom: 18px;
  font-family: var(--font-serif);
  font-size: 16px;
  line-height: 1.95;
  color: var(--c-text);
}
.para p {
  margin: 2px 0;
  text-indent: 2em;
}
.para-head {
  font-family: var(--font-sans);
  font-size: 12px;
  color: var(--c-faint);
  display: flex;
  gap: 6px;
  align-items: center;
  margin-bottom: 2px;
}
.para p.item {
  text-indent: 0;
  padding-left: 2em;
}
.para.invalid {
  color: #a7afbb;
}
.para.invalid p {
  text-decoration: line-through;
  text-decoration-color: #c9cfd8;
}
</style>

<style>
.article-drawer .el-drawer__header {
  margin-bottom: 0;
  padding: 18px 24px 14px;
  border-bottom: 3px solid var(--c-ink);
  color: var(--c-ink);
}
.article-drawer .el-drawer__title {
  font-family: var(--font-serif);
  font-size: 19px;
  font-weight: 700;
  letter-spacing: 0.02em;
}
.article-drawer .el-drawer__body {
  padding: 16px 24px 24px;
}
</style>
