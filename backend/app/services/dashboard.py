from datetime import date

from sqlalchemy import func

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
    FileAsset,
    Interview,
    Issue,
    Meeting,
    ModelRegistry,
    Notification,
    Paper,
    Project,
    Repository,
    Question,
    RecruitmentBatch,
    Commit,
    OnboardingTask,
    GPU,
    GPUReservation,
    Job,
    Server,
    Submission,
    Task,
    User,
)


def serialize_project(project):
    return {
        "id": project.id,
        "code": project.code,
        "name": project.name,
        "status": project.status,
        "category": project.category,
        "stage": project.stage,
        "progress": project.progress,
        "deadline": project.deadline.isoformat() if project.deadline else None,
        "owner": project.owner.name if project.owner else None,
        "summary": project.summary,
    }


def serialize_cycle(cycle):
    return {
        "id": cycle.id,
        "cycleKey": cycle.cycle_key,
        "name": cycle.name,
        "goal": cycle.goal,
        "project": cycle.project.name if cycle.project else None,
        "startDate": cycle.start_date.isoformat(),
        "endDate": cycle.end_date.isoformat(),
        "status": cycle.status,
    }


def serialize_task(task):
    return {
        "id": task.id,
        "taskKey": task.task_key,
        "title": task.title,
        "description": task.description,
        "status": task.status,
        "priority": task.priority,
        "dueDate": task.due_date.isoformat() if task.due_date else None,
        "estimateHours": task.estimate_hours,
        "project": task.project.name if task.project else None,
        "assignee": task.assignee.name if task.assignee else None,
    }


def serialize_issue(issue):
    return {
        "id": issue.id,
        "issueKey": issue.issue_key,
        "title": issue.title,
        "issueType": issue.issue_type,
        "status": issue.status,
        "priority": issue.priority,
        "project": issue.project.name if issue.project else None,
        "reporter": issue.reporter.name if issue.reporter else None,
        "assignee": issue.assignee.name if issue.assignee else "未分配",
    }


def serialize_experiment(experiment):
    return {
        "id": experiment.id,
        "experimentKey": experiment.experiment_key,
        "name": experiment.name,
        "project": experiment.project.name if experiment.project else None,
        "researcher": experiment.researcher.name if experiment.researcher else None,
        "datasetName": experiment.dataset_name,
        "modelName": experiment.model_name,
        "status": experiment.status,
        "recordedOn": experiment.recorded_on.isoformat() if experiment.recorded_on else None,
        "resultSummary": experiment.result_summary,
    }


def serialize_dataset(dataset):
    return {
        "id": dataset.id,
        "datasetKey": dataset.dataset_key,
        "name": dataset.name,
        "version": dataset.version,
        "source": dataset.source,
        "kind": dataset.kind,
        "size": dataset.size,
        "license": dataset.license,
        "project": dataset.project.name if dataset.project else None,
        "owner": dataset.owner.name if dataset.owner else None,
    }


def serialize_model(model):
    return {
        "id": model.id,
        "modelKey": model.model_key,
        "name": model.name,
        "version": model.version,
        "architecture": model.architecture,
        "parameters": model.parameters,
        "checkpoint": model.checkpoint,
        "metrics": model.metrics,
        "project": model.project.name if model.project else None,
        "dataset": model.dataset.name if model.dataset else None,
        "owner": model.owner.name if model.owner else None,
    }


def serialize_paper(paper):
    return {
        "id": paper.id,
        "paperKey": paper.paper_key,
        "title": paper.title,
        "authors": paper.authors,
        "year": paper.year,
        "venue": paper.venue,
        "status": paper.status,
        "project": paper.project.name if paper.project else None,
        "doi": paper.doi,
    }


def serialize_meeting(meeting):
    return {
        "id": meeting.id,
        "meetingKey": meeting.meeting_key,
        "title": meeting.title,
        "meetingDate": meeting.meeting_date.isoformat(),
        "project": meeting.project.name if meeting.project else None,
        "organizer": meeting.organizer.name if meeting.organizer else None,
        "agenda": meeting.agenda,
        "decisions": meeting.decisions,
    }


def serialize_repository(repo):
    return {
        "id": repo.id,
        "repoKey": repo.repo_key,
        "name": repo.name,
        "provider": repo.provider,
        "url": repo.url,
        "defaultBranch": repo.default_branch,
        "project": repo.project.name if repo.project else None,
        "owner": repo.owner.name if repo.owner else None,
    }


