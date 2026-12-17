from datetime import date, datetime

from .extensions import db


class TimestampMixin:
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(
        db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False
    )


class User(TimestampMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    role = db.Column(db.String(80), nullable=False)
    research_direction = db.Column(db.String(120), nullable=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    workload = db.Column(db.Integer, default=0, nullable=False)


class Project(TimestampMixin, db.Model):
    __tablename__ = "projects"

    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(32), unique=True, nullable=False)
    name = db.Column(db.String(120), nullable=False)
    status = db.Column(db.String(32), nullable=False)
    owner_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    category = db.Column(db.String(50), nullable=False)
    stage = db.Column(db.String(50), nullable=False)
    progress = db.Column(db.Integer, default=0, nullable=False)
    deadline = db.Column(db.Date, nullable=True)
    summary = db.Column(db.Text, nullable=True)

    owner = db.relationship("User")


class Cycle(TimestampMixin, db.Model):
    __tablename__ = "cycles"

    id = db.Column(db.Integer, primary_key=True)
    cycle_key = db.Column(db.String(32), unique=True, nullable=False)
    name = db.Column(db.String(120), nullable=False)
    goal = db.Column(db.String(255), nullable=False)
    start_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date, nullable=False)
    status = db.Column(db.String(32), default="active", nullable=False)
    project_id = db.Column(db.Integer, db.ForeignKey("projects.id"), nullable=False)

    project = db.relationship("Project")


class Task(TimestampMixin, db.Model):
    __tablename__ = "tasks"

    id = db.Column(db.Integer, primary_key=True)
    task_key = db.Column(db.String(32), unique=True, nullable=False)
    title = db.Column(db.String(160), nullable=False)
    description = db.Column(db.Text, nullable=True)
    status = db.Column(db.String(32), nullable=False)
    priority = db.Column(db.String(32), nullable=False)
    due_date = db.Column(db.Date, nullable=True)
    estimate_hours = db.Column(db.Integer, default=0, nullable=False)
    project_id = db.Column(db.Integer, db.ForeignKey("projects.id"), nullable=False)
    assignee_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)

    project = db.relationship("Project")
    assignee = db.relationship("User")


class Issue(TimestampMixin, db.Model):
    __tablename__ = "issues"

    id = db.Column(db.Integer, primary_key=True)
    issue_key = db.Column(db.String(32), unique=True, nullable=False)
    title = db.Column(db.String(160), nullable=False)
    issue_type = db.Column(db.String(50), nullable=False)
    status = db.Column(db.String(32), nullable=False)
    priority = db.Column(db.String(32), nullable=False)
    project_id = db.Column(db.Integer, db.ForeignKey("projects.id"), nullable=False)
    reporter_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    assignee_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)
    related_task_id = db.Column(db.Integer, db.ForeignKey("tasks.id"), nullable=True)

    project = db.relationship("Project")
    reporter = db.relationship("User", foreign_keys=[reporter_id])
    assignee = db.relationship("User", foreign_keys=[assignee_id])
    related_task = db.relationship("Task")


class Experiment(TimestampMixin, db.Model):
    __tablename__ = "experiments"

    id = db.Column(db.Integer, primary_key=True)
    experiment_key = db.Column(db.String(32), unique=True, nullable=False)
    name = db.Column(db.String(160), nullable=False)
    project_id = db.Column(db.Integer, db.ForeignKey("projects.id"), nullable=False)
    researcher_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    hypothesis = db.Column(db.Text, nullable=True)
    dataset_name = db.Column(db.String(120), nullable=True)
    model_name = db.Column(db.String(120), nullable=True)
    result_summary = db.Column(db.Text, nullable=True)
    recorded_on = db.Column(db.Date, default=date.today, nullable=False)
    status = db.Column(db.String(32), default="planned", nullable=False)

    project = db.relationship("Project")
    researcher = db.relationship("User")


