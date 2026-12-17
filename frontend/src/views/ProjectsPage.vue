<template>
  <div v-if="loading" class="state-block">正在加载项目数据...</div>
  <div v-else-if="error" class="state-block error">{{ error }}</div>
  <div v-else-if="workspace" class="project-layout">
    <aside class="project-list card">
      <div class="section-title">项目列表</div>
      <button
        v-for="project in workspace.projects"
        :key="project.id"
        class="project-item"
        :class="{ active: selectedProject?.id === project.id }"
        @click="selectedProjectId = project.id"
      >
        <div class="project-item-name">{{ project.name }}</div>
        <div class="project-item-meta">{{ project.stage }} / {{ project.progress }}%</div>
      </button>
    </aside>

    <section v-if="selectedProject" class="project-detail">
      <SectionPanel
        :title="selectedProject.name"
        :description="selectedProject.summary || '项目详情与关联资源'"
      >
        <div class="project-summary-grid">
          <div class="meta-block"><span class="meta-label">代号</span><strong>{{ selectedProject.code }}</strong></div>
          <div class="meta-block"><span class="meta-label">Owner</span><strong>{{ selectedProject.owner }}</strong></div>
          <div class="meta-block"><span class="meta-label">阶段</span><strong>{{ selectedProject.stage }}</strong></div>
          <div class="meta-block"><span class="meta-label">进度</span><strong>{{ selectedProject.progress }}%</strong></div>
        </div>
      </SectionPanel>

      <SectionPanel title="关联任务" description="项目下的任务与处理状态">
        <DataTable :columns="taskColumns" :rows="relatedTasks" id-key="id" />
      </SectionPanel>

      <SectionPanel title="关联 Issue" description="问题、风险与阻塞项">
        <DataTable :columns="issueColumns" :rows="relatedIssues" id-key="id" />
      </SectionPanel>

      <SectionPanel title="关联实验" description="实验、模型和结果记录">
        <DataTable :columns="experimentColumns" :rows="relatedExperiments" id-key="id" />
      </SectionPanel>

      <SectionPanel title="关联知识" description="论文、会议纪要和文档">
        <div class="related-stack">
          <DataTable :columns="paperColumns" :rows="relatedPapers" id-key="id" />
          <DataTable :columns="meetingColumns" :rows="relatedMeetings" id-key="id" />
          <DataTable :columns="documentColumns" :rows="relatedDocuments" id-key="id" />
        </div>
      </SectionPanel>

      <SectionPanel title="代码与文件" description="仓库、提交和设计文件">
        <div class="related-stack">
          <DataTable :columns="repositoryColumns" :rows="relatedRepositories" id-key="id" />
          <DataTable :columns="commitColumns" :rows="relatedCommits" id-key="id" />
          <DataTable :columns="fileColumns" :rows="relatedFiles" id-key="id" />
        </div>
      </SectionPanel>
    </section>
  </div>
</template>

<script setup lang="ts">
import { computed, ref, watch } from "vue";

import DataTable from "../components/DataTable.vue";
import SectionPanel from "../components/SectionPanel.vue";
import { useWorkspace } from "../composables/useWorkspace";

const { workspace, loading, error } = useWorkspace();
const selectedProjectId = ref<number | null>(null);

watch(
  workspace,
  (value) => {
    if (!selectedProjectId.value && value?.projects?.length) {
      selectedProjectId.value = value.projects[0].id;
    }
  },
  { immediate: true }
);

const selectedProject = computed(() =>
  workspace.value?.projects.find((item) => item.id === selectedProjectId.value) ?? null
);

const relatedTasks = computed(() =>
  (workspace.value?.tasks ?? []).filter((item) => item.project === selectedProject.value?.name)
);
const relatedIssues = computed(() =>
  (workspace.value?.issues ?? []).filter((item) => item.project === selectedProject.value?.name)
);
const relatedExperiments = computed(() =>
  (workspace.value?.experiments ?? []).filter((item) => item.project === selectedProject.value?.name)
);
const relatedPapers = computed(() =>
  (workspace.value?.papers ?? []).filter((item) => item.project === selectedProject.value?.name)
);
const relatedMeetings = computed(() =>
  (workspace.value?.meetings ?? []).filter((item) => item.project === selectedProject.value?.name)
);
const relatedDocuments = computed(() =>
  (workspace.value?.documents ?? []).filter((item) => item.project === selectedProject.value?.name)
);
const relatedRepositories = computed(() =>
  (workspace.value?.repositories ?? []).filter((item) => item.project === selectedProject.value?.name)
);
const relatedCommits = computed(() =>
  (workspace.value?.commits ?? []).filter((item) => item.project === selectedProject.value?.name)
);
const relatedFiles = computed(() =>
  (workspace.value?.files ?? []).filter((item) => item.project === selectedProject.value?.name)
);

const taskColumns = [
  { key: "taskKey", label: "任务编号" },
  { key: "title", label: "标题" },
  { key: "status", label: "状态" },
  { key: "priority", label: "优先级" },
  { key: "assignee", label: "负责人" }
];

const issueColumns = [
  { key: "issueKey", label: "Issue" },
  { key: "title", label: "标题" },
  { key: "issueType", label: "类型" },
  { key: "status", label: "状态" },
  { key: "assignee", label: "负责人" }
];

const experimentColumns = [
  { key: "experimentKey", label: "实验编号" },
  { key: "name", label: "实验名称" },
  { key: "researcher", label: "研究者" },
  { key: "datasetName", label: "数据集" },
  { key: "modelName", label: "模型" },
  { key: "status", label: "状态" }
];

const paperColumns = [
  { key: "paperKey", label: "论文编号" },
  { key: "title", label: "标题" },
  { key: "venue", label: "会议/期刊" },
  { key: "year", label: "年份" },
  { key: "status", label: "状态" }
];

const meetingColumns = [
  { key: "meetingKey", label: "会议编号" },
  { key: "title", label: "标题" },
  { key: "meetingDate", label: "日期" },
  { key: "organizer", label: "组织者" },
  { key: "decisions", label: "结论" }
];

const documentColumns = [
  { key: "title", label: "文档" },
  { key: "kind", label: "类型" },
  { key: "author", label: "作者" },
  { key: "status", label: "状态" },
  { key: "excerpt", label: "摘要" }
];

const repositoryColumns = [
  { key: "repoKey", label: "仓库编号" },
  { key: "name", label: "仓库" },
  { key: "provider", label: "平台" },
  { key: "defaultBranch", label: "默认分支" },
  { key: "owner", label: "Owner" }
];

const commitColumns = [
  { key: "commitSha", label: "Commit" },
  { key: "message", label: "消息" },
  { key: "authorName", label: "作者" },
  { key: "branch", label: "分支" },
  { key: "task", label: "任务" },
  { key: "issue", label: "Issue" }
];

const fileColumns = [
  { key: "fileKey", label: "文件编号" },
  { key: "name", label: "文件名" },
  { key: "fileType", label: "类型" },
  { key: "version", label: "版本" },
  { key: "relatedLabel", label: "关联对象" }
];
</script>
