from datetime import date

from flask import Blueprint, request

from ..extensions import db
from ..models import (
    Activity,
    AuditLog,
    AssessmentAttempt,
    Candidate,
    CodeIntegrityReport,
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
    Paper,
    Project,
    Repository,
    Question,
    RecruitmentBatch,
    Commit,
    OnboardingTask,
    Submission,
    Server,
    Task,
    User,
)
from ..services.ai_service import generate_workspace_summary
from ..services.dashboard import (
    build_dashboard_payload,
    serialize_audit_log,
    serialize_attempt,
    serialize_batch,
    serialize_candidate,
    serialize_commit,
    serialize_cycle,
    serialize_dataset,
    serialize_document,
    serialize_experiment,
    serialize_file_asset,
    serialize_gpu,
    serialize_gpu_reservation,
    serialize_integrity,
    serialize_interview,
    serialize_issue,
    serialize_job,
    serialize_onboarding_task,
    serialize_meeting,
    serialize_model,
    serialize_paper,
    serialize_repository,
    serialize_question,
    serialize_project,
    serialize_submission,
    serialize_task,
)

api_bp = Blueprint("api", __name__)

ROLE_MATRIX = [
    {
        "role": "Owner",
        "scope": "Workspace",
        "canManageMembers": True,
        "canManagePermissions": True,
        "canManageProjects": True,
        "canManageRecruitment": True,
        "canManageInfrastructure": True,
        "canManageKnowledge": True,
        "canRunAI": True,
    },
    {
        "role": "Administrator",
        "scope": "Workspace",
        "canManageMembers": True,
        "canManagePermissions": True,
        "canManageProjects": True,
        "canManageRecruitment": True,
        "canManageInfrastructure": True,
        "canManageKnowledge": True,
        "canRunAI": True,
    },
    {
        "role": "PI / Advisor",
        "scope": "Workspace",
        "canManageMembers": False,
        "canManagePermissions": False,
        "canManageProjects": True,
        "canManageRecruitment": True,
        "canManageInfrastructure": False,
        "canManageKnowledge": True,
        "canRunAI": True,
    },
    {
        "role": "Project Lead",
        "scope": "Project",
        "canManageMembers": False,
        "canManagePermissions": False,
        "canManageProjects": True,
        "canManageRecruitment": True,
        "canManageInfrastructure": False,
        "canManageKnowledge": True,
        "canRunAI": True,
    },
    {
        "role": "Researcher",
        "scope": "Project",
        "canManageMembers": False,
        "canManagePermissions": False,
        "canManageProjects": False,
        "canManageRecruitment": False,
        "canManageInfrastructure": False,
        "canManageKnowledge": True,
        "canRunAI": True,
    },
    {
        "role": "Developer",
        "scope": "Project",
        "canManageMembers": False,
        "canManagePermissions": False,
        "canManageProjects": False,
        "canManageRecruitment": False,
        "canManageInfrastructure": True,
        "canManageKnowledge": True,
        "canRunAI": True,
    },
    {
        "role": "Member",
        "scope": "Project",
        "canManageMembers": False,
        "canManagePermissions": False,
        "canManageProjects": False,
        "canManageRecruitment": False,
        "canManageInfrastructure": False,
        "canManageKnowledge": True,
        "canRunAI": True,
    },
    {
        "role": "Guest",
        "scope": "Project",
        "canManageMembers": False,
        "canManagePermissions": False,
        "canManageProjects": False,
        "canManageRecruitment": False,
        "canManageInfrastructure": False,
        "canManageKnowledge": False,
        "canRunAI": False,
    },
]


def add_activity(actor_name, action, entity_type, entity_label):
    db.session.add(
        Activity(
            actor_name=actor_name,
            action=action,
            entity_type=entity_type,
            entity_label=entity_label,
        )
    )


def serialize_member(member):
    return {
        "id": member.id,
        "name": member.name,
        "role": member.role,
        "researchDirection": member.research_direction,
        "email": member.email,
        "workload": member.workload,
    }