def serialize_commit(commit):
    return {
        "id": commit.id,
        "commitSha": commit.commit_sha,
        "message": commit.message,
        "authorName": commit.author_name,
        "branch": commit.branch,
        "filesChanged": commit.files_changed,
        "project": commit.project.name if commit.project else None,
        "task": commit.task.task_key if commit.task else None,
        "issue": commit.issue.issue_key if commit.issue else None,
        "repository": commit.repository.name if commit.repository else None,
    }


def serialize_file_asset(file_asset):
    return {
        "id": file_asset.id,
        "fileKey": file_asset.file_key,
        "name": file_asset.name,
        "fileType": file_asset.file_type,
        "size": file_asset.size,
        "version": file_asset.version,
        "project": file_asset.project.name if file_asset.project else "Workspace",
        "owner": file_asset.owner.name if file_asset.owner else None,
        "relatedType": file_asset.related_type,
        "relatedLabel": file_asset.related_label,
    }


def serialize_audit_log(log):
    return {
        "id": log.id,
        "actorName": log.actor_name,
        "action": log.action,
        "targetType": log.target_type,
        "targetLabel": log.target_label,
        "detail": log.detail,
        "ipAddress": log.ip_address,
        "createdAt": log.created_at.isoformat(),
    }


def serialize_onboarding_task(task):
    return {
        "id": task.id,
        "onboardingKey": task.onboarding_key,
        "title": task.title,
        "status": task.status,
        "owner": task.owner.name if task.owner else None,
        "candidate": task.candidate.name if task.candidate else None,
        "project": task.project.name if task.project else None,
    }


def serialize_server(server):
    return {
        "id": server.id,
        "serverKey": server.server_key,
        "name": server.name,
        "ipAddress": server.ip_address,
        "os": server.os,
        "status": server.status,
        "currentUser": server.current_user,
        "currentJob": server.current_job,
    }


def serialize_gpu(gpu):
    return {
        "id": gpu.id,
        "gpuKey": gpu.gpu_key,
        "name": gpu.name,
        "memoryGb": gpu.memory_gb,
        "status": gpu.status,
        "server": gpu.server.name if gpu.server else None,
    }


def serialize_gpu_reservation(reservation):
    return {
        "id": reservation.id,
        "reservationKey": reservation.reservation_key,
        "startTime": reservation.start_time.isoformat(),
        "endTime": reservation.end_time.isoformat(),
        "userName": reservation.user_name,
        "projectName": reservation.project_name,
        "experimentName": reservation.experiment_name,
        "priority": reservation.priority,
        "gpu": reservation.gpu.name if reservation.gpu else None,
    }


def serialize_job(job):
    return {
        "id": job.id,
        "jobKey": job.job_key,
        "userName": job.user_name,
        "command": job.command,
        "environment": job.environment,
        "datasetName": job.dataset_name,
        "experimentName": job.experiment_name,
        "status": job.status,
        "startedAt": job.started_at.isoformat() if job.started_at else None,
        "durationMinutes": job.duration_minutes,
        "gpu": job.gpu.name if job.gpu else None,
        "result": job.result,
    }


def serialize_document(document):
    return {
        "id": document.id,
        "title": document.title,
        "kind": document.kind,
        "project": document.project.name if document.project else "Workspace",
        "author": document.author.name if document.author else None,
        "status": document.status,
        "excerpt": document.excerpt,
    }


def serialize_notification(notification):
    return {
        "id": notification.id,
        "message": notification.message,
        "category": notification.category,
        "isRead": notification.is_read,
        "entityType": notification.entity_type,
        "entityLabel": notification.entity_label,
    }


def serialize_candidate(candidate):
    return {
        "id": candidate.id,
        "candidateKey": candidate.candidate_key,
        "name": candidate.name,
        "direction": candidate.direction,
        "stage": candidate.stage,
        "status": candidate.status,
        "track": candidate.track,
        "batch": candidate.batch.name if candidate.batch else None,
        "integrityRisk": candidate.integrity_risk,
        "assessmentScore": candidate.assessment_score,
        "interviewScore": candidate.interview_score,
        "recommendation": candidate.recommendation,
    }


def serialize_batch(batch):
    return {
        "id": batch.id,
        "batchKey": batch.batch_key,
        "name": batch.name,
        "season": batch.season,
        "status": batch.status,
        "trackMode": batch.track_mode,
        "startsOn": batch.starts_on.isoformat(),
        "endsOn": batch.ends_on.isoformat(),
        "summary": batch.summary,
    }


