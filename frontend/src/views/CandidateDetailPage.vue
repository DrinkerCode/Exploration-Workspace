<template>
  <div v-if="loading" class="state-block">正在加载候选人详情...</div>
  <div v-else-if="error" class="state-block error">{{ error }}</div>
  <div v-else-if="detail" class="page-grid">
    <SectionPanel :title="detail.candidate.name" description="候选人画像、测评、完整性报告、面试与入组流程">
      <div class="project-summary-grid">
        <div class="meta-block"><span class="meta-label">编号</span><strong>{{ detail.candidate.candidateKey }}</strong></div>
        <div class="meta-block"><span class="meta-label">方向</span><strong>{{ detail.candidate.direction }}</strong></div>
        <div class="meta-block"><span class="meta-label">赛道</span><strong>{{ detail.candidate.track }}</strong></div>
        <div class="meta-block"><span class="meta-label">风险</span><strong>{{ detail.candidate.integrityRisk }}</strong></div>
      </div>
    </SectionPanel>

    <SectionPanel title="测评尝试" description="题目、得分、提交时间与耗时">
      <DataTable :columns="attemptColumns" :rows="detail.attempts" id-key="id" />
    </SectionPanel>

    <SectionPanel title="提交记录" description="语言、通过数与大段粘贴次数">
      <DataTable :columns="submissionColumns" :rows="detail.submissions" id-key="id" />
    </SectionPanel>

    <SectionPanel title="完整性报告" description="代码相似度、时间线与调试画像">
      <DataTable :columns="integrityColumns" :rows="detail.integrityReports" id-key="id" />
    </SectionPanel>

    <SectionPanel title="面试记录" description="面试分、决策与备注">
      <DataTable :columns="interviewColumns" :rows="detail.interviews" id-key="id" />
    </SectionPanel>

    <SectionPanel title="入组流程" description="录用后到加入工作室的执行清单">
      <DataTable :columns="onboardingColumns" :rows="detail.onboardingTasks" id-key="id" />
    </SectionPanel>
  </div>
</template>

<script setup lang="ts">
import { onMounted, ref } from "vue";
import { useRoute } from "vue-router";

import { fetchCandidateDetail } from "../api";
import DataTable from "../components/DataTable.vue";
import SectionPanel from "../components/SectionPanel.vue";
import type { CandidateDetail } from "../types";

const route = useRoute();
const loading = ref(false);
const error = ref("");
const detail = ref<CandidateDetail | null>(null);

const attemptColumns = [
  { key: "attemptKey", label: "尝试编号" },
  { key: "question", label: "题目" },
  { key: "score", label: "分数" },
  { key: "status", label: "状态" },
  { key: "durationMinutes", label: "耗时(分钟)" }
];

const submissionColumns = [
  { key: "submissionKey", label: "提交编号" },
  { key: "language", label: "语言" },
  { key: "result", label: "结果" },
  { key: "passedTests", label: "通过" },
  { key: "largePasteCount", label: "大段粘贴" }
];

const integrityColumns = [
  { key: "reportKey", label: "报告编号" },
  { key: "riskLevel", label: "风险" },
  { key: "similarityScore", label: "相似度" },
  { key: "timelineStatus", label: "时间线" },
  { key: "debugScore", label: "调试" },
  { key: "recommendation", label: "建议" }
];

const interviewColumns = [
  { key: "interviewKey", label: "面试编号" },
  { key: "interviewer", label: "面试官" },
  { key: "scheduledOn", label: "日期" },
  { key: "overallScore", label: "评分" },
  { key: "decision", label: "决策" }
];

const onboardingColumns = [
  { key: "onboardingKey", label: "编号" },
  { key: "title", label: "任务" },
  { key: "status", label: "状态" },
  { key: "owner", label: "负责人" },
  { key: "project", label: "项目" }
];

onMounted(async () => {
  loading.value = true;
  error.value = "";
  try {
    detail.value = await fetchCandidateDetail(Number(route.params.id));
  } catch (err) {
    error.value = err instanceof Error ? err.message : "加载失败";
  } finally {
    loading.value = false;
  }
});
</script>
