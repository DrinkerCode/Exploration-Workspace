<template>
  <div class="assistant-layout">
    <SectionPanel title="AI 助手" description="基于当前工作区上下文做总结、风险识别与下一步建议。">
      <template #actions>
        <button class="button" @click="submit" :disabled="pending">{{ pending ? "处理中" : "生成摘要" }}</button>
      </template>

      <textarea
        v-model="prompt"
        class="prompt-box"
        placeholder="例如：总结 Atlas-RAG 最近一周的进展，并指出主要阻塞项。"
      />
      <div v-if="message" class="assistant-result">
        <div class="card-label">输出结果</div>
        <pre>{{ message }}</pre>
      </div>
    </SectionPanel>
  </div>
</template>

<script setup lang="ts">
import { ref } from "vue";

import { requestAiSummary } from "../api";
import SectionPanel from "../components/SectionPanel.vue";

const prompt = ref("总结当前工作区进展，并给出接下来三项优先动作。");
const message = ref("");
const pending = ref(false);

async function submit() {
  pending.value = true;
  try {
    const result = await requestAiSummary(prompt.value);
    message.value = result.content;
  } catch (error) {
    message.value = error instanceof Error ? error.message : "AI 助手暂时不可用";
  } finally {
    pending.value = false;
  }
}
</script>

