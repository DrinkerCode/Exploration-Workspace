<template>
  <div v-if="loading" class="state-block">正在加载工作台数据...</div>
  <div v-else-if="error" class="state-block error">{{ error }}</div>
  <div v-else-if="workspace" class="page-grid">
    <section class="hero card">
      <div>
        <div class="eyebrow">今日工作台</div>
        <h2>{{ workspace.today }}</h2>
        <p class="hero-text">
          这是工作室的内部工作系统。你可以从项目、任务、实验、知识、招新和资源一路进入具体工作。
        </p>
      </div>
      <div class="hero-meta">
        <div class="meta-block">
          <span class="meta-label">逾期任务</span>
          <strong>{{ workspace.stats.overdueTaskCount }}</strong>
        </div>
        <div class="meta-block">
          <span class="meta-label">活跃批次</span>
          <strong>{{ workspace.stats.batchCount }}</strong>
        </div>
      </div>
    </section>

    <div class="stats-grid">
      <StatCard label="项目" :value="workspace.stats.projectCount" hint="活跃项目与阶段" />
      <StatCard label="Issue" :value="workspace.stats.issueCount" hint="问题、风险与阻塞" />
      <StatCard label="实验" :value="workspace.stats.runningExperiments" hint="运行中和待开始实验" />
      <StatCard label="数据集" :value="workspace.stats.datasetCount" hint="登记中的数据集版本" />
      <StatCard label="招新批次" :value="workspace.stats.batchCount" hint="当前启用的批次" />
      <StatCard label="题库" :value="workspace.stats.questionCount" hint="基础题、工程题与调试题" />
      <StatCard label="提交记录" :value="workspace.stats.submissionCount" hint="代码提交与测评结果" />
      <StatCard label="完整性报告" :value="workspace.stats.integrityReportCount" hint="多信号完整性判断" />
      <StatCard label="仓库" :value="workspace.stats.repositoryCount" hint="项目仓库与分支" />
      <StatCard label="提交" :value="workspace.stats.commitCount" hint="代码演进与关联关系" />
      <StatCard label="文件" :value="workspace.stats.fileCount" hint="文档、日志与设计文件" />
      <StatCard label="审计" :value="workspace.stats.auditCount" hint="关键操作留痕" />
    </div>

    <SectionPanel title="今日任务" description="按截止日期和优先级排列">
      <DataTable :columns="taskColumns" :rows="workspace.tasks" id-key="id" />
    </SectionPanel>

    <SectionPanel title="招新候选人" description="当前批次的候选人、测评与建议">
      <DataTable :columns="candidateColumns" :rows="workspace.candidates" id-key="id" />
    </SectionPanel>

    <SectionPanel title="完整性报告" description="这是面试与录用判断的重要信号，但不是唯一结论">
      <DataTable :columns="integrityColumns" :rows="workspace.integrityReports" id-key="id" />
    </SectionPanel>

    <SectionPanel title="项目健康度" description="阶段、进度与任务负载">
      <div class="health-list">
        <div v-for="item in workspace.health" :key="item.name" class="health-row">
          <div>
            <div class="row-title">{{ item.name }}</div>
            <div class="row-subtitle">{{ item.status }} / {{ item.taskCount }} tasks</div>
          </div>
          <div class="progress-cell">
            <div class="progress-track">
              <div class="progress-fill" :style="{ width: `${item.progress}%` }"></div>
            </div>
            <span>{{ item.progress }}%</span>
          </div>
        </div>
      </div>
    </SectionPanel>

    <SectionPanel title="最近活动" description="工作区时间线">
      <div class="timeline-list">
        <div v-for="item in workspace.activities" :key="item.id" class="timeline-row">
          <div class="timeline-time">{{ formatTime(item.happenedAt) }}</div>
          <div class="timeline-content">
            <strong>{{ item.actorName }}</strong>
            <span>{{ item.action }}</span>
            <span>{{ item.entityLabel }}</span>
          </div>
        </div>
      </div>
    </SectionPanel>
  </div>
</template>

<script setup lang="ts">
import DataTable from "../components/DataTable.vue";
import SectionPanel from "../components/SectionPanel.vue";
import StatCard from "../components/StatCard.vue";
import { useWorkspace } from "../composables/useWorkspace";

const { workspace, loading, error } = useWorkspace();

const taskColumns = [
  { key: "taskKey", label: "任务编号" },
  { key: "title", label: "标题" },
  { key: "status", label: "状态" },
  { key: "priority", label: "优先级" },
  { key: "assignee", label: "负责人" },
  { key: "dueDate", label: "截止日期" }
];

const candidateColumns = [
  { key: "candidateKey", label: "候选人编号" },
  { key: "name", label: "姓名" },
  { key: "track", label: "赛道" },
  { key: "stage", label: "阶段" },
  { key: "assessmentScore", label: "测评分" },
  { key: "recommendation", label: "建议" }
];

const integrityColumns = [
  { key: "reportKey", label: "报告编号" },
  { key: "candidate", label: "候选人" },
  { key: "riskLevel", label: "风险等级" },
  { key: "similarityScore", label: "相似度" },
  { key: "debugScore", label: "调试" },
  { key: "recommendation", label: "建议" }
];

function formatTime(value: string) {
  return new Date(value).toLocaleString("zh-CN", {
    month: "2-digit",
    day: "2-digit",
    hour: "2-digit",
    minute: "2-digit"
  });
}
</script>
