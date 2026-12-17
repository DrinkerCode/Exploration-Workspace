# 凿空之旅 · Exploration Workspace

> Flask + MySQL + Vue 3 的科研工作台、工程协作与招生评测一体化系统

## 简介
基于 Flask + MySQL + Vue 3 的科研工作台、工程协作与招生评测一体化系统首版：包含用户与权限、科研项目与任务管理、工程协作、招生评测与 AI（DeepSeek）辅助能力。

## 功能与内容
- 科研项目与任务管理
- 工程协作工作区
- 招生评测模块
- AI 服务接入（DeepSeek Chat Compatible API）
- SQL 初始化脚本与前后端分离结构

## 技术栈
Flask、SQLAlchemy、PyMySQL、Vue 3、Vite、Vue Router、MySQL 8、DeepSeek API

## 目录结构
```text
Exploration-Workspace/
├── backend/
├── frontend/
├── sql/
├── .gitignore
├── README.md
```

## 运行说明
backend：pip install -r requirements.txt，配置 MySQL 并执行 sql/ 下脚本后启动；frontend：npm install && npm run dev

## 备注
本地 .env 未上传，请参考 .env.example 配置；默认口令与 API Key 已脱敏。
本仓库由本地项目整理后上传：已剔除 node_modules、虚拟环境、构建产物、模型权重、数据库等大文件，敏感配置（.env、API Key、口令）已移除或脱敏。