class Dataset(TimestampMixin, db.Model):
    __tablename__ = "datasets"

    id = db.Column(db.Integer, primary_key=True)
    dataset_key = db.Column(db.String(32), unique=True, nullable=False)
    name = db.Column(db.String(160), nullable=False)
    version = db.Column(db.String(32), nullable=False)
    source = db.Column(db.String(120), nullable=False)
    kind = db.Column(db.String(50), nullable=False)
    size = db.Column(db.String(50), nullable=False)
    license = db.Column(db.String(80), nullable=True)
    hash_value = db.Column(db.String(128), nullable=True)
    project_id = db.Column(db.Integer, db.ForeignKey("projects.id"), nullable=False)
    owner_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)

    project = db.relationship("Project")
    owner = db.relationship("User")


class ModelRegistry(TimestampMixin, db.Model):
    __tablename__ = "models"

    id = db.Column(db.Integer, primary_key=True)
    model_key = db.Column(db.String(32), unique=True, nullable=False)
    name = db.Column(db.String(160), nullable=False)
    version = db.Column(db.String(32), nullable=False)
    architecture = db.Column(db.String(120), nullable=False)
    parameters = db.Column(db.String(120), nullable=False)
    checkpoint = db.Column(db.String(255), nullable=True)
    metrics = db.Column(db.String(255), nullable=True)
    project_id = db.Column(db.Integer, db.ForeignKey("projects.id"), nullable=False)
    dataset_id = db.Column(db.Integer, db.ForeignKey("datasets.id"), nullable=True)
    owner_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)

    project = db.relationship("Project")
    dataset = db.relationship("Dataset")
    owner = db.relationship("User")


class Paper(TimestampMixin, db.Model):
    __tablename__ = "papers"

    id = db.Column(db.Integer, primary_key=True)
    paper_key = db.Column(db.String(32), unique=True, nullable=False)
    title = db.Column(db.String(220), nullable=False)
    authors = db.Column(db.String(255), nullable=False)
    year = db.Column(db.Integer, nullable=False)
    venue = db.Column(db.String(120), nullable=False)
    doi = db.Column(db.String(120), nullable=True)
    url = db.Column(db.String(255), nullable=True)
    abstract = db.Column(db.Text, nullable=True)
    notes = db.Column(db.Text, nullable=True)
    status = db.Column(db.String(32), default="reading", nullable=False)
    project_id = db.Column(db.Integer, db.ForeignKey("projects.id"), nullable=False)
    experiment_id = db.Column(db.Integer, db.ForeignKey("experiments.id"), nullable=True)

    project = db.relationship("Project")
    experiment = db.relationship("Experiment")


class Meeting(TimestampMixin, db.Model):
    __tablename__ = "meetings"

    id = db.Column(db.Integer, primary_key=True)
    meeting_key = db.Column(db.String(32), unique=True, nullable=False)
    title = db.Column(db.String(160), nullable=False)
    meeting_date = db.Column(db.Date, nullable=False)
    project_id = db.Column(db.Integer, db.ForeignKey("projects.id"), nullable=False)
    organizer_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    agenda = db.Column(db.Text, nullable=True)
    notes = db.Column(db.Text, nullable=True)
    decisions = db.Column(db.Text, nullable=True)

    project = db.relationship("Project")
    organizer = db.relationship("User")


class Document(TimestampMixin, db.Model):
    __tablename__ = "documents"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(160), nullable=False)
    kind = db.Column(db.String(50), nullable=False)
    project_id = db.Column(db.Integer, db.ForeignKey("projects.id"), nullable=True)
    author_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    excerpt = db.Column(db.Text, nullable=True)
    status = db.Column(db.String(32), default="draft", nullable=False)

    project = db.relationship("Project")
    author = db.relationship("User")