@api_bp.get("/bootstrap")
def bootstrap():
    return build_dashboard_payload()


@api_bp.get("/projects")
def get_projects():
    return {"items": [serialize_project(item) for item in Project.query.order_by(Project.updated_at.desc()).all()]}


@api_bp.get("/projects/<int:project_id>")
def get_project(project_id):
    project = Project.query.get_or_404(project_id)
    return serialize_project(project)


@api_bp.get("/projects/<int:project_id>/bundle")
def get_project_bundle(project_id):
    project = Project.query.get_or_404(project_id)
    return {
        "project": serialize_project(project),
        "tasks": [serialize_task(item) for item in Task.query.filter(Task.project_id == project.id).order_by(Task.due_date.asc()).all()],
        "issues": [serialize_issue(item) for item in Issue.query.filter(Issue.project_id == project.id).order_by(Issue.updated_at.desc()).all()],
        "experiments": [serialize_experiment(item) for item in Experiment.query.filter(Experiment.project_id == project.id).order_by(Experiment.recorded_on.desc()).all()],
        "datasets": [serialize_dataset(item) for item in Dataset.query.filter(Dataset.project_id == project.id).order_by(Dataset.updated_at.desc()).all()],
        "models": [serialize_model(item) for item in ModelRegistry.query.filter(ModelRegistry.project_id == project.id).order_by(ModelRegistry.updated_at.desc()).all()],
        "papers": [serialize_paper(item) for item in Paper.query.filter(Paper.project_id == project.id).order_by(Paper.year.desc()).all()],
        "meetings": [serialize_meeting(item) for item in Meeting.query.filter(Meeting.project_id == project.id).order_by(Meeting.meeting_date.desc()).all()],
        "documents": [serialize_document(item) for item in Document.query.filter(Document.project_id == project.id).order_by(Document.updated_at.desc()).all()],
        "cycles": [serialize_cycle(item) for item in Cycle.query.filter(Cycle.project_id == project.id).order_by(Cycle.start_date.desc()).all()],
        "repositories": [serialize_repository(item) for item in Repository.query.filter(Repository.project_id == project.id).order_by(Repository.updated_at.desc()).all()],
        "commits": [serialize_commit(item) for item in Commit.query.filter(Commit.project_id == project.id).order_by(Commit.created_at.desc()).all()],
        "files": [serialize_file_asset(item) for item in FileAsset.query.filter(FileAsset.project_id == project.id).order_by(FileAsset.updated_at.desc()).all()],
    }


@api_bp.post("/projects")
def create_project():
    data = request.get_json()
    owner = User.query.get_or_404(data["ownerId"])
    project = Project(
        code=data["code"],
        name=data["name"],
        status=data.get("status", "active"),
        owner_id=owner.id,
        category=data.get("category", "research"),
        stage=data.get("stage", "research"),
        progress=data.get("progress", 0),
        summary=data.get("summary"),
        deadline=date.fromisoformat(data["deadline"]) if data.get("deadline") else None,
    )
    db.session.add(project)
    add_activity(owner.name, "创建项目", "project", project.name)
    db.session.commit()
    return serialize_project(project), 201


@api_bp.get("/cycles")
def get_cycles():
    return {"items": [serialize_cycle(item) for item in Cycle.query.order_by(Cycle.start_date.desc()).all()]}


@api_bp.get("/tasks")
def get_tasks():
    status = request.args.get("status")
    query = Task.query
    if status:
        query = query.filter(Task.status == status)
    return {"items": [serialize_task(item) for item in query.order_by(Task.due_date.asc()).all()]}


@api_bp.post("/tasks")
def create_task():
    data = request.get_json()
    assignee = User.query.get_or_404(data["assigneeId"])
    project = Project.query.get_or_404(data["projectId"])
    task = Task(
        task_key=data["taskKey"],
        title=data["title"],
        description=data.get("description"),
        status=data.get("status", "todo"),
        priority=data.get("priority", "medium"),
        due_date=date.fromisoformat(data["dueDate"]) if data.get("dueDate") else None,
        estimate_hours=data.get("estimateHours", 0),
        assignee_id=assignee.id,
        project_id=project.id,
    )
    db.session.add(task)
    add_activity(assignee.name, "领取任务", "task", task.title)
    db.session.commit()
    return serialize_task(task), 201