def serialize_question(question):
    return {
        "id": question.id,
        "questionKey": question.question_key,
        "title": question.title,
        "category": question.category,
        "difficulty": question.difficulty,
        "track": question.track,
        "timeLimitMinutes": question.time_limit_minutes,
        "batch": question.batch.name if question.batch else None,
    }


def serialize_attempt(attempt):
    return {
        "id": attempt.id,
        "attemptKey": attempt.attempt_key,
        "candidate": attempt.candidate.name if attempt.candidate else None,
        "question": attempt.question.title if attempt.question else None,
        "score": attempt.score,
        "status": attempt.status,
        "startedAt": attempt.started_at.isoformat(),
        "submittedAt": attempt.submitted_at.isoformat() if attempt.submitted_at else None,
        "durationMinutes": attempt.duration_minutes,
    }


def serialize_submission(submission):
    return {
        "id": submission.id,
        "submissionKey": submission.submission_key,
        "candidate": submission.attempt.candidate.name if submission.attempt else None,
        "language": submission.language,
        "result": submission.result,
        "passedTests": submission.passed_tests,
        "totalTests": submission.total_tests,
        "largePasteCount": submission.large_paste_count,
    }


def serialize_integrity(report):
    return {
        "id": report.id,
        "reportKey": report.report_key,
        "candidate": report.candidate.name if report.candidate else None,
        "riskLevel": report.risk_level,
        "similarityScore": report.similarity_score,
        "timelineStatus": report.timeline_status,
        "debugScore": report.debug_score,
        "explanationScore": report.explanation_score,
        "recommendation": report.recommendation,
    }


def serialize_interview(interview):
    return {
        "id": interview.id,
        "interviewKey": interview.interview_key,
        "candidate": interview.candidate.name if interview.candidate else None,
        "interviewer": interview.interviewer.name if interview.interviewer else None,
        "scheduledOn": interview.scheduled_on.isoformat(),
        "overallScore": interview.overall_score,
        "decision": interview.decision,
        "notes": interview.notes,
    }


def serialize_activity(activity):
    return {
        "id": activity.id,
        "actorName": activity.actor_name,
        "action": activity.action,
        "entityType": activity.entity_type,
        "entityLabel": activity.entity_label,
        "happenedAt": activity.happened_at.isoformat(),
    }