class Notification(TimestampMixin, db.Model):
    __tablename__ = "notifications"

    id = db.Column(db.Integer, primary_key=True)
    message = db.Column(db.String(255), nullable=False)
    category = db.Column(db.String(50), nullable=False)
    is_read = db.Column(db.Boolean, default=False, nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    entity_type = db.Column(db.String(50), nullable=True)
    entity_label = db.Column(db.String(160), nullable=True)

    user = db.relationship("User")


class RecruitmentBatch(TimestampMixin, db.Model):
    __tablename__ = "recruitment_batches"

    id = db.Column(db.Integer, primary_key=True)
    batch_key = db.Column(db.String(32), unique=True, nullable=False)
    name = db.Column(db.String(120), nullable=False)
    season = db.Column(db.String(50), nullable=False)
    status = db.Column(db.String(32), nullable=False)
    track_mode = db.Column(db.String(50), nullable=False)
    starts_on = db.Column(db.Date, nullable=False)
    ends_on = db.Column(db.Date, nullable=False)
    summary = db.Column(db.Text, nullable=True)


class Candidate(TimestampMixin, db.Model):
    __tablename__ = "candidates"

    id = db.Column(db.Integer, primary_key=True)
    candidate_key = db.Column(db.String(32), unique=True, nullable=False)
    name = db.Column(db.String(80), nullable=False)
    direction = db.Column(db.String(80), nullable=False)
    stage = db.Column(db.String(32), nullable=False)
    integrity_risk = db.Column(db.String(32), nullable=False)
    assessment_score = db.Column(db.Integer, default=0, nullable=False)
    interview_score = db.Column(db.Integer, default=0, nullable=False)
    recommendation = db.Column(db.String(80), nullable=False)
    batch_id = db.Column(db.Integer, db.ForeignKey("recruitment_batches.id"), nullable=False)
    track = db.Column(db.String(50), nullable=False)
    status = db.Column(db.String(32), nullable=False)

    batch = db.relationship("RecruitmentBatch")


class Question(TimestampMixin, db.Model):
    __tablename__ = "questions"

    id = db.Column(db.Integer, primary_key=True)
    question_key = db.Column(db.String(32), unique=True, nullable=False)
    title = db.Column(db.String(160), nullable=False)
    category = db.Column(db.String(50), nullable=False)
    difficulty = db.Column(db.String(32), nullable=False)
    track = db.Column(db.String(50), nullable=False)
    time_limit_minutes = db.Column(db.Integer, nullable=False)
    batch_id = db.Column(db.Integer, db.ForeignKey("recruitment_batches.id"), nullable=False)

    batch = db.relationship("RecruitmentBatch")


class AssessmentAttempt(TimestampMixin, db.Model):
    __tablename__ = "assessment_attempts"

    id = db.Column(db.Integer, primary_key=True)
    attempt_key = db.Column(db.String(32), unique=True, nullable=False)
    candidate_id = db.Column(db.Integer, db.ForeignKey("candidates.id"), nullable=False)
    question_id = db.Column(db.Integer, db.ForeignKey("questions.id"), nullable=False)
    score = db.Column(db.Integer, nullable=False)
    status = db.Column(db.String(32), nullable=False)
    started_at = db.Column(db.DateTime, nullable=False)
    submitted_at = db.Column(db.DateTime, nullable=True)
    duration_minutes = db.Column(db.Integer, nullable=False)

    candidate = db.relationship("Candidate")
    question = db.relationship("Question")


class Submission(TimestampMixin, db.Model):
    __tablename__ = "submissions"

    id = db.Column(db.Integer, primary_key=True)
    submission_key = db.Column(db.String(32), unique=True, nullable=False)
    attempt_id = db.Column(db.Integer, db.ForeignKey("assessment_attempts.id"), nullable=False)
    language = db.Column(db.String(32), nullable=False)
    result = db.Column(db.String(32), nullable=False)
    passed_tests = db.Column(db.Integer, nullable=False)
    total_tests = db.Column(db.Integer, nullable=False)
    large_paste_count = db.Column(db.Integer, default=0, nullable=False)

    attempt = db.relationship("AssessmentAttempt")


class CodeIntegrityReport(TimestampMixin, db.Model):
    __tablename__ = "code_integrity_reports"

    id = db.Column(db.Integer, primary_key=True)
    report_key = db.Column(db.String(32), unique=True, nullable=False)
    candidate_id = db.Column(db.Integer, db.ForeignKey("candidates.id"), nullable=False)
    submission_id = db.Column(db.Integer, db.ForeignKey("submissions.id"), nullable=False)
    risk_level = db.Column(db.String(32), nullable=False)
    similarity_score = db.Column(db.Integer, nullable=False)
    timeline_status = db.Column(db.String(50), nullable=False)
    debug_score = db.Column(db.String(50), nullable=False)
    explanation_score = db.Column(db.String(50), nullable=False)
    recommendation = db.Column(db.String(80), nullable=False)

    candidate = db.relationship("Candidate")
    submission = db.relationship("Submission")


class Interview(TimestampMixin, db.Model):
    __tablename__ = "interviews"

    id = db.Column(db.Integer, primary_key=True)
    interview_key = db.Column(db.String(32), unique=True, nullable=False)
    candidate_id = db.Column(db.Integer, db.ForeignKey("candidates.id"), nullable=False)
    interviewer_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    scheduled_on = db.Column(db.Date, nullable=False)
    overall_score = db.Column(db.Integer, nullable=False)
    decision = db.Column(db.String(32), nullable=False)
    notes = db.Column(db.Text, nullable=True)

    candidate = db.relationship("Candidate")
    interviewer = db.relationship("User")


class Repository(TimestampMixin, db.Model):
    __tablename__ = "repositories"

    id = db.Column(db.Integer, primary_key=True)
    repo_key = db.Column(db.String(32), unique=True, nullable=False)
    name = db.Column(db.String(160), nullable=False)
    provider = db.Column(db.String(50), nullable=False)
    url = db.Column(db.String(255), nullable=False)
    default_branch = db.Column(db.String(80), nullable=False)
    project_id = db.Column(db.Integer, db.ForeignKey("projects.id"), nullable=False)
    owner_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)

    project = db.relationship("Project")
    owner = db.relationship("User")