@api_bp.patch("/tasks/<int:task_id>")
def update_task(task_id):
    task = Task.query.get_or_404(task_id)
    data = request.get_json()
    if "status" in data:
        task.status = data["status"]
    if "priority" in data:
        task.priority = data["priority"]
    if "dueDate" in data:
        task.due_date = date.fromisoformat(data["dueDate"]) if data["dueDate"] else None
    add_activity(task.assignee.name, "更新任务", "task", task.title)
    db.session.commit()
    return serialize_task(task)


@api_bp.get("/issues")
def get_issues():
    return {"items": [serialize_issue(item) for item in Issue.query.order_by(Issue.updated_at.desc()).all()]}


@api_bp.get("/experiments")
def get_experiments():
    return {"items": [serialize_experiment(item) for item in Experiment.query.order_by(Experiment.recorded_on.desc()).all()]}


@api_bp.post("/experiments")
def create_experiment():
    data = request.get_json()
    experiment = Experiment(
        experiment_key=data["experimentKey"],
        name=data["name"],
        project_id=data["projectId"],
        researcher_id=data["researcherId"],
        hypothesis=data.get("hypothesis"),
        dataset_name=data.get("datasetName"),
        model_name=data.get("modelName"),
        result_summary=data.get("resultSummary"),
        status=data.get("status", "planned"),
        recorded_on=date.fromisoformat(data["recordedOn"]) if data.get("recordedOn") else date.today(),
    )
    db.session.add(experiment)
    researcher = User.query.get(experiment.researcher_id)
    add_activity(researcher.name if researcher else "系统", "记录实验", "experiment", experiment.name)
    db.session.commit()
    return serialize_experiment(experiment), 201


@api_bp.get("/datasets")
def get_datasets():
    return {"items": [serialize_dataset(item) for item in Dataset.query.order_by(Dataset.updated_at.desc()).all()]}


@api_bp.get("/models")
def get_models():
    return {"items": [serialize_model(item) for item in ModelRegistry.query.order_by(ModelRegistry.updated_at.desc()).all()]}


@api_bp.get("/papers")
def get_papers():
    return {"items": [serialize_paper(item) for item in Paper.query.order_by(Paper.year.desc(), Paper.updated_at.desc()).all()]}


@api_bp.get("/meetings")
def get_meetings():
    return {"items": [serialize_meeting(item) for item in Meeting.query.order_by(Meeting.meeting_date.desc()).all()]}


@api_bp.get("/documents")
def get_documents():
    return {"items": [serialize_document(item) for item in Document.query.order_by(Document.updated_at.desc()).all()]}


@api_bp.get("/repositories")
def get_repositories():
    return {"items": [serialize_repository(item) for item in Repository.query.order_by(Repository.updated_at.desc()).all()]}


@api_bp.get("/commits")
def get_commits():
    return {"items": [serialize_commit(item) for item in Commit.query.order_by(Commit.created_at.desc()).all()]}


@api_bp.get("/files")
def get_files():
    return {"items": [serialize_file_asset(item) for item in FileAsset.query.order_by(FileAsset.updated_at.desc()).all()]}


@api_bp.get("/audit")
def get_audit_logs():
    return {"items": [serialize_audit_log(item) for item in AuditLog.query.order_by(AuditLog.created_at.desc()).all()]}


@api_bp.get("/onboarding")
def get_onboarding():
    return {"items": [serialize_onboarding_task(item) for item in OnboardingTask.query.order_by(OnboardingTask.created_at.desc()).all()]}


@api_bp.get("/resources/servers")
def get_servers():
    return {"items": [serialize_server(item) for item in Server.query.order_by(Server.updated_at.desc()).all()]}


