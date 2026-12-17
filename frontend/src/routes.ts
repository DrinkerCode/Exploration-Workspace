import AssistantPage from "./views/AssistantPage.vue";
import AnalyticsPage from "./views/AnalyticsPage.vue";
import CyclesPage from "./views/CyclesPage.vue";
import DashboardPage from "./views/DashboardPage.vue";
import DatasetsPage from "./views/DatasetsPage.vue";
import ExperimentsPage from "./views/ExperimentsPage.vue";
import IssuesPage from "./views/IssuesPage.vue";
import KnowledgePage from "./views/KnowledgePage.vue";
import MeetingsPage from "./views/MeetingsPage.vue";
import MembersPage from "./views/MembersPage.vue";
import ModelsPage from "./views/ModelsPage.vue";
import NotificationsPage from "./views/NotificationsPage.vue";
import PapersPage from "./views/PapersPage.vue";
import ProjectsPage from "./views/ProjectsPage.vue";
import RecruitmentAttemptsPage from "./views/RecruitmentAttemptsPage.vue";
import RecruitmentBatchesPage from "./views/RecruitmentBatchesPage.vue";
import RecruitmentIntegrityPage from "./views/RecruitmentIntegrityPage.vue";
import RecruitmentInterviewsPage from "./views/RecruitmentInterviewsPage.vue";
import RecruitmentPage from "./views/RecruitmentPage.vue";
import RecruitmentCandidatesPage from "./views/RecruitmentCandidatesPage.vue";
import RecruitmentQuestionsPage from "./views/RecruitmentQuestionsPage.vue";
import RecruitmentSubmissionsPage from "./views/RecruitmentSubmissionsPage.vue";
import AuditPage from "./views/AuditPage.vue";
import CandidateDetailPage from "./views/CandidateDetailPage.vue";
import AdministrationPage from "./views/AdministrationPage.vue";
import CommitsPage from "./views/CommitsPage.vue";
import FilesPage from "./views/FilesPage.vue";
import OnboardingPage from "./views/OnboardingPage.vue";
import RepositoriesPage from "./views/RepositoriesPage.vue";
import SearchPage from "./views/SearchPage.vue";
import ResourcesPage from "./views/ResourcesPage.vue";
import TasksPage from "./views/TasksPage.vue";

export const routes = [
  { path: "/", component: DashboardPage },
  { path: "/projects", component: ProjectsPage },
  { path: "/cycles", component: CyclesPage },
  { path: "/tasks", component: TasksPage },
  { path: "/issues", component: IssuesPage },
  { path: "/experiments", component: ExperimentsPage },
  { path: "/datasets", component: DatasetsPage },
  { path: "/models", component: ModelsPage },
  { path: "/papers", component: PapersPage },
  { path: "/meetings", component: MeetingsPage },
  { path: "/knowledge", component: KnowledgePage },
  { path: "/members", component: MembersPage },
  { path: "/notifications", component: NotificationsPage },
  { path: "/recruitment", component: RecruitmentPage },
  { path: "/recruitment/candidates", component: RecruitmentCandidatesPage },
  { path: "/recruitment/batches", component: RecruitmentBatchesPage },
  { path: "/recruitment/questions", component: RecruitmentQuestionsPage },
  { path: "/recruitment/candidates/:id", component: CandidateDetailPage },
  { path: "/recruitment/attempts", component: RecruitmentAttemptsPage },
  { path: "/recruitment/submissions", component: RecruitmentSubmissionsPage },
  { path: "/recruitment/integrity", component: RecruitmentIntegrityPage },
  { path: "/recruitment/interviews", component: RecruitmentInterviewsPage },
  { path: "/administration", component: AdministrationPage },
  { path: "/repositories", component: RepositoriesPage },
  { path: "/commits", component: CommitsPage },
  { path: "/files", component: FilesPage },
  { path: "/audit", component: AuditPage },
  { path: "/onboarding", component: OnboardingPage },
  { path: "/search", component: SearchPage },
  { path: "/resources", component: ResourcesPage },
  { path: "/analytics", component: AnalyticsPage },
  { path: "/assistant", component: AssistantPage }
];