def build_dashboard_payload():
    today = date.today().isoformat()
    stats = {
        "projectCount": Project.query.count(),
        "taskCount": Task.query.count(),
        "issueCount": Issue.query.count(),
        "runningExperiments": Experiment.query.filter(
            Experiment.status.in_(["running", "planned"])
        ).count(),
        "datasetCount": Dataset.query.count(),
        "modelCount": ModelRegistry.query.count(),
        "paperCount": Paper.query.count(),
        "meetingCount": Meeting.query.count(),
        "batchCount": RecruitmentBatch.query.count(),
        "questionCount": Question.query.count(),
        "attemptCount": AssessmentAttempt.query.count(),
        "submissionCount": Submission.query.count(),
        "integrityReportCount": CodeIntegrityReport.query.count(),
        "interviewCount": Interview.query.count(),
        "repositoryCount": Repository.query.count(),
        "commitCount": Commit.query.count(),
        "fileCount": FileAsset.query.count(),
        "auditCount": AuditLog.query.count(),
        "onboardingCount": OnboardingTask.query.count(),
        "serverCount": Server.query.count(),
        "gpuCount": GPU.query.count(),
        "gpuReservationCount": GPUReservation.query.count(),
        "jobCount": Job.query.count(),
        "candidateCount": Candidate.query.count(),
        "documentCount": Document.query.count(),
        "memberCount": User.query.count(),
        "overdueTaskCount": Task.query.filter(
            Task.due_date < date.today(), Task.status != "done"
        ).count(),
    }

    workload = (
        User.query.with_entities(User.name, User.workload)
        .order_by(User.workload.desc())
        .limit(6)
        .all()
    )

    health = (
        Project.query.with_entities(
            Project.name,
            Project.progress,
            Project.status,
            func.count(Task.id).label("task_count"),
        )
        .outerjoin(Task, Task.project_id == Project.id)
        .group_by(Project.id)
        .order_by(Project.progress.desc())
        .all()
    )

    return {
        "today": today,
        "stats": stats,
        "projects": [serialize_project(item) for item in Project.query.order_by(Project.updated_at.desc()).limit(8).all()],
        "cycles": [serialize_cycle(item) for item in Cycle.query.order_by(Cycle.start_date.desc()).limit(6).all()],
        "tasks": [serialize_task(item) for item in Task.query.order_by(Task.due_date.asc(), Task.priority.asc()).limit(12).all()],
        "issues": [serialize_issue(item) for item in Issue.query.order_by(Issue.updated_at.desc()).limit(8).all()],
        "experiments": [serialize_experiment(item) for item in Experiment.query.order_by(Experiment.recorded_on.desc()).limit(8).all()],
        "datasets": [serialize_dataset(item) for item in Dataset.query.order_by(Dataset.updated_at.desc()).limit(8).all()],
        "models": [serialize_model(item) for item in ModelRegistry.query.order_by(ModelRegistry.updated_at.desc()).limit(8).all()],
        "papers": [serialize_paper(item) for item in Paper.query.order_by(Paper.year.desc()).limit(8).all()],
        "meetings": [serialize_meeting(item) for item in Meeting.query.order_by(Meeting.meeting_date.desc()).limit(8).all()],
        "documents": [serialize_document(item) for item in Document.query.order_by(Document.updated_at.desc()).limit(8).all()],
        "repositories": [serialize_repository(item) for item in Repository.query.order_by(Repository.updated_at.desc()).limit(8).all()],
        "commits": [serialize_commit(item) for item in Commit.query.order_by(Commit.created_at.desc()).limit(12).all()],
        "files": [serialize_file_asset(item) for item in FileAsset.query.order_by(FileAsset.updated_at.desc()).limit(10).all()],
        "auditLogs": [serialize_audit_log(item) for item in AuditLog.query.order_by(AuditLog.created_at.desc()).limit(12).all()],
        "onboardingTasks": [serialize_onboarding_task(item) for item in OnboardingTask.query.order_by(OnboardingTask.created_at.desc()).limit(10).all()],
        "servers": [serialize_server(item) for item in Server.query.order_by(Server.updated_at.desc()).limit(8).all()],
        "gpus": [serialize_gpu(item) for item in GPU.query.order_by(GPU.updated_at.desc()).limit(12).all()],
        "gpuReservations": [serialize_gpu_reservation(item) for item in GPUReservation.query.order_by(GPUReservation.start_time.desc()).limit(10).all()],
        "jobs": [serialize_job(item) for item in Job.query.order_by(Job.created_at.desc()).limit(10).all()],
        "members": [
            {
                "id": item.id,
                "name": item.name,
                "role": item.role,
                "researchDirection": item.research_direction,
                "email": item.email,
                "workload": item.workload,
            }
            for item in User.query.order_by(User.workload.desc()).limit(12).all()
        ],
        "notifications": [serialize_notification(item) for item in Notification.query.order_by(Notification.created_at.desc()).limit(8).all()],
        "batches": [serialize_batch(item) for item in RecruitmentBatch.query.order_by(RecruitmentBatch.starts_on.desc()).limit(8).all()],
        "questions": [serialize_question(item) for item in Question.query.order_by(Question.updated_at.desc()).limit(10).all()],
        "attempts": [serialize_attempt(item) for item in AssessmentAttempt.query.order_by(AssessmentAttempt.started_at.desc()).limit(10).all()],
        "submissions": [serialize_submission(item) for item in Submission.query.order_by(Submission.updated_at.desc()).limit(10).all()],
        "integrityReports": [serialize_integrity(item) for item in CodeIntegrityReport.query.order_by(CodeIntegrityReport.updated_at.desc()).limit(10).all()],
        "interviews": [serialize_interview(item) for item in Interview.query.order_by(Interview.scheduled_on.desc()).limit(10).all()],
        "candidates": [serialize_candidate(item) for item in Candidate.query.order_by(Candidate.assessment_score.desc()).limit(10).all()],
        "activities": [serialize_activity(item) for item in Activity.query.order_by(Activity.happened_at.desc()).limit(12).all()],
        "workload": [{"name": item.name, "value": item.workload} for item in workload],
        "health": [
            {
                "name": item.name,
                "progress": item.progress,
                "status": item.status,
                "taskCount": item.task_count,
            }
            for item in health
        ],
    }
