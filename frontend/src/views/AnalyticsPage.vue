<template>
  <div v-if="loading" class="page-grid">
    <div class="state-block">正在加载分析数据...</div>
  </div>
  <div v-else-if="workspace" class="page-grid">
    <SectionPanel title="项目分析" description="任务、问题与实验的全局态势">
      <div class="stats-grid">
        <StatCard label="项目数" :value="workspace.stats.projectCount" />
        <StatCard label="任务数" :value="workspace.stats.taskCount" />
        <StatCard label="Issue 数" :value="workspace.stats.issueCount" />
        <StatCard label="实验数" :value="workspace.stats.runningExperiments" />
      </div>
    </SectionPanel>

    <SectionPanel title="成员负载" description="按负载排序的团队工作分布">
      <DataTable :columns="workloadColumns" :rows="workspace.workload" id-key="name" />
    </SectionPanel>

    <SectionPanel title="项目健康" description="进度、状态与任务量">
      <DataTable :columns="healthColumns" :rows="workspace.health" id-key="name" />
    </SectionPanel>

    <SectionPanel title="招新信号" description="面试、完整性与测评数据">
      <div class="stats-grid">
        <StatCard label="候选人" :value="workspace.stats.candidateCount" />
        <StatCard label="测评尝试" :value="workspace.stats.attemptCount" />
        <StatCard label="提交记录" :value="workspace.stats.submissionCount" />
        <StatCard label="面试" :value="workspace.stats.interviewCount" />
      </div>
    </SectionPanel>
  </div>
</template>

<script setup lang="ts">
import DataTable from "../components/DataTable.vue";
import SectionPanel from "../components/SectionPanel.vue";
import StatCard from "../components/StatCard.vue";
import { useWorkspace } from "../composables/useWorkspace";

const { workspace, loading } = useWorkspace();

const workloadColumns = [
  { key: "name", label: "成员" },
  { key: "value", label: "负载" }
];

const healthColumns = [
  { key: "name", label: "项目" },
  { key: "status", label: "状态" },
  { key: "taskCount", label: "任务数" },
  { key: "progress", label: "进度" }
];
</script>
