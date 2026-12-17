const API_BASE = "http://127.0.0.1:5000/api";

async function requestJson(path: string, init?: RequestInit) {
  const response = await fetch(`${API_BASE}${path}`, init);
  if (!response.ok) {
    throw new Error(`请求失败：${path}`);
  }
  return response.json();
}

async function postJson(path: string, body: unknown) {
  return requestJson(path, {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify(body)
  });
}

async function patchJson(path: string, body: unknown) {
  return requestJson(path, {
    method: "PATCH",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify(body)
  });
}

export async function fetchBootstrap() {
  return requestJson("/bootstrap");
}

export async function fetchCandidateDetail(candidateId: number) {
  return requestJson(`/recruitment/candidates/${candidateId}`);
}

export async function fetchAdminRoles() {
  return requestJson("/admin/roles");
}

export function updateMember(memberId: number, payload: Record<string, unknown>) {
  return patchJson(`/admin/members/${memberId}`, payload);
}

export async function requestAiSummary(prompt: string) {
  const response = await fetch(`${API_BASE}/ai/summary`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({ prompt })
  });
  if (!response.ok) {
    throw new Error("AI 助手暂时不可用");
  }
  return response.json();
}

export function createTask(payload: Record<string, unknown>) {
  return postJson("/tasks", payload);
}

export async function fetchSearch(query: string) {
  return requestJson(`/search?q=${encodeURIComponent(query)}`);
}