@api_bp.get("/resources/gpus")
def get_gpus():
    return {"items": [serialize_gpu(item) for item in GPU.query.order_by(GPU.updated_at.desc()).all()]}


@api_bp.get("/resources/reservations")
def get_reservations():
    return {"items": [serialize_gpu_reservation(item) for item in GPUReservation.query.order_by(GPUReservation.start_time.desc()).all()]}


@api_bp.get("/resources/jobs")
def get_jobs():
    return {"items": [serialize_job(item) for item in Job.query.order_by(Job.created_at.desc()).all()]}


@api_bp.get("/members")
def get_members():
    return {
        "items": [serialize_member(item) for item in User.query.order_by(User.workload.desc()).all()]
    }


@api_bp.get("/admin/roles")
def get_roles():
    return {"items": ROLE_MATRIX}


@api_bp.patch("/admin/members/<int:member_id>")
def update_member(member_id):
    member = User.query.get_or_404(member_id)
    data = request.get_json() or {}
    if "role" in data:
        member.role = data["role"]
    if "researchDirection" in data:
        member.research_direction = data["researchDirection"]
    if "workload" in data:
        member.workload = int(data["workload"])
    db.session.commit()
    add_activity("Administrator", "更新成员", "member", member.name)
    return serialize_member(member)


@api_bp.get("/notifications")
def get_notifications():
    return {
        "items": [
            {
                "id": item.id,
                "message": item.message,
                "category": item.category,
                "isRead": item.is_read,
                "user": item.user.name if item.user else None,
                "entityType": item.entity_type,
                "entityLabel": item.entity_label,
            }
            for item in Notification.query.order_by(Notification.created_at.desc()).all()
        ]
    }


@api_bp.get("/recruitment/batches")
def get_batches():
    return {"items": [serialize_batch(item) for item in RecruitmentBatch.query.order_by(RecruitmentBatch.starts_on.desc()).all()]}


@api_bp.get("/recruitment/questions")
def get_questions():
    return {"items": [serialize_question(item) for item in Question.query.order_by(Question.updated_at.desc()).all()]}


@api_bp.get("/recruitment/candidates")
def get_candidates():
    return {"items": [serialize_candidate(item) for item in Candidate.query.order_by(Candidate.assessment_score.desc()).all()]}


@api_bp.get("/recruitment/candidates/<int:candidate_id>")
def get_candidate_detail(candidate_id):
    candidate = Candidate.query.get_or_404(candidate_id)
    return {
        "candidate": serialize_candidate(candidate),
        "batch": serialize_batch(candidate.batch) if candidate.batch else None,
        "attempts": [
            serialize_attempt(item)
            for item in AssessmentAttempt.query.filter(AssessmentAttempt.candidate_id == candidate.id)
            .order_by(AssessmentAttempt.started_at.desc())
            .all()
        ],
        "submissions": [
            serialize_submission(item)
            for item in Submission.query.join(AssessmentAttempt, Submission.attempt_id == AssessmentAttempt.id)
            .filter(AssessmentAttempt.candidate_id == candidate.id)
            .order_by(Submission.updated_at.desc())
            .all()
        ],
        "integrityReports": [
            serialize_integrity(item)
            for item in CodeIntegrityReport.query.filter(CodeIntegrityReport.candidate_id == candidate.id)
            .order_by(CodeIntegrityReport.updated_at.desc())
            .all()
        ],
        "interviews": [
            serialize_interview(item)
            for item in Interview.query.filter(Interview.candidate_id == candidate.id)
            .order_by(Interview.scheduled_on.desc())
            .all()
        ],
        "onboardingTasks": [
            serialize_onboarding_task(item)
            for item in OnboardingTask.query.filter(OnboardingTask.candidate_id == candidate.id)
            .order_by(OnboardingTask.updated_at.desc())
            .all()
        ],
    }


@api_bp.get("/recruitment/attempts")
def get_attempts():
    return {"items": [serialize_attempt(item) for item in AssessmentAttempt.query.order_by(AssessmentAttempt.started_at.desc()).all()]}


