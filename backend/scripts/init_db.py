from datetime import date, datetime
from pathlib import Path
import sys

from sqlalchemy import create_engine, text

CURRENT_DIR = Path(__file__).resolve().parent
BACKEND_DIR = CURRENT_DIR.parent

if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app import create_app
from app.config import Config
from app.extensions import db
from app.models import (
    Activity,
    AuditLog,
    AssessmentAttempt,
    Candidate,
    CodeIntegrityReport,
    Commit,
    Cycle,
    Dataset,
    Document,
    Experiment,
    GPU,
    GPUReservation,
    FileAsset,
    Interview,
    Issue,
    Meeting,
    ModelRegistry,
    Notification,
    Job,
    OnboardingTask,
    Paper,
    Project,
    Repository,
    Question,
    RecruitmentBatch,
    Server,
    Submission,
    Task,
    User,
)


def ensure_database():
    uri = (
        f"mysql+mysqlconnector://{Config.MYSQL_USER}:{Config.MYSQL_PASSWORD}"
        f"@{Config.MYSQL_HOST}:{Config.MYSQL_PORT}/"
    )
    engine = create_engine(uri, isolation_level="AUTOCOMMIT")
    with engine.connect() as conn:
        conn.execute(
            text(
                f"CREATE DATABASE IF NOT EXISTS `{Config.MYSQL_DATABASE}` "
                "CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"
            )
        )


