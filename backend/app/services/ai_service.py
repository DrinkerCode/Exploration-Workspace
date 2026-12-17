import textwrap

import requests
from flask import current_app


def build_context_snapshot(payload):
    projects = "\n".join(
        f"- {item['name']} / {item['status']} / progress {item['progress']}%"
        for item in payload["projects"][:5]
    )
    tasks = "\n".join(
        f"- {item['taskKey']} {item['title']} / {item['status']} / {item['priority']}"
        for item in payload["tasks"][:8]
    )
    experiments = "\n".join(
        f"- {item['experimentKey']} {item['name']} / {item['status']}"
        for item in payload["experiments"][:5]
    )
    candidates = "\n".join(
        f"- {item['candidateKey']} {item['name']} / {item['stage']} / score {item['assessmentScore']}"
        for item in payload["candidates"][:5]
    )
    return textwrap.dedent(
        f"""
        工作台日期：{payload['today']}
        项目概览：
        {projects}

        任务概览：
        {tasks}

        实验概览：
        {experiments}

        招生概览：
        {candidates}
        """
    ).strip()


def generate_workspace_summary(payload, prompt):
    api_key = REDACTED
    if not api_key:
        return {
            "mode": "fallback",
            "content": _fallback_summary(payload, prompt),
        }

    base_url = current_app.config["DEEPSEEK_BASE_URL"].rstrip("/")
    model = current_app.config["DEEPSEEK_MODEL"]
    context_text = build_context_snapshot(payload)

    body = {
        "model": model,
        "messages": [
            {
                "role": "system",
                "content": (
                    "你是凿空之旅工作台的 AI 助手。请基于工作区上下文，用专业、克制、信息密度高的中文输出。"
                    "优先总结进展、风险、阻塞项和建议行动。"
                ),
            },
            {
                "role": "user",
                "content": f"工作区上下文如下：\n{context_text}\n\n用户请求：{prompt}",
            },
        ],
        "temperature": 0.5,
    }

    response = requests.post(
        f"{base_url}/chat/completions",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        json=body,
        timeout=30,
    )
    response.raise_for_status()
    data = response.json()
    return {
        "mode": "deepseek",
        "content": data["choices"][0]["message"]["content"],
    }


def _fallback_summary(payload, prompt):
    stats = payload["stats"]
    top_project = payload["projects"][0]["name"] if payload["projects"] else "暂无项目"
    overdue = stats["overdueTaskCount"]
    running = stats["runningExperiments"]
    return (
        f"收到请求：{prompt}\n"
        f"当前工作区共有 {stats['projectCount']} 个项目、{stats['taskCount']} 个任务、"
        f"{running} 个进行中或待开始实验、{stats['candidateCount']} 位候选人。\n"
        f"优先关注项目：{top_project}。\n"
        f"当前逾期任务 {overdue} 个，建议先清理阻塞项，再推进实验记录与候选人评估闭环。"
    )

