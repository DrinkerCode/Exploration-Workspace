export interface StatMap {
  projectCount: number;
  taskCount: number;
  issueCount: number;
  runningExperiments: number;
  datasetCount: number;
  modelCount: number;
  paperCount: number;
  meetingCount: number;
  batchCount: number;
  questionCount: number;
  attemptCount: number;
  submissionCount: number;
  integrityReportCount: number;
  interviewCount: number;
  repositoryCount: number;
  commitCount: number;
  fileCount: number;
  auditCount: number;
  onboardingCount: number;
  serverCount: number;
  gpuCount: number;
  gpuReservationCount: number;
  jobCount: number;
  candidateCount: number;
  documentCount: number;
  memberCount: number;
  overdueTaskCount: number;
}

export interface DashboardData {
  today: string;
  stats: StatMap;
  projects: any[];
  cycles: any[];
  tasks: any[];
  issues: any[];
  experiments: any[];
  datasets: any[];
  models: any[];
  papers: any[];
  meetings: any[];
  documents: any[];
  members: any[];
  notifications: any[];
  batches: any[];
  questions: any[];
  attempts: any[];
  submissions: any[];
  integrityReports: any[];
  interviews: any[];
  repositories: any[];
  commits: any[];
  files: any[];
  auditLogs: any[];
  onboardingTasks: any[];
  servers: any[];
  gpus: any[];
  gpuReservations: any[];
  jobs: any[];
  candidates: any[];
  activities: any[];
  workload: { name: string; value: number }[];
  health: { name: string; progress: number; status: string; taskCount: number }[];
}

export interface CandidateDetail {
  candidate: any;
  batch: any;
  attempts: any[];
  submissions: any[];
  integrityReports: any[];
  interviews: any[];
  onboardingTasks: any[];
}

export interface RoleMatrixItem {
  role: string;
  scope: string;
  canManageMembers: boolean;
  canManagePermissions: boolean;
  canManageProjects: boolean;
  canManageRecruitment: boolean;
  canManageInfrastructure: boolean;
  canManageKnowledge: boolean;
  canRunAI: boolean;
}