class Commit(TimestampMixin, db.Model):
    __tablename__ = "commits"

    id = db.Column(db.Integer, primary_key=True)
    commit_sha = db.Column(db.String(64), unique=True, nullable=False)
    message = db.Column(db.String(255), nullable=False)
    author_name = db.Column(db.String(80), nullable=False)
    branch = db.Column(db.String(80), nullable=False)
    files_changed = db.Column(db.Integer, default=0, nullable=False)
    project_id = db.Column(db.Integer, db.ForeignKey("projects.id"), nullable=False)
    task_id = db.Column(db.Integer, db.ForeignKey("tasks.id"), nullable=True)
    issue_id = db.Column(db.Integer, db.ForeignKey("issues.id"), nullable=True)
    repo_id = db.Column(db.Integer, db.ForeignKey("repositories.id"), nullable=False)

    project = db.relationship("Project")
    task = db.relationship("Task")
    issue = db.relationship("Issue")
    repository = db.relationship("Repository")


class FileAsset(TimestampMixin, db.Model):
    __tablename__ = "file_assets"

    id = db.Column(db.Integer, primary_key=True)
    file_key = db.Column(db.String(32), unique=True, nullable=False)
    name = db.Column(db.String(255), nullable=False)
    file_type = db.Column(db.String(50), nullable=False)
    size = db.Column(db.String(50), nullable=False)
    version = db.Column(db.String(32), nullable=True)
    project_id = db.Column(db.Integer, db.ForeignKey("projects.id"), nullable=True)
    owner_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    related_type = db.Column(db.String(50), nullable=True)
    related_label = db.Column(db.String(160), nullable=True)

    project = db.relationship("Project")
    owner = db.relationship("User")


class AuditLog(TimestampMixin, db.Model):
    __tablename__ = "audit_logs"

    id = db.Column(db.Integer, primary_key=True)
    actor_name = db.Column(db.String(80), nullable=False)
    action = db.Column(db.String(160), nullable=False)
    target_type = db.Column(db.String(50), nullable=False)
    target_label = db.Column(db.String(160), nullable=False)
    detail = db.Column(db.Text, nullable=True)
    ip_address = db.Column(db.String(64), nullable=True)