def seed():
    if User.query.count() > 0:
        return

    users = [
        User(name="林知行", role="PI / Advisor", research_direction="多模态智能体", email="lin@example.com", workload=70),
        User(name="周砚", role="Project Lead", research_direction="RAG 系统", email="zhou@example.com", workload=85),
        User(name="程未", role="Researcher", research_direction="视觉理解", email="cheng@example.com", workload=60),
        User(name="顾行止", role="Developer", research_direction="平台工程", email="gu@example.com", workload=78),
        User(name="宋遥", role="Researcher", research_direction="大模型评测", email="song@example.com", workload=68),
        User(name="许临川", role="Frontend Engineer", research_direction="前端工程", email="xu@example.com", workload=72),
    ]
    db.session.add_all(users)
    db.session.flush()

    projects = [
        Project(code="ATLAS-RAG", name="Atlas-RAG", status="active", owner_id=users[1].id, category="AI Research", stage="alpha", progress=72, deadline=date(2026, 9, 4), summary="面向实验室知识库的检索增强问答平台。"),
        Project(code="VISIONLAB", name="VisionLab", status="active", owner_id=users[2].id, category="Computer Vision", stage="experiment", progress=54, deadline=date(2026, 9, 11), summary="多模态视觉理解实验与基准复现。"),
        Project(code="NEBULA-AGENT", name="Nebula Agent", status="at-risk", owner_id=users[3].id, category="Agent System", stage="prototype", progress=41, deadline=date(2026, 8, 29), summary="面向工作流协作的多智能体调度服务。"),
    ]
    db.session.add_all(projects)
    db.session.flush()

    cycles = [
        Cycle(cycle_key="CYCLE-2026-W34", name="Cycle 2026-W34", goal="完成 Atlas-RAG 评测闭环并压缩 VisionLab 阻塞项。", start_date=date(2026, 8, 17), end_date=date(2026, 8, 23), status="active", project_id=projects[0].id),
        Cycle(cycle_key="CYCLE-2026-W35", name="Cycle 2026-W35", goal="推进多模态复现实验和 Agent 调度接口联调。", start_date=date(2026, 8, 24), end_date=date(2026, 8, 30), status="planned", project_id=projects[1].id),
    ]
    db.session.add_all(cycles)
    db.session.flush()

    tasks = [
        Task(task_key="TASK-182", title="实现 RAG 评测流水线", description="补齐召回、重排、回答三段指标。", status="in_progress", priority="high", due_date=date(2026, 8, 18), estimate_hours=10, project_id=projects[0].id, assignee_id=users[3].id),
        Task(task_key="TASK-183", title="整理 Atlas-RAG 项目 Wiki", description="补齐部署、数据流、FAQ。", status="todo", priority="medium", due_date=date(2026, 8, 20), estimate_hours=6, project_id=projects[0].id, assignee_id=users[5].id),
        Task(task_key="TASK-184", title="复现多模态基线实验", description="确认输入分辨率与训练超参。", status="blocked", priority="high", due_date=date(2026, 8, 16), estimate_hours=12, project_id=projects[1].id, assignee_id=users[2].id),
        Task(task_key="TASK-185", title="搭建 Agent 任务调度 API", description="定义任务编排与执行状态接口。", status="in_review", priority="high", due_date=date(2026, 8, 19), estimate_hours=8, project_id=projects[2].id, assignee_id=users[3].id),
        Task(task_key="TASK-186", title="准备秋招编程测评题库", description="整理两道基础题与一道工程题。", status="todo", priority="medium", due_date=date(2026, 8, 22), estimate_hours=5, project_id=projects[2].id, assignee_id=users[1].id),
    ]
    db.session.add_all(tasks)
    db.session.flush()

    issues = [
        Issue(issue_key="ISSUE-42", title="向量召回结果存在重复片段", issue_type="Bug", status="open", priority="high", project_id=projects[0].id, reporter_id=users[4].id, assignee_id=users[3].id, related_task_id=tasks[0].id),
        Issue(issue_key="ISSUE-58", title="Vision 训练日志缺失显存快照", issue_type="Research", status="investigating", priority="medium", project_id=projects[1].id, reporter_id=users[2].id, assignee_id=users[2].id, related_task_id=tasks[2].id),
        Issue(issue_key="ISSUE-63", title="调度 API 缺少回滚策略", issue_type="Infrastructure", status="open", priority="high", project_id=projects[2].id, reporter_id=users[1].id, assignee_id=users[3].id, related_task_id=tasks[3].id),
    ]
    db.session.add_all(issues)

    experiments = [
        Experiment(experiment_key="EXP-2026-001", name="Atlas 检索召回对比", project_id=projects[0].id, researcher_id=users[4].id, hypothesis="混合检索能提升 top-5 recall。", dataset_name="LabDocs-v2", model_name="bge-m3", result_summary="Recall@5 提升 11.4%。", status="completed", recorded_on=date(2026, 8, 16)),
        Experiment(experiment_key="EXP-2026-002", name="Vision 多模态分类复现", project_id=projects[1].id, researcher_id=users[2].id, hypothesis="统一图像裁剪策略可减少波动。", dataset_name="MMBench-Subset", model_name="Qwen-VL", result_summary="待补充设备日志。", status="running", recorded_on=date(2026, 8, 17)),
        Experiment(experiment_key="EXP-2026-003", name="Agent 规划策略 A/B", project_id=projects[2].id, researcher_id=users[3].id, hypothesis="分层规划可降低失败率。", dataset_name="WorkflowBench", model_name="DeepSeek-Reasoning", result_summary="初步失败率下降 8%。", status="planned", recorded_on=date(2026, 8, 17)),
    ]
    db.session.add_all(experiments)
    db.session.flush()

    datasets = [
        Dataset(dataset_key="DATA-001", name="LabDocs", version="v2", source="Workspace Archive", kind="text", size="12.4 GB", license="Internal", hash_value="sha256:atlasv2", project_id=projects[0].id, owner_id=users[4].id),
        Dataset(dataset_key="DATA-002", name="MMBench-Subset", version="2026.08", source="Public Benchmark", kind="image-text", size="48.1 GB", license="Research", hash_value="sha256:mmbench", project_id=projects[1].id, owner_id=users[2].id),
        Dataset(dataset_key="DATA-003", name="WorkflowBench", version="v1", source="Internal Synthetic", kind="workflow", size="4.6 GB", license="Internal", hash_value="sha256:workflow", project_id=projects[2].id, owner_id=users[3].id),
    ]
    db.session.add_all(datasets)
    db.session.flush()

    models = [
        ModelRegistry(model_key="MODEL-001", name="Atlas Retriever", version="0.8", architecture="BGE", parameters="335M", checkpoint="s3://atlas/retriever-0.8", metrics="Recall@5=0.74", project_id=projects[0].id, dataset_id=datasets[0].id, owner_id=users[4].id),
        ModelRegistry(model_key="MODEL-002", name="VisionLab Baseline", version="1.1", architecture="Qwen-VL", parameters="7B", checkpoint="s3://vision/baseline-1.1", metrics="Acc=0.68", project_id=projects[1].id, dataset_id=datasets[1].id, owner_id=users[2].id),
        ModelRegistry(model_key="MODEL-003", name="Nebula Planner", version="0.3", architecture="Planner-Agent", parameters="14B", checkpoint="s3://nebula/planner-0.3", metrics="Failure Rate=-8%", project_id=projects[2].id, dataset_id=datasets[2].id, owner_id=users[3].id),
    ]
    db.session.add_all(models)

    papers = [
        Paper(paper_key="PAPER-001", title="Retrieval-Augmented Generation for Team Knowledge Systems", authors="A. Chen; B. Lin", year=2025, venue="ACL Findings", doi="10.1000/atlas-rag", url="https://example.com/atlas-rag", abstract="讨论团队知识库场景下的检索增强生成。", notes="适合作为 Atlas-RAG 的方法对齐文献。", status="reading", project_id=projects[0].id, experiment_id=experiments[0].id),
        Paper(paper_key="PAPER-002", title="Unified Multimodal Evaluation under Resource Constraints", authors="C. Zhou; D. Song", year=2026, venue="CVPR", doi="10.1000/mmbench", url="https://example.com/mmbench", abstract="分析资源约束下的多模态评测。", notes="可参考其实验模板。", status="annotated", project_id=projects[1].id, experiment_id=experiments[1].id),
        Paper(paper_key="PAPER-003", title="Planning and Recovery in Multi-Agent Workflows", authors="E. Gu; F. Xu", year=2026, venue="NeurIPS Workshop", doi="10.1000/nebula", url="https://example.com/nebula", abstract="聚焦多智能体工作流的计划与回滚。", notes="用于 Nebula Agent 的回滚策略设计。", status="reading", project_id=projects[2].id, experiment_id=experiments[2].id),
    ]
    db.session.add_all(papers)

    meetings = [
        Meeting(meeting_key="MEET-001", title="Atlas-RAG 周会", meeting_date=date(2026, 8, 17), project_id=projects[0].id, organizer_id=users[1].id, agenda="评估召回、重排与回答链路。", notes="需要补充实验日志规范。", decisions="TASK-182 保持高优先级。"),
        Meeting(meeting_key="MEET-002", title="VisionLab 阻塞梳理", meeting_date=date(2026, 8, 18), project_id=projects[1].id, organizer_id=users[2].id, agenda="定位复现实验环境差异。", notes="重点核查数据预处理。", decisions="增加显存快照记录。"),
        Meeting(meeting_key="MEET-003", title="Nebula API 联调会", meeting_date=date(2026, 8, 19), project_id=projects[2].id, organizer_id=users[3].id, agenda="梳理回滚与任务编排接口。", notes="需要补回滚接口文档。", decisions="ISSUE-63 进入本周处理。"),
    ]
    db.session.add_all(meetings)

    repositories = [
        Repository(repo_key="REPO-001", name="atlas-rag-service", provider="GitHub", url="https://github.com/example/atlas-rag-service", default_branch="main", project_id=projects[0].id, owner_id=users[3].id),
        Repository(repo_key="REPO-002", name="visionlab-benchmark", provider="GitHub", url="https://github.com/example/visionlab-benchmark", default_branch="main", project_id=projects[1].id, owner_id=users[2].id),
        Repository(repo_key="REPO-003", name="nebula-agent-core", provider="GitHub", url="https://github.com/example/nebula-agent-core", default_branch="develop", project_id=projects[2].id, owner_id=users[3].id),
    ]
    db.session.add_all(repositories)
    db.session.flush()

    servers = [
        Server(server_key="SRV-001", name="workstation-01", ip_address="10.1.0.21", os="Ubuntu 22.04", status="busy", current_user="顾行止", current_job="job-001"),
        Server(server_key="SRV-002", name="workstation-02", ip_address="10.1.0.22", os="Ubuntu 22.04", status="idle", current_user=None, current_job=None),
        Server(server_key="SRV-003", name="lab-server-01", ip_address="10.1.0.31", os="Ubuntu 20.04", status="busy", current_user="程未", current_job="job-002"),
    ]
    db.session.add_all(servers)
    db.session.flush()

    gpus = [
        GPU(gpu_key="GPU-001", name="RTX 4090", memory_gb=24, status="busy", server_id=servers[0].id),
        GPU(gpu_key="GPU-002", name="A100", memory_gb=80, status="idle", server_id=servers[1].id),
        GPU(gpu_key="GPU-003", name="A6000", memory_gb=48, status="busy", server_id=servers[2].id),
    ]
    db.session.add_all(gpus)
    db.session.flush()

    reservations = [
        GPUReservation(reservation_key="RES-001", start_time=datetime(2026, 8, 18, 9, 0), end_time=datetime(2026, 8, 18, 13, 0), user_name="顾行止", project_name="Atlas-RAG", experiment_name="EXP-2026-001", priority="high", gpu_id=gpus[0].id),
        GPUReservation(reservation_key="RES-002", start_time=datetime(2026, 8, 18, 13, 30), end_time=datetime(2026, 8, 18, 17, 30), user_name="程未", project_name="VisionLab", experiment_name="EXP-2026-002", priority="medium", gpu_id=gpus[2].id),
    ]
    db.session.add_all(reservations)
    db.session.flush()

    jobs = [
        Job(job_key="JOB-001", user_name="顾行止", command="python evaluate.py --project atlas-rag", environment="conda:zk", dataset_name="LabDocs-v2", experiment_name="EXP-2026-001", status="running", started_at=datetime(2026, 8, 18, 9, 5), duration_minutes=94, log="...", result=None, gpu_id=gpus[0].id),
        Job(job_key="JOB-002", user_name="程未", command="python train.py --config vision.yaml", environment="conda:vision", dataset_name="MMBench-Subset", experiment_name="EXP-2026-002", status="waiting", started_at=None, duration_minutes=None, log="", result=None, gpu_id=gpus[2].id),
        Job(job_key="JOB-003", user_name="周砚", command="python run_scheduler.py", environment="conda:nebula", dataset_name="WorkflowBench", experiment_name="EXP-2026-003", status="completed", started_at=datetime(2026, 8, 17, 18, 0), duration_minutes=66, log="...", result="success", gpu_id=gpus[1].id),
    ]
    db.session.add_all(jobs)

    commits = [
        Commit(commit_sha="a18f42d7c91e4d2b8d340f1b1a9e21d0f00a1111", message="feat(rag): TASK-182 add retrieval evaluation pipeline", author_name="顾行止", branch="main", files_changed=9, project_id=projects[0].id, task_id=tasks[0].id, issue_id=issues[0].id, repo_id=repositories[0].id),
        Commit(commit_sha="b77d5101e6c9443a8c9b34e8b109550ac00b2222", message="fix(vision): ISSUE-58 record gpu memory snapshots", author_name="程未", branch="experiment/logging", files_changed=4, project_id=projects[1].id, task_id=tasks[2].id, issue_id=issues[1].id, repo_id=repositories[1].id),
        Commit(commit_sha="c22e9f4ad2934ac7aa4d1297f61a2200bd003333", message="feat(agent): TASK-185 add rollback hooks for scheduler", author_name="顾行止", branch="develop", files_changed=12, project_id=projects[2].id, task_id=tasks[3].id, issue_id=issues[2].id, repo_id=repositories[2].id),
    ]
    db.session.add_all(commits)

    files = [
        FileAsset(file_key="FILE-001", name="atlas-rag-architecture.pdf", file_type="pdf", size="2.4 MB", version="v1.2", project_id=projects[0].id, owner_id=users[5].id, related_type="document", related_label="Atlas-RAG 架构说明"),
        FileAsset(file_key="FILE-002", name="visionlab-run-log-0818.txt", file_type="log", size="312 KB", version="run-0818", project_id=projects[1].id, owner_id=users[2].id, related_type="experiment", related_label="EXP-2026-002"),
        FileAsset(file_key="FILE-003", name="nebula-rollback-design.md", file_type="markdown", size="88 KB", version="draft-3", project_id=projects[2].id, owner_id=users[3].id, related_type="issue", related_label="ISSUE-63"),
        FileAsset(file_key="FILE-004", name="candidate-018-interview-notes.docx", file_type="docx", size="156 KB", version="v1", project_id=None, owner_id=users[1].id, related_type="interview", related_label="INT-018"),
    ]
    db.session.add_all(files)

    documents = [
        Document(title="Atlas-RAG 架构说明", kind="wiki", project_id=projects[0].id, author_id=users[5].id, excerpt="包含索引、召回、重排、回答生成四段流程。", status="published"),
        Document(title="多模态实验记录规范", kind="sop", project_id=None, author_id=users[0].id, excerpt="统一记录环境、数据集、模型、结果与结论。", status="published"),
        Document(title="2026 秋季工作室招新方案", kind="document", project_id=None, author_id=users[1].id, excerpt="包含 Fundamentals 与 AI Engineering 双轨方案。", status="review"),
    ]
    db.session.add_all(documents)

    notifications = [
        Notification(message="TASK-184 已逾期，请确认阻塞原因。", category="task", is_read=False, user_id=users[2].id, entity_type="task", entity_label="TASK-184"),
        Notification(message="ISSUE-42 需要补充复现步骤。", category="issue", is_read=False, user_id=users[3].id, entity_type="issue", entity_label="ISSUE-42"),
        Notification(message="MEET-001 已生成会议结论。", category="meeting", is_read=True, user_id=users[1].id, entity_type="meeting", entity_label="MEET-001"),
        Notification(message="PAPER-002 已完成标注，可关联实验。", category="paper", is_read=False, user_id=users[2].id, entity_type="paper", entity_label="PAPER-002"),
    ]
    db.session.add_all(notifications)

    batches = [
        RecruitmentBatch(batch_key="BATCH-2026-FALL", name="2026 秋季工作室招新", season="2026 秋季", status="active", track_mode="Fundamentals + AI Engineering", starts_on=date(2026, 8, 15), ends_on=date(2026, 9, 5), summary="覆盖基础编程、AI 工程与研究潜力评估。"),
        RecruitmentBatch(batch_key="BATCH-2026-AI", name="2026 AI Engineering 专项", season="2026 秋季", status="draft", track_mode="AI Engineering", starts_on=date(2026, 9, 10), ends_on=date(2026, 9, 25), summary="重点考察 AI 协作、验证与调试能力。"),
    ]
    db.session.add_all(batches)
    db.session.flush()

    candidates = [
        Candidate(candidate_key="CAND-024", name="沈渡", direction="后端工程", stage="interview", status="interview", batch_id=batches[0].id, track="AI Engineering", integrity_risk="low", assessment_score=87, interview_score=0, recommendation="进入面试"),
        Candidate(candidate_key="CAND-031", name="梁川", direction="算法研究", stage="assessment", status="assessment", batch_id=batches[0].id, track="Fundamentals", integrity_risk="moderate", assessment_score=79, interview_score=0, recommendation="继续观察"),
        Candidate(candidate_key="CAND-018", name="许青禾", direction="全栈工程", stage="offer", status="offer", batch_id=batches[0].id, track="AI Engineering", integrity_risk="low", assessment_score=91, interview_score=89, recommendation="建议录取"),
        Candidate(candidate_key="CAND-042", name="韩越", direction="平台工程", stage="screening", status="screening", batch_id=batches[1].id, track="AI Engineering", integrity_risk="low", assessment_score=0, interview_score=0, recommendation="待进入测评"),
    ]
    db.session.add_all(candidates)
    db.session.flush()

    questions = [
        Question(question_key="Q-001", title="实现最小 LRU Cache", category="algorithm", difficulty="medium", track="Fundamentals", time_limit_minutes=60, batch_id=batches[0].id),
        Question(question_key="Q-002", title="设计 RESTful 任务管理 API", category="engineering", difficulty="medium", track="Fundamentals", time_limit_minutes=90, batch_id=batches[0].id),
        Question(question_key="Q-003", title="定位并修复 RAG 评测脚本中的 Bug", category="debug", difficulty="hard", track="AI Engineering", time_limit_minutes=75, batch_id=batches[0].id),
        Question(question_key="Q-004", title="解释并改造 AI 生成的 Agent 调度代码", category="ai-engineering", difficulty="hard", track="AI Engineering", time_limit_minutes=90, batch_id=batches[1].id),
    ]
    db.session.add_all(questions)
    db.session.flush()

    attempts = [
        AssessmentAttempt(attempt_key="ATT-024-1", candidate_id=candidates[0].id, question_id=questions[2].id, score=87, status="submitted", started_at=datetime(2026, 8, 16, 19, 0), submitted_at=datetime(2026, 8, 16, 20, 8), duration_minutes=68),
        AssessmentAttempt(attempt_key="ATT-031-1", candidate_id=candidates[1].id, question_id=questions[0].id, score=79, status="submitted", started_at=datetime(2026, 8, 16, 18, 10), submitted_at=datetime(2026, 8, 16, 19, 2), duration_minutes=52),
        AssessmentAttempt(attempt_key="ATT-018-1", candidate_id=candidates[2].id, question_id=questions[1].id, score=91, status="submitted", started_at=datetime(2026, 8, 16, 17, 40), submitted_at=datetime(2026, 8, 16, 18, 58), duration_minutes=78),
    ]
    db.session.add_all(attempts)
    db.session.flush()

    submissions = [
        Submission(submission_key="SUB-024-1", attempt_id=attempts[0].id, language="Python", result="passed", passed_tests=22, total_tests=24, large_paste_count=1),
        Submission(submission_key="SUB-031-1", attempt_id=attempts[1].id, language="C++", result="passed", passed_tests=17, total_tests=20, large_paste_count=0),
        Submission(submission_key="SUB-018-1", attempt_id=attempts[2].id, language="TypeScript", result="passed", passed_tests=26, total_tests=28, large_paste_count=2),
    ]
    db.session.add_all(submissions)
    db.session.flush()

    integrity_reports = [
        CodeIntegrityReport(report_key="RPT-024", candidate_id=candidates[0].id, submission_id=submissions[0].id, risk_level="low", similarity_score=8, timeline_status="normal", debug_score="excellent", explanation_score="strong", recommendation="进入面试"),
        CodeIntegrityReport(report_key="RPT-031", candidate_id=candidates[1].id, submission_id=submissions[1].id, risk_level="moderate", similarity_score=18, timeline_status="needs review", debug_score="good", explanation_score="moderate", recommendation="继续观察"),
        CodeIntegrityReport(report_key="RPT-018", candidate_id=candidates[2].id, submission_id=submissions[2].id, risk_level="low", similarity_score=6, timeline_status="normal", debug_score="excellent", explanation_score="strong", recommendation="建议录取"),
    ]
    db.session.add_all(integrity_reports)

    interviews = [
        Interview(interview_key="INT-018", candidate_id=candidates[2].id, interviewer_id=users[1].id, scheduled_on=date(2026, 8, 17), overall_score=89, decision="pass", notes="工程判断稳定，协作表达清晰。"),
        Interview(interview_key="INT-024", candidate_id=candidates[0].id, interviewer_id=users[3].id, scheduled_on=date(2026, 8, 18), overall_score=0, decision="scheduled", notes="待进行代码讲解与调试环节。"),
    ]
    db.session.add_all(interviews)

    onboarding_tasks = [
        OnboardingTask(onboarding_key="ONB-018-1", title="阅读工作室介绍与 Git 规范", status="done", owner_id=users[1].id, candidate_id=candidates[2].id, project_id=projects[0].id),
        OnboardingTask(onboarding_key="ONB-018-2", title="完成第一条提交并同步 Wiki", status="in_progress", owner_id=users[5].id, candidate_id=candidates[2].id, project_id=projects[0].id),
        OnboardingTask(onboarding_key="ONB-024-1", title="准备面试后备忘与环境说明", status="todo", owner_id=users[3].id, candidate_id=candidates[0].id, project_id=projects[2].id),
    ]
    db.session.add_all(onboarding_tasks)

    audit_logs = [
        AuditLog(actor_name="周砚", action="create", target_type="recruitment-batch", target_label="2026 秋季工作室招新", detail="创建秋季招新批次并启用双赛道模式。", ip_address="127.0.0.1"),
        AuditLog(actor_name="顾行止", action="update", target_type="task", target_label="TASK-185", detail="任务状态从 in_progress 更新为 in_review。", ip_address="127.0.0.1"),
        AuditLog(actor_name="程未", action="upload", target_type="file", target_label="visionlab-run-log-0818.txt", detail="上传实验日志文件并关联 EXP-2026-002。", ip_address="127.0.0.1"),
        AuditLog(actor_name="周砚", action="review", target_type="integrity-report", target_label="RPT-024", detail="审阅完整性报告并推进面试。", ip_address="127.0.0.1"),
    ]
    db.session.add_all(audit_logs)

    activities = [
        Activity(actor_name="周砚", action="发布版本", entity_type="release", entity_label="Atlas-RAG v0.8", happened_at=datetime(2026, 8, 17, 10, 6, 51)),
        Activity(actor_name="程未", action="更新实验", entity_type="experiment", entity_label="EXP-2026-002", happened_at=datetime(2026, 8, 17, 10, 46, 51)),
        Activity(actor_name="顾行止", action="提交代码", entity_type="commit", entity_label="feat(api): task workflow", happened_at=datetime(2026, 8, 17, 11, 31, 51)),
        Activity(actor_name="宋遥", action="新增文档", entity_type="document", entity_label="多模态实验记录规范", happened_at=datetime(2026, 8, 17, 12, 18, 51)),
        Activity(actor_name="周砚", action="标记候选人", entity_type="candidate", entity_label="CAND-024", happened_at=datetime(2026, 8, 17, 12, 51, 51)),
        Activity(actor_name="林知行", action="更新 Cycle", entity_type="cycle", entity_label="CYCLE-2026-W34", happened_at=datetime(2026, 8, 17, 13, 5, 0)),
        Activity(actor_name="顾行止", action="新增数据集", entity_type="dataset", entity_label="WorkflowBench", happened_at=datetime(2026, 8, 17, 13, 22, 0)),
        Activity(actor_name="周砚", action="创建招新批次", entity_type="recruitment-batch", entity_label="2026 秋季工作室招新", happened_at=datetime(2026, 8, 17, 14, 5, 0)),
        Activity(actor_name="许临川", action="提交编程测评", entity_type="submission", entity_label="SUB-018-1", happened_at=datetime(2026, 8, 17, 14, 28, 0)),
        Activity(actor_name="顾行止", action="上传设计文件", entity_type="file", entity_label="nebula-rollback-design.md", happened_at=datetime(2026, 8, 18, 9, 12, 0)),
        Activity(actor_name="周砚", action="创建代码仓库", entity_type="repository", entity_label="atlas-rag-service", happened_at=datetime(2026, 8, 18, 9, 30, 0)),
    ]
    db.session.add_all(activities)

    extra_users = [
        User(name="孙砚", role="Researcher", research_direction="RAG 评测", email="sun@example.com", workload=55),
        User(name="韩冰", role="Developer", research_direction="系统平台", email="han@example.com", workload=63),
    ]
    db.session.add_all(extra_users)
    db.session.flush()

    extra_projects = [
        Project(code="ORBIT-LM", name="Orbit-LM", status="active", owner_id=extra_users[0].id, category="LLM Research", stage="beta", progress=63, deadline=date(2026, 9, 18), summary="用于模型评测、提示词实验和日志归档的工作流项目。"),
        Project(code="PULSE-OPS", name="Pulse Ops", status="active", owner_id=extra_users[1].id, category="Platform", stage="alpha", progress=47, deadline=date(2026, 9, 8), summary="工作室内部运维、审计和资源调度面板。"),
    ]
    db.session.add_all(extra_projects)
    db.session.flush()

    extra_tasks = [
        Task(task_key="TASK-187", title="补充 Orbit-LM 评测面板", description="把实验结果、日志和对比表统一在同一页。", status="todo", priority="high", due_date=date(2026, 8, 21), estimate_hours=7, project_id=extra_projects[0].id, assignee_id=extra_users[0].id),
        Task(task_key="TASK-188", title="梳理权限矩阵与后台入口", description="完善成员管理、角色管理和审计入口。", status="in_progress", priority="high", due_date=date(2026, 8, 20), estimate_hours=8, project_id=extra_projects[1].id, assignee_id=extra_users[1].id),
        Task(task_key="TASK-189", title="整理知识库首页", description="补充 Wiki、SOP 和常见问题入口。", status="todo", priority="medium", due_date=date(2026, 8, 23), estimate_hours=5, project_id=projects[0].id, assignee_id=users[5].id),
    ]
    db.session.add_all(extra_tasks)
    db.session.flush()

    extra_issues = [
        Issue(issue_key="ISSUE-70", title="Orbit-LM 结果表缺少筛选器", issue_type="Feature", status="open", priority="medium", project_id=extra_projects[0].id, reporter_id=extra_users[0].id, assignee_id=extra_users[1].id, related_task_id=extra_tasks[0].id),
        Issue(issue_key="ISSUE-71", title="后台成员页缺少角色说明", issue_type="Documentation", status="open", priority="low", project_id=extra_projects[1].id, reporter_id=extra_users[1].id, assignee_id=users[1].id, related_task_id=extra_tasks[1].id),
    ]
    db.session.add_all(extra_issues)

    extra_experiments = [
        Experiment(experiment_key="EXP-2026-004", name="Orbit Prompt Sweep", project_id=extra_projects[0].id, researcher_id=extra_users[0].id, hypothesis="提示词分组会提升答案稳定性。", dataset_name="PromptBench", model_name="DeepSeek-V4", result_summary="需要继续补充对比表。", status="running", recorded_on=date(2026, 8, 18)),
        Experiment(experiment_key="EXP-2026-005", name="Ops Permission Matrix", project_id=extra_projects[1].id, researcher_id=extra_users[1].id, hypothesis="角色矩阵可以降低误操作率。", dataset_name="WorkspaceLogs", model_name="Rule Engine", result_summary="初版已可用于后台。", status="completed", recorded_on=date(2026, 8, 18)),
    ]
    db.session.add_all(extra_experiments)
    db.session.flush()

    extra_datasets = [
        Dataset(dataset_key="DATA-004", name="PromptBench", version="v1", source="Internal Synthetic", kind="text", size="3.2 GB", license="Internal", hash_value="sha256:promptbench", project_id=extra_projects[0].id, owner_id=extra_users[0].id),
        Dataset(dataset_key="DATA-005", name="WorkspaceLogs", version="2026.08", source="Workspace Export", kind="log", size="1.1 GB", license="Internal", hash_value="sha256:workspacelogs", project_id=extra_projects[1].id, owner_id=extra_users[1].id),
    ]
    db.session.add_all(extra_datasets)
    db.session.flush()

    extra_models = [
        ModelRegistry(model_key="MODEL-004", name="Orbit Ranker", version="0.2", architecture="Transformer Ranker", parameters="1.3B", checkpoint="s3://orbit/ranker-0.2", metrics="MRR=0.81", project_id=extra_projects[0].id, dataset_id=extra_datasets[0].id, owner_id=extra_users[0].id),
        ModelRegistry(model_key="MODEL-005", name="Ops Rule Assistant", version="0.1", architecture="Rules+LLM", parameters="3B", checkpoint="s3://ops/rules-0.1", metrics="Accuracy=0.92", project_id=extra_projects[1].id, dataset_id=extra_datasets[1].id, owner_id=extra_users[1].id),
    ]
    db.session.add_all(extra_models)

    extra_documents = [
        Document(title="Orbit-LM 评测说明", kind="wiki", project_id=extra_projects[0].id, author_id=extra_users[0].id, excerpt="记录 prompt sweep、指标和复现实验步骤。", status="published"),
        Document(title="权限矩阵草案", kind="sop", project_id=extra_projects[1].id, author_id=extra_users[1].id, excerpt="成员、角色和后台操作边界。", status="draft"),
    ]
    db.session.add_all(extra_documents)

    extra_batches = [
        RecruitmentBatch(batch_key="BATCH-2026-SUMMER", name="2026 夏季特招", season="2026 夏季", status="closed", track_mode="Research + Engineering", starts_on=date(2026, 6, 1), ends_on=date(2026, 6, 20), summary="补充实验室基础岗位候选人。"),
    ]
    db.session.add_all(extra_batches)
    db.session.flush()

    extra_candidates = [
        Candidate(candidate_key="CAND-055", name="林澈", direction="实验平台", stage="screening", status="screening", batch_id=extra_batches[0].id, track="Engineering", integrity_risk="low", assessment_score=82, interview_score=0, recommendation="进入测评"),
        Candidate(candidate_key="CAND-056", name="周见", direction="知识工程", stage="assessment", status="assessment", batch_id=extra_batches[0].id, track="Research", integrity_risk="moderate", assessment_score=76, interview_score=0, recommendation="继续观察"),
    ]
    db.session.add_all(extra_candidates)
    db.session.flush()

    extra_questions = [
        Question(question_key="Q-005", title="实现一个任务看板排序接口", category="engineering", difficulty="easy", track="Engineering", time_limit_minutes=45, batch_id=extra_batches[0].id),
        Question(question_key="Q-006", title="解释一个知识库检索失败案例", category="analysis", difficulty="medium", track="Research", time_limit_minutes=50, batch_id=extra_batches[0].id),
    ]
    db.session.add_all(extra_questions)
    db.session.flush()

    extra_attempts = [
        AssessmentAttempt(attempt_key="ATT-055-1", candidate_id=extra_candidates[0].id, question_id=extra_questions[0].id, score=82, status="submitted", started_at=datetime(2026, 6, 11, 10, 0), submitted_at=datetime(2026, 6, 11, 10, 41), duration_minutes=41),
        AssessmentAttempt(attempt_key="ATT-056-1", candidate_id=extra_candidates[1].id, question_id=extra_questions[1].id, score=76, status="submitted", started_at=datetime(2026, 6, 12, 14, 0), submitted_at=datetime(2026, 6, 12, 14, 46), duration_minutes=46),
    ]
    db.session.add_all(extra_attempts)
    db.session.flush()

    extra_submissions = [
        Submission(submission_key="SUB-055-1", attempt_id=extra_attempts[0].id, language="TypeScript", result="passed", passed_tests=18, total_tests=20, large_paste_count=0),
        Submission(submission_key="SUB-056-1", attempt_id=extra_attempts[1].id, language="Python", result="passed", passed_tests=16, total_tests=18, large_paste_count=1),
    ]
    db.session.add_all(extra_submissions)
    db.session.flush()

    extra_integrity = [
        CodeIntegrityReport(report_key="RPT-055", candidate_id=extra_candidates[0].id, submission_id=extra_submissions[0].id, risk_level="low", similarity_score=10, timeline_status="normal", debug_score="good", explanation_score="good", recommendation="进入面试"),
        CodeIntegrityReport(report_key="RPT-056", candidate_id=extra_candidates[1].id, submission_id=extra_submissions[1].id, risk_level="moderate", similarity_score=16, timeline_status="needs review", debug_score="moderate", explanation_score="good", recommendation="继续观察"),
    ]
    db.session.add_all(extra_integrity)

    extra_interviews = [
        Interview(interview_key="INT-055", candidate_id=extra_candidates[0].id, interviewer_id=users[1].id, scheduled_on=date(2026, 6, 15), overall_score=84, decision="pass", notes="平台工程理解扎实。"),
        Interview(interview_key="INT-056", candidate_id=extra_candidates[1].id, interviewer_id=users[0].id, scheduled_on=date(2026, 6, 16), overall_score=78, decision="waitlist", notes="需要补充知识结构化表达。"),
    ]
    db.session.add_all(extra_interviews)

    extra_onboarding = [
        OnboardingTask(onboarding_key="ONB-055-1", title="阅读工作室协作规范", status="done", owner_id=users[1].id, candidate_id=extra_candidates[0].id, project_id=extra_projects[1].id),
        OnboardingTask(onboarding_key="ONB-056-1", title="补充知识库使用说明", status="todo", owner_id=users[0].id, candidate_id=extra_candidates[1].id, project_id=projects[0].id),
    ]
    db.session.add_all(extra_onboarding)

    extra_commits = [
        Commit(commit_sha="d11e42d7c91e4d2b8d340f1b1a9e21d0f00a4444", message="feat(ops): TASK-188 add admin role matrix", author_name="韩冰", branch="main", files_changed=7, project_id=extra_projects[1].id, task_id=extra_tasks[1].id, issue_id=extra_issues[1].id, repo_id=repositories[2].id),
        Commit(commit_sha="e22e42d7c91e4d2b8d340f1b1a9e21d0f00a5555", message="feat(research): EXP-2026-004 prompt sweep results", author_name="孙砚", branch="experiment/prompt-sweep", files_changed=5, project_id=extra_projects[0].id, task_id=extra_tasks[0].id, issue_id=extra_issues[0].id, repo_id=repositories[0].id),
    ]
    db.session.add_all(extra_commits)

    extra_files = [
        FileAsset(file_key="FILE-005", name="orbit-prompt-sweep.csv", file_type="csv", size="42 KB", version="v1", project_id=extra_projects[0].id, owner_id=extra_users[0].id, related_type="experiment", related_label="EXP-2026-004"),
        FileAsset(file_key="FILE-006", name="role-matrix-outline.md", file_type="markdown", size="28 KB", version="v1", project_id=extra_projects[1].id, owner_id=extra_users[1].id, related_type="admin", related_label="权限管理"),
    ]
    db.session.add_all(extra_files)

    extra_meetings = [
        Meeting(meeting_key="MEET-004", title="权限管理评审", meeting_date=date(2026, 8, 18), project_id=extra_projects[1].id, organizer_id=extra_users[1].id, agenda="确认角色、界面与审计口径。", notes="需要将二级导航固定到管理域。", decisions="先上权限矩阵页面。"),
    ]
    db.session.add_all(extra_meetings)

    extra_servers = [
        Server(server_key="SRV-004", name="gpu-node-02", ip_address="10.1.0.41", os="Ubuntu 22.04", status="idle", current_user=None, current_job=None),
    ]
    db.session.add_all(extra_servers)
    db.session.flush()

    extra_gpus = [
        GPU(gpu_key="GPU-004", name="H100", memory_gb=80, status="idle", server_id=extra_servers[0].id),
    ]
    db.session.add_all(extra_gpus)
    db.session.flush()

    extra_reservations = [
        GPUReservation(reservation_key="RES-003", start_time=datetime(2026, 8, 19, 9, 0), end_time=datetime(2026, 8, 19, 12, 0), user_name="孙砚", project_name="Orbit-LM", experiment_name="EXP-2026-004", priority="high", gpu_id=extra_gpus[0].id),
    ]
    db.session.add_all(extra_reservations)
    db.session.flush()

    extra_jobs = [
        Job(job_key="JOB-004", user_name="韩冰", command="python admin_panel.py", environment="conda:ops", dataset_name="WorkspaceLogs", experiment_name="EXP-2026-005", status="running", started_at=datetime(2026, 8, 18, 15, 20), duration_minutes=34, log="...", result=None, gpu_id=extra_gpus[0].id),
    ]
    db.session.add_all(extra_jobs)

    extra_notifications = [
        Notification(message="TASK-188 已分配给韩冰", category="task", is_read=False, user_id=extra_users[1].id, entity_type="task", entity_label="TASK-188"),
        Notification(message="EXP-2026-004 已开始运行", category="experiment", is_read=False, user_id=extra_users[0].id, entity_type="experiment", entity_label="EXP-2026-004"),
    ]
    db.session.add_all(extra_notifications)

    db.session.commit()


if __name__ == "__main__":
    ensure_database()
    app = create_app()
    with app.app_context():
        db.drop_all()
        db.create_all()
        seed()
        print("database initialized")
