<template>
  <div v-if="loading" class="page-grid">
    <div class="state-block">正在加载资源中心数据...</div>
  </div>
  <div v-else-if="workspace" class="page-grid">
    <SectionPanel title="资源概览" description="服务器、GPU、预约和 Job 队列">
      <div class="stats-grid">
        <StatCard label="服务器" :value="workspace.stats.serverCount" hint="计算节点" />
        <StatCard label="GPU" :value="workspace.stats.gpuCount" hint="可调度显卡" />
        <StatCard label="预约" :value="workspace.stats.gpuReservationCount" hint="GPU 预约记录" />
        <StatCard label="Job" :value="workspace.stats.jobCount" hint="运行中与排队中任务" />
      </div>
    </SectionPanel>

    <WorkspaceTable
      title="服务器"
      description="节点状态、IP 和当前占用"
      :columns="serverColumns"
      dataset="servers"
    />

    <WorkspaceTable
      title="GPU"
      description="显卡、显存与挂载服务器"
      :columns="gpuColumns"
      dataset="gpus"
    />

    <WorkspaceTable
      title="GPU 预约"
      description="时间窗、项目与优先级"
      :columns="reservationColumns"
      dataset="gpuReservations"
    />

    <WorkspaceTable
      title="Job 队列"
      description="运行、等待和已完成的作业"
      :columns="jobColumns"
      dataset="jobs"
    />
  </div>
</template>

<script setup lang="ts">
import SectionPanel from "../components/SectionPanel.vue";
import StatCard from "../components/StatCard.vue";
import { useWorkspace } from "../composables/useWorkspace";
import WorkspaceTable from "./WorkspaceTable.vue";

const { workspace, loading } = useWorkspace();

const serverColumns = [
  { key: "serverKey", label: "服务器编号" },
  { key: "name", label: "名称" },
  { key: "ipAddress", label: "IP" },
  { key: "os", label: "系统" },
  { key: "status", label: "状态" },
  { key: "currentUser", label: "当前用户" },
  { key: "currentJob", label: "当前任务" }
];

const gpuColumns = [
  { key: "gpuKey", label: "GPU 编号" },
  { key: "name", label: "名称" },
  { key: "memoryGb", label: "显存(GB)" },
  { key: "status", label: "状态" },
  { key: "server", label: "服务器" }
];

const reservationColumns = [
  { key: "reservationKey", label: "预约编号" },
  { key: "gpu", label: "GPU" },
  { key: "userName", label: "用户" },
  { key: "projectName", label: "项目" },
  { key: "experimentName", label: "实验" },
  { key: "priority", label: "优先级" },
  { key: "startTime", label: "开始" },
  { key: "endTime", label: "结束" }
];

const jobColumns = [
  { key: "jobKey", label: "Job 编号" },
  { key: "userName", label: "用户" },
  { key: "command", label: "命令" },
  { key: "environment", label: "环境" },
  { key: "status", label: "状态" },
  { key: "gpu", label: "GPU" },
  { key: "result", label: "结果" }
];
</script>