class OnboardingTask(TimestampMixin, db.Model):
    __tablename__ = "onboarding_tasks"

    id = db.Column(db.Integer, primary_key=True)
    onboarding_key = db.Column(db.String(32), unique=True, nullable=False)
    title = db.Column(db.String(160), nullable=False)
    status = db.Column(db.String(32), nullable=False)
    owner_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    candidate_id = db.Column(db.Integer, db.ForeignKey("candidates.id"), nullable=True)
    project_id = db.Column(db.Integer, db.ForeignKey("projects.id"), nullable=True)

    owner = db.relationship("User")
    candidate = db.relationship("Candidate")
    project = db.relationship("Project")


class Server(TimestampMixin, db.Model):
    __tablename__ = "servers"

    id = db.Column(db.Integer, primary_key=True)
    server_key = db.Column(db.String(32), unique=True, nullable=False)
    name = db.Column(db.String(120), nullable=False)
    ip_address = db.Column(db.String(64), nullable=False)
    os = db.Column(db.String(80), nullable=False)
    status = db.Column(db.String(32), nullable=False)
    current_user = db.Column(db.String(80), nullable=True)
    current_job = db.Column(db.String(160), nullable=True)


class GPU(TimestampMixin, db.Model):
    __tablename__ = "gpus"

    id = db.Column(db.Integer, primary_key=True)
    gpu_key = db.Column(db.String(32), unique=True, nullable=False)
    name = db.Column(db.String(120), nullable=False)
    memory_gb = db.Column(db.Integer, nullable=False)
    status = db.Column(db.String(32), nullable=False)
    server_id = db.Column(db.Integer, db.ForeignKey("servers.id"), nullable=False)

    server = db.relationship("Server")


class GPUReservation(TimestampMixin, db.Model):
    __tablename__ = "gpu_reservations"

    id = db.Column(db.Integer, primary_key=True)
    reservation_key = db.Column(db.String(32), unique=True, nullable=False)
    start_time = db.Column(db.DateTime, nullable=False)
    end_time = db.Column(db.DateTime, nullable=False)
    user_name = db.Column(db.String(80), nullable=False)
    project_name = db.Column(db.String(120), nullable=False)
    experiment_name = db.Column(db.String(160), nullable=True)
    priority = db.Column(db.String(32), nullable=False)
    gpu_id = db.Column(db.Integer, db.ForeignKey("gpus.id"), nullable=False)

    gpu = db.relationship("GPU")


class Job(TimestampMixin, db.Model):
    __tablename__ = "jobs"

    id = db.Column(db.Integer, primary_key=True)
    job_key = db.Column(db.String(32), unique=True, nullable=False)
    user_name = db.Column(db.String(80), nullable=False)
    command = db.Column(db.String(255), nullable=False)
    environment = db.Column(db.String(120), nullable=False)
    dataset_name = db.Column(db.String(120), nullable=True)
    experiment_name = db.Column(db.String(160), nullable=True)
    status = db.Column(db.String(32), nullable=False)
    started_at = db.Column(db.DateTime, nullable=True)
    duration_minutes = db.Column(db.Integer, nullable=True)
    log = db.Column(db.Text, nullable=True)
    result = db.Column(db.Text, nullable=True)
    gpu_id = db.Column(db.Integer, db.ForeignKey("gpus.id"), nullable=False)

    gpu = db.relationship("GPU")


class Activity(TimestampMixin, db.Model):
    __tablename__ = "activities"

    id = db.Column(db.Integer, primary_key=True)
    actor_name = db.Column(db.String(80), nullable=False)
    action = db.Column(db.String(160), nullable=False)
    entity_type = db.Column(db.String(50), nullable=False)
    entity_label = db.Column(db.String(160), nullable=False)
    happened_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