@api_bp.get("/recruitment/submissions")
def get_submissions():
    return {"items": [serialize_submission(item) for item in Submission.query.order_by(Submission.updated_at.desc()).all()]}


@api_bp.get("/recruitment/integrity")
def get_integrity_reports():
    return {"items": [serialize_integrity(item) for item in CodeIntegrityReport.query.order_by(CodeIntegrityReport.updated_at.desc()).all()]}


@api_bp.get("/recruitment/interviews")
def get_interviews():
    return {"items": [serialize_interview(item) for item in Interview.query.order_by(Interview.scheduled_on.desc()).all()]}


@api_bp.get("/search")
def search():
    query = (request.args.get("q") or "").strip()
    if not query:
        return {"items": []}
    q = f"%{query}%"
    results = []
    project_hits = Project.query.filter(Project.name.ilike(q) | Project.code.ilike(q)).all()
    task_hits = Task.query.filter(Task.title.ilike(q) | Task.task_key.ilike(q)).all()
    issue_hits = Issue.query.filter(Issue.title.ilike(q) | Issue.issue_key.ilike(q)).all()
    document_hits = Document.query.filter(Document.title.ilike(q)).all()
    experiment_hits = Experiment.query.filter(Experiment.name.ilike(q) | Experiment.experiment_key.ilike(q)).all()
    candidate_hits = Candidate.query.filter(
        Candidate.name.ilike(q) | Candidate.candidate_key.ilike(q) | Candidate.direction.ilike(q)
    ).all()
    file_hits = FileAsset.query.filter(FileAsset.name.ilike(q) | FileAsset.file_key.ilike(q)).all()
    commit_hits = Commit.query.filter(Commit.message.ilike(q) | Commit.commit_sha.ilike(q)).all()
    server_hits = Server.query.filter(Server.name.ilike(q) | Server.server_key.ilike(q)).all()
    gpu_hits = GPU.query.filter(GPU.name.ilike(q) | GPU.gpu_key.ilike(q)).all()
    job_hits = Job.query.filter(Job.job_key.ilike(q) | Job.command.ilike(q)).all()
    for item in project_hits:
        results.append({"key": f"project-{item.id}", "type": "project", "label": item.name, "meta": item.code, "id": item.id})
    for item in task_hits:
        results.append({"key": f"task-{item.id}", "type": "task", "label": item.title, "meta": item.task_key, "id": item.id})
    for item in issue_hits:
        results.append({"key": f"issue-{item.id}", "type": "issue", "label": item.title, "meta": item.issue_key, "id": item.id})
    for item in document_hits:
        results.append({"key": f"document-{item.id}", "type": "document", "label": item.title, "meta": item.kind, "id": item.id})
    for item in experiment_hits:
        results.append({"key": f"experiment-{item.id}", "type": "experiment", "label": item.name, "meta": item.experiment_key, "id": item.id})
    for item in candidate_hits:
        results.append({"key": f"candidate-{item.id}", "type": "candidate", "label": item.name, "meta": item.candidate_key, "id": item.id})
    for item in file_hits:
        results.append({"key": f"file-{item.id}", "type": "file", "label": item.name, "meta": item.file_key, "id": item.id})
    for item in commit_hits:
        results.append({"key": f"commit-{item.id}", "type": "commit", "label": item.message, "meta": item.commit_sha[:8], "id": item.id})
    for item in server_hits:
        results.append({"key": f"server-{item.id}", "type": "server", "label": item.name, "meta": item.server_key, "id": item.id})
    for item in gpu_hits:
        results.append({"key": f"gpu-{item.id}", "type": "gpu", "label": item.name, "meta": item.gpu_key, "id": item.id})
    for item in job_hits:
        results.append({"key": f"job-{item.id}", "type": "job", "label": item.command, "meta": item.job_key, "id": item.id})
    return {"items": results[:50]}


@api_bp.post("/ai/summary")
def ai_summary():
    payload = build_dashboard_payload()
    prompt = (request.get_json() or {}).get("prompt", "总结当前工作区进展")
    return generate_workspace_summary(payload, prompt)
