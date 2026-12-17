<template>
  <div class="shell">
    <aside class="sidebar">
      <div class="brand">
        <div class="brand-mark">ZK</div>
        <div>
          <div class="brand-title">凿空之旅</div>
          <div class="brand-subtitle">Exploration Workspace</div>
        </div>
      </div>

      <div class="nav-groups">
        <section v-for="group in navGroups" :key="group.name" class="nav-group">
          <div class="nav-group-title">{{ group.name }}</div>
          <RouterLink
            v-for="item in group.items"
            :key="item.to"
            :to="item.to"
            class="nav-link"
            :class="{ active: isActive(item.to) }"
          >
            {{ item.label }}
          </RouterLink>
        </section>
      </div>
    </aside>

    <main class="main">
      <header class="topbar">
        <div>
          <div class="eyebrow">科研、工程与招新工作台</div>
          <h1>{{ pageTitle }}</h1>
          <nav v-if="currentSubnav.length" class="subnav">
            <RouterLink
              v-for="item in currentSubnav"
              :key="item.to"
              :to="item.to"
              class="subnav-link"
              :class="{ active: isActive(item.to) }"
            >
              {{ item.label }}
            </RouterLink>
          </nav>
        </div>
        <div class="topbar-meta">
          <div class="status-chip">Workspace Active</div>
          <div class="status-chip muted">Ctrl + K</div>
        </div>
      </header>

      <RouterView />
    </main>
  </div>
</template>

<script setup lang="ts">
import { computed } from "vue";
import { RouterLink, RouterView, useRoute } from "vue-router";

const route = useRoute();

const navGroups = [
  {
    name: "Workspace",
    items: [
      { label: "今日工作台", to: "/" },
      { label: "分析", to: "/analytics" },
      { label: "成员", to: "/members" },
      { label: "通知", to: "/notifications" },
      { label: "全局搜索", to: "/search" }
    ]
  },
  {
    name: "Projects",
    items: [
      { label: "项目总览", to: "/projects" },
      { label: "Cycle", to: "/cycles" },
      { label: "任务", to: "/tasks" },
      { label: "Issue", to: "/issues" }
    ]
  },
  {
    name: "Research",
    items: [
      { label: "实验", to: "/experiments" },
      { label: "数据集", to: "/datasets" },
      { label: "模型", to: "/models" },
      { label: "论文", to: "/papers" },
      { label: "会议", to: "/meetings" },
      { label: "知识", to: "/knowledge" }
    ]
  },
  {
    name: "Engineering",
    items: [
      { label: "代码仓库", to: "/repositories" },
      { label: "提交记录", to: "/commits" },
      { label: "文件中心", to: "/files" },
      { label: "资源中心", to: "/resources" }
    ]
  },
  {
    name: "Recruitment",
    items: [
      { label: "招新总览", to: "/recruitment" },
      { label: "候选人", to: "/recruitment/candidates" },
      { label: "批次", to: "/recruitment/batches" },
      { label: "题库", to: "/recruitment/questions" },
      { label: "测评尝试", to: "/recruitment/attempts" },
      { label: "提交记录", to: "/recruitment/submissions" },
      { label: "完整性报告", to: "/recruitment/integrity" },
      { label: "面试", to: "/recruitment/interviews" },
      { label: "入组", to: "/onboarding" }
    ]
  },
  {
    name: "Administration",
    items: [
      { label: "权限管理", to: "/administration" },
      { label: "审计日志", to: "/audit" },
      { label: "AI 助手", to: "/assistant" }
    ]
  }
];

const flattened = navGroups.flatMap((group) => group.items);

function isActive(path: string) {
  if (path === "/") return route.path === "/";
  return route.path === path || route.path.startsWith(`${path}/`);
}

const currentGroup = computed(() =>
  navGroups.find((group) => group.items.some((item) => isActive(item.to))) ?? navGroups[0]
);

const currentSubnav = computed(() => currentGroup.value.items);

const pageTitle = computed(() => {
  const current = flattened.find((item) => isActive(item.to));
  return current?.label ?? "工作台";
});
</script>
