"""مولّد تلقائياً — مكتبة gh_project_v2 لـ APL.

مكتبة gh_project_v2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gh_project_v2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GH_PROJECT_V2_FUNCS = {
    "غ_بروجيكت_ف_2_بروجيكتس_ف_2_بروجيكتس_V_2_كلينت": "gh_project_v2.projects_v2.ProjectsV2Client",
    "غ_بروجيكت_ف_2_بروجيكتس_ف_2_بروجيكتس_V_2_كلينت_جلب_بروجيكت": "gh_project_v2.projects_v2.ProjectsV2Client.get_project",
    "غ_بروجيكت_ف_2_بروجيكتس_ف_2_بروجيكتس_V_2_كلينت_جلب_ريبوسيتوري": "gh_project_v2.projects_v2.ProjectsV2Client.get_repository",
    "غ_بروجيكت_ف_2_بروجيكتس_ف_2_بروجيكتس_V_2_كلينت_جلب_لابيل": "gh_project_v2.projects_v2.ProjectsV2Client.get_label",
    "غ_بروجيكت_ف_2_بروجيكتس_ف_2_بروجيكتس_V_2_كلينت_جلب_ميليستون": "gh_project_v2.projects_v2.ProjectsV2Client.get_milestone",
    "غ_بروجيكت_ف_2_بروجيكتس_ف_2_بروجيكتس_V_2_كلينت_جلب_ورجانيزاتيون": "gh_project_v2.projects_v2.ProjectsV2Client.get_organization",
    "غ_بروجيكت_ف_2_بروجيكتس_ف_2_بروجيكتس_V_2_كلينت_جلب_وسير": "gh_project_v2.projects_v2.ProjectsV2Client.get_user",
    "غ_بروجيكت_ف_2_بروجيكتس_ف_2_بروجيكتس_V_2_كلينت_جلب_يسوي": "gh_project_v2.projects_v2.ProjectsV2Client.get_issue",
    "غ_بروجيكت_ف_2_بروجيكتس_ف_2_بروجيكتس_V_2_كلينت_سيرتش": "gh_project_v2.projects_v2.ProjectsV2Client.search",
    "غ_بروجيكت_ف_2_بروجيكتس_ف_2_بروجيكتس_V_2_كلينت_قائمة_بروجيكت_فيلدس": "gh_project_v2.projects_v2.ProjectsV2Client.list_project_fields",
    "غ_بروجيكت_ف_2_كلينت_جراف_QL_كلينت": "gh_project_v2.client.GraphQLClient",
    "غ_بروجيكت_ف_2_كلينت_جراف_QL_كلينت_يكسيكوت": "gh_project_v2.client.GraphQLClient.execute",
    "غ_بروجيكت_ف_2_كلينتس_سيرتش_نوع": "gh_project_v2.clients.SearchType",
    "غ_بروجيكت_ف_2_كويريس_حمّل_كويري": "gh_project_v2.queries.load_query",
    "غ_بروجيكت_ف_2_موديلس_بروجيكت_بروجيكت": "gh_project_v2.models.project.Project",
    "غ_بروجيكت_ف_2_موديلس_بروجيكت_بروجيكت_جد_فيلد_حسب_اسم": "gh_project_v2.models.project.Project.find_field_by_name",
    "غ_بروجيكت_ف_2_موديلس_بروجيكت_بروجيكت_جلب": "gh_project_v2.models.project.Project.get",
    "غ_بروجيكت_ف_2_موديلس_بروجيكت_بروجيكت_جلب_تيمس": "gh_project_v2.models.project.Project.get_teams",
    "غ_بروجيكت_ف_2_موديلس_بروجيكت_بروجيكت_جلب_ريبوسيتوريس": "gh_project_v2.models.project.Project.get_repositories",
    "غ_بروجيكت_ف_2_موديلس_بروجيكت_بروجيكت_جلب_عروض": "gh_project_v2.models.project.Project.get_views",
    "غ_بروجيكت_ف_2_موديلس_بروجيكت_بروجيكت_جلب_عناصر": "gh_project_v2.models.project.Project.get_items",
    "غ_بروجيكت_ف_2_موديلس_بروجيكت_بروجيكت_جلب_فيلدس": "gh_project_v2.models.project.Project.get_fields",
    "غ_بروجيكت_ف_2_موديلس_بروجيكت_بروجيكت_جلب_وركفلوس": "gh_project_v2.models.project.Project.get_workflows",
    "غ_بروجيكت_ف_2_موديلس_بروجيكت_بروجيكت_فروم_ريسبونس": "gh_project_v2.models.project.Project.from_response",
    "غ_بروجيكت_ف_2_موديلس_بول_ريكويست_بول_ريكويست": "gh_project_v2.models.pull_request.PullRequest",
    "غ_بروجيكت_ف_2_موديلس_بول_ريكويست_بول_ريكويست_جلب": "gh_project_v2.models.pull_request.PullRequest.get",
    "غ_بروجيكت_ف_2_موديلس_بول_ريكويست_بول_ريكويست_جلب_تيميلين": "gh_project_v2.models.pull_request.PullRequest.get_timeline",
    "غ_بروجيكت_ف_2_موديلس_بول_ريكويست_بول_ريكويست_جلب_كومينتس": "gh_project_v2.models.pull_request.PullRequest.get_comments",
    "غ_بروجيكت_ف_2_موديلس_بول_ريكويست_بول_ريكويست_فروم_ريسبونس": "gh_project_v2.models.pull_request.PullRequest.from_response",
    "غ_بروجيكت_ف_2_موديلس_تيم_تيم": "gh_project_v2.models.team.Team",
    "غ_بروجيكت_ف_2_موديلس_تيم_تيم_جلب": "gh_project_v2.models.team.Team.get",
    "غ_بروجيكت_ف_2_موديلس_تيم_تيم_فروم_ريسبونس": "gh_project_v2.models.team.Team.from_response",
    "غ_بروجيكت_ف_2_موديلس_خيار_خيار": "gh_project_v2.models.option.Option",
    "غ_بروجيكت_ف_2_موديلس_خيار_خيار_جلب": "gh_project_v2.models.option.Option.get",
    "غ_بروجيكت_ف_2_موديلس_خيار_خيار_فروم_ريسبونس": "gh_project_v2.models.option.Option.from_response",
    "غ_بروجيكت_ف_2_موديلس_درافت_يسوي_درافت_يسوي": "gh_project_v2.models.draft_issue.DraftIssue",
    "غ_بروجيكت_ف_2_موديلس_درافت_يسوي_درافت_يسوي_فروم_ريسبونس": "gh_project_v2.models.draft_issue.DraftIssue.from_response",
    "غ_بروجيكت_ف_2_موديلس_ريبوسيتوري_ريبوسيتوري": "gh_project_v2.models.repository.Repository",
    "غ_بروجيكت_ف_2_موديلس_ريبوسيتوري_ريبوسيتوري_جلب": "gh_project_v2.models.repository.Repository.get",
    "غ_بروجيكت_ف_2_موديلس_ريبوسيتوري_ريبوسيتوري_جلب_بول_ريكويستس": "gh_project_v2.models.repository.Repository.get_pull_requests",
    "غ_بروجيكت_ف_2_موديلس_ريبوسيتوري_ريبوسيتوري_جلب_ديسكوسيونس": "gh_project_v2.models.repository.Repository.get_discussions",
    "غ_بروجيكت_ف_2_موديلس_ريبوسيتوري_ريبوسيتوري_جلب_ريليسيس": "gh_project_v2.models.repository.Repository.get_releases",
    "غ_بروجيكت_ف_2_موديلس_ريبوسيتوري_ريبوسيتوري_جلب_لابيلس": "gh_project_v2.models.repository.Repository.get_labels",
    "غ_بروجيكت_ف_2_موديلس_ريبوسيتوري_ريبوسيتوري_جلب_ميليستونيس": "gh_project_v2.models.repository.Repository.get_milestones",
    "غ_بروجيكت_ف_2_موديلس_ريبوسيتوري_ريبوسيتوري_جلب_يسويس": "gh_project_v2.models.repository.Repository.get_issues",
    "غ_بروجيكت_ف_2_موديلس_ريبوسيتوري_ريبوسيتوري_فروم_ريسبونس": "gh_project_v2.models.repository.Repository.from_response",
    "غ_بروجيكت_ف_2_موديلس_عرض_عرض": "gh_project_v2.models.view.View",
    "غ_بروجيكت_ف_2_موديلس_عرض_عرض_جلب": "gh_project_v2.models.view.View.get",
    "غ_بروجيكت_ف_2_موديلس_عرض_عرض_فروم_ريسبونس": "gh_project_v2.models.view.View.from_response",
    "غ_بروجيكت_ف_2_موديلس_فيلد_فيلد": "gh_project_v2.models.field.Field",
    "غ_بروجيكت_ف_2_موديلس_فيلد_فيلد_جلب": "gh_project_v2.models.field.Field.get",
    "غ_بروجيكت_ف_2_موديلس_فيلد_فيلد_فروم_ريسبونس": "gh_project_v2.models.field.Field.from_response",
    "غ_بروجيكت_ف_2_موديلس_كومينت_كومينت": "gh_project_v2.models.comment.Comment",
    "غ_بروجيكت_ف_2_موديلس_كومينت_كومينت_جلب": "gh_project_v2.models.comment.Comment.get",
    "غ_بروجيكت_ف_2_موديلس_كومينت_كومينت_فروم_ريسبونس": "gh_project_v2.models.comment.Comment.from_response",
    "غ_بروجيكت_ف_2_موديلس_لابيل_لابيل": "gh_project_v2.models.label.Label",
    "غ_بروجيكت_ف_2_موديلس_لابيل_لابيل_جلب": "gh_project_v2.models.label.Label.get",
    "غ_بروجيكت_ف_2_موديلس_لابيل_لابيل_فروم_ريسبونس": "gh_project_v2.models.label.Label.from_response",
    "غ_بروجيكت_ف_2_موديلس_ميليستون_ميليستون": "gh_project_v2.models.milestone.Milestone",
    "غ_بروجيكت_ف_2_موديلس_ميليستون_ميليستون_جلب": "gh_project_v2.models.milestone.Milestone.get",
    "غ_بروجيكت_ف_2_موديلس_ميليستون_ميليستون_جلب_بول_ريكويستس": "gh_project_v2.models.milestone.Milestone.get_pull_requests",
    "غ_بروجيكت_ف_2_موديلس_ميليستون_ميليستون_جلب_ريبو": "gh_project_v2.models.milestone.Milestone.get_repo",
    "غ_بروجيكت_ف_2_موديلس_ميليستون_ميليستون_جلب_يسويس": "gh_project_v2.models.milestone.Milestone.get_issues",
    "غ_بروجيكت_ف_2_موديلس_ميليستون_ميليستون_فروم_ريسبونس": "gh_project_v2.models.milestone.Milestone.from_response",
    "غ_بروجيكت_ف_2_موديلس_وتيلس_بارس_تاريخ_ووقت": "gh_project_v2.models.utils.parse_datetime",
    "غ_بروجيكت_ف_2_موديلس_ورجانيزاتيون_ورجانيزاتيون": "gh_project_v2.models.organization.Organization",
    "غ_بروجيكت_ف_2_موديلس_ورجانيزاتيون_ورجانيزاتيون_جلب": "gh_project_v2.models.organization.Organization.get",
    "غ_بروجيكت_ف_2_موديلس_ورجانيزاتيون_ورجانيزاتيون_جلب_ريبوس": "gh_project_v2.models.organization.Organization.get_repos",
    "غ_بروجيكت_ف_2_موديلس_ورجانيزاتيون_ورجانيزاتيون_جلب_وسيرس": "gh_project_v2.models.organization.Organization.get_users",
    "غ_بروجيكت_ف_2_موديلس_ورجانيزاتيون_ورجانيزاتيون_فروم_ريسبونس": "gh_project_v2.models.organization.Organization.from_response",
    "غ_بروجيكت_ف_2_موديلس_وركفلو_وركفلو": "gh_project_v2.models.workflow.Workflow",
    "غ_بروجيكت_ف_2_موديلس_وركفلو_وركفلو_جلب": "gh_project_v2.models.workflow.Workflow.get",
    "غ_بروجيكت_ف_2_موديلس_وركفلو_وركفلو_فروم_ريسبونس": "gh_project_v2.models.workflow.Workflow.from_response",
    "غ_بروجيكت_ف_2_موديلس_وسير_وسير": "gh_project_v2.models.user.User",
    "غ_بروجيكت_ف_2_موديلس_وسير_وسير_جلب": "gh_project_v2.models.user.User.get",
    "غ_بروجيكت_ف_2_موديلس_وسير_وسير_جلب_فولويرس": "gh_project_v2.models.user.User.get_followers",
    "غ_بروجيكت_ف_2_موديلس_وسير_وسير_جلب_فولوينج": "gh_project_v2.models.user.User.get_following",
    "غ_بروجيكت_ف_2_موديلس_وسير_وسير_جلب_يسويس": "gh_project_v2.models.user.User.get_issues",
    "غ_بروجيكت_ف_2_موديلس_وسير_وسير_فروم_ريسبونس": "gh_project_v2.models.user.User.from_response",
    "غ_بروجيكت_ف_2_موديلس_يسوي_يسوي": "gh_project_v2.models.issue.Issue",
    "غ_بروجيكت_ف_2_موديلس_يسوي_يسوي_جلب": "gh_project_v2.models.issue.Issue.get",
    "غ_بروجيكت_ف_2_موديلس_يسوي_يسوي_جلب_تيميلين": "gh_project_v2.models.issue.Issue.get_timeline",
    "غ_بروجيكت_ف_2_موديلس_يسوي_يسوي_جلب_سوبيسويس": "gh_project_v2.models.issue.Issue.get_subissues",
    "غ_بروجيكت_ف_2_موديلس_يسوي_يسوي_جلب_فيلدس": "gh_project_v2.models.issue.Issue.get_fields",
    "غ_بروجيكت_ف_2_موديلس_يسوي_يسوي_جلب_كومينتس": "gh_project_v2.models.issue.Issue.get_comments",
    "غ_بروجيكت_ف_2_موديلس_يسوي_يسوي_جلب_لابيلس": "gh_project_v2.models.issue.Issue.get_labels",
    "غ_بروجيكت_ف_2_موديلس_يسوي_يسوي_فروم_ريسبونس": "gh_project_v2.models.issue.Issue.from_response",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_اديد_إلى_بروجيكت_يفينت_اديد_إلى_بروجيكت_يفينت": "gh_project_v2.models.events.added_to_project_event.AddedToProjectEvent",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_اديد_إلى_بروجيكت_يفينت_اديد_إلى_بروجيكت_يفينت_فروم_ريسبونس": "gh_project_v2.models.events.added_to_project_event.AddedToProjectEvent.from_response",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_اسيجنيد_يفينت_اسيجنيد_يفينت": "gh_project_v2.models.events.assigned_event.AssignedEvent",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_اسيجنيد_يفينت_اسيجنيد_يفينت_فروم_ريسبونس": "gh_project_v2.models.events.assigned_event.AssignedEvent.from_response",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_بارينت_يسوي_اديد_يفينت_بارينت_يسوي_اديد_يفينت": "gh_project_v2.models.events.parent_issue_added_event.ParentIssueAddedEvent",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_بارينت_يسوي_اديد_يفينت_بارينت_يسوي_اديد_يفينت_فروم_ريسبونس": "gh_project_v2.models.events.parent_issue_added_event.ParentIssueAddedEvent.from_response",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_بارينت_يسوي_ريموفيد_يفينت_بارينت_يسوي_ريموفيد_يفينت": "gh_project_v2.models.events.parent_issue_removed_event.ParentIssueRemovedEvent",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_بارينت_يسوي_ريموفيد_يفينت_بارينت_يسوي_ريموفيد_يفينت_فروم_ريسبونس": "gh_project_v2.models.events.parent_issue_removed_event.ParentIssueRemovedEvent.from_response",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_بينيد_يفينت_بينيد_يفينت": "gh_project_v2.models.events.pinned_event.PinnedEvent",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_بينيد_يفينت_بينيد_يفينت_فروم_ريسبونس": "gh_project_v2.models.events.pinned_event.PinnedEvent.from_response",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_ترانسفيريد_يفينت_ترانسفيريد_يفينت": "gh_project_v2.models.events.transferred_event.TransferredEvent",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_ترانسفيريد_يفينت_ترانسفيريد_يفينت_فروم_ريسبونس": "gh_project_v2.models.events.transferred_event.TransferredEvent.from_response",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_ديميليستونيد_يفينت_ديميليستونيد_يفينت": "gh_project_v2.models.events.demilestoned_event.DemilestonedEvent",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_ديميليستونيد_يفينت_ديميليستونيد_يفينت_فروم_ريسبونس": "gh_project_v2.models.events.demilestoned_event.DemilestonedEvent.from_response",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_ريفيرينسيد_يفينت_ريفيرينسيد_يفينت": "gh_project_v2.models.events.referenced_event.ReferencedEvent",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_ريفيرينسيد_يفينت_ريفيرينسيد_يفينت_فروم_ريسبونس": "gh_project_v2.models.events.referenced_event.ReferencedEvent.from_response",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_ريناميد_تيتل_يفينت_ريناميد_تيتل_يفينت": "gh_project_v2.models.events.renamed_title_event.RenamedTitleEvent",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_ريناميد_تيتل_يفينت_ريناميد_تيتل_يفينت_فروم_ريسبونس": "gh_project_v2.models.events.renamed_title_event.RenamedTitleEvent.from_response",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_ريوبينيد_يفينت_ريوبينيد_يفينت": "gh_project_v2.models.events.reopened_event.ReopenedEvent",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_ريوبينيد_يفينت_ريوبينيد_يفينت_فروم_ريسبونس": "gh_project_v2.models.events.reopened_event.ReopenedEvent.from_response",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_سوب_يسوي_اديد_يفينت_سوب_يسوي_اديد_يفينت": "gh_project_v2.models.events.sub_issue_added_event.SubIssueAddedEvent",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_سوب_يسوي_اديد_يفينت_سوب_يسوي_اديد_يفينت_فروم_ريسبونس": "gh_project_v2.models.events.sub_issue_added_event.SubIssueAddedEvent.from_response",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_سوب_يسوي_ريموفيد_يفينت_سوب_يسوي_ريموفيد_يفينت": "gh_project_v2.models.events.sub_issue_removed_event.SubIssueRemovedEvent",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_سوب_يسوي_ريموفيد_يفينت_سوب_يسوي_ريموفيد_يفينت_فروم_ريسبونس": "gh_project_v2.models.events.sub_issue_removed_event.SubIssueRemovedEvent.from_response",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_سوبسكريبيد_يفينت_سوبسكريبيد_يفينت": "gh_project_v2.models.events.subscribed_event.SubscribedEvent",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_سوبسكريبيد_يفينت_سوبسكريبيد_يفينت_فروم_ريسبونس": "gh_project_v2.models.events.subscribed_event.SubscribedEvent.from_response",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_كروس_ريفيرينسيد_يفينت_كروس_ريفيرينسيد_يفينت": "gh_project_v2.models.events.cross_referenced_event.CrossReferencedEvent",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_كروس_ريفيرينسيد_يفينت_كروس_ريفيرينسيد_يفينت_فروم_ريسبونس": "gh_project_v2.models.events.cross_referenced_event.CrossReferencedEvent.from_response",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_كلوسيد_يفينت_كلوسيد_يفينت": "gh_project_v2.models.events.closed_event.ClosedEvent",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_كلوسيد_يفينت_كلوسيد_يفينت_فروم_ريسبونس": "gh_project_v2.models.events.closed_event.ClosedEvent.from_response",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_كومينت_ديليتيد_يفينت_كومينت_ديليتيد_يفينت": "gh_project_v2.models.events.comment_deleted_event.CommentDeletedEvent",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_كومينت_ديليتيد_يفينت_كومينت_ديليتيد_يفينت_فروم_ريسبونس": "gh_project_v2.models.events.comment_deleted_event.CommentDeletedEvent.from_response",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_لابيليد_يفينت_لابيليد_يفينت": "gh_project_v2.models.events.labeled_event.LabeledEvent",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_لابيليد_يفينت_لابيليد_يفينت_فروم_ريسبونس": "gh_project_v2.models.events.labeled_event.LabeledEvent.from_response",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_لوكيد_يفينت_لوكيد_يفينت": "gh_project_v2.models.events.locked_event.LockedEvent",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_لوكيد_يفينت_لوكيد_يفينت_فروم_ريسبونس": "gh_project_v2.models.events.locked_event.LockedEvent.from_response",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_ماركيد_اس_دوبليكات_يفينت_ماركيد_اس_دوبليكات_يفينت": "gh_project_v2.models.events.marked_as_duplicate_event.MarkedAsDuplicateEvent",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_ماركيد_اس_دوبليكات_يفينت_ماركيد_اس_دوبليكات_يفينت_فروم_ريسبونس": "gh_project_v2.models.events.marked_as_duplicate_event.MarkedAsDuplicateEvent.from_response",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_موفيد_كولومنس_ين_بروجيكت_يفينت_موفيد_كولومنس_ين_بروجيكت_يفينت": "gh_project_v2.models.events.moved_columns_in_project_event.MovedColumnsInProjectEvent",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_موفيد_كولومنس_ين_بروجيكت_يفينت_موفيد_كولومنس_ين_بروجيكت_يفينت_فروم_ريسبونس": "gh_project_v2.models.events.moved_columns_in_project_event.MovedColumnsInProjectEvent.from_response",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_ميرجيد_يفينت_ميرجيد_يفينت": "gh_project_v2.models.events.merged_event.MergedEvent",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_ميرجيد_يفينت_ميرجيد_يفينت_فروم_ريسبونس": "gh_project_v2.models.events.merged_event.MergedEvent.from_response",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_ميليستونيد_يفينت_ميليستونيد_يفينت": "gh_project_v2.models.events.milestoned_event.MilestonedEvent",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_ميليستونيد_يفينت_ميليستونيد_يفينت_فروم_ريسبونس": "gh_project_v2.models.events.milestoned_event.MilestonedEvent.from_response",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_مينتيونيد_يفينت_مينتيونيد_يفينت": "gh_project_v2.models.events.mentioned_event.MentionedEvent",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_مينتيونيد_يفينت_مينتيونيد_يفينت_فروم_ريسبونس": "gh_project_v2.models.events.mentioned_event.MentionedEvent.from_response",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_وناسيجنيد_يفينت_وناسيجنيد_يفينت": "gh_project_v2.models.events.unassigned_event.UnassignedEvent",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_وناسيجنيد_يفينت_وناسيجنيد_يفينت_فروم_ريسبونس": "gh_project_v2.models.events.unassigned_event.UnassignedEvent.from_response",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_ونسوبسكريبيد_يفينت_ونسوبسكريبيد_يفينت": "gh_project_v2.models.events.unsubscribed_event.UnsubscribedEvent",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_ونسوبسكريبيد_يفينت_ونسوبسكريبيد_يفينت_فروم_ريسبونس": "gh_project_v2.models.events.unsubscribed_event.UnsubscribedEvent.from_response",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_ونلابيليد_يفينت_ونلابيليد_يفينت": "gh_project_v2.models.events.unlabeled_event.UnlabeledEvent",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_ونلابيليد_يفينت_ونلابيليد_يفينت_فروم_ريسبونس": "gh_project_v2.models.events.unlabeled_event.UnlabeledEvent.from_response",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_يسوي_كومينت_يفينت_يسوي_كومينت_يفينت": "gh_project_v2.models.events.issue_comment_event.IssueCommentEvent",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_يسوي_كومينت_يفينت_يسوي_كومينت_يفينت_فروم_ريسبونس": "gh_project_v2.models.events.issue_comment_event.IssueCommentEvent.from_response",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_يسوي_نوع_اديد_يفينت_يسوي_نوع_اديد_يفينت": "gh_project_v2.models.events.issue_type_added_event.IssueTypeAddedEvent",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_يسوي_نوع_اديد_يفينت_يسوي_نوع_اديد_يفينت_فروم_ريسبونس": "gh_project_v2.models.events.issue_type_added_event.IssueTypeAddedEvent.from_response",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_يسوي_نوع_تشانجيد_يفينت_يسوي_نوع_تشانجيد_يفينت": "gh_project_v2.models.events.issue_type_changed_event.IssueTypeChangedEvent",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_يسوي_نوع_تشانجيد_يفينت_يسوي_نوع_تشانجيد_يفينت_فروم_ريسبونس": "gh_project_v2.models.events.issue_type_changed_event.IssueTypeChangedEvent.from_response",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_يسوي_نوع_ريموفيد_يفينت_يسوي_نوع_ريموفيد_يفينت": "gh_project_v2.models.events.issue_type_removed_event.IssueTypeRemovedEvent",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_يسوي_نوع_ريموفيد_يفينت_يسوي_نوع_ريموفيد_يفينت_فروم_ريسبونس": "gh_project_v2.models.events.issue_type_removed_event.IssueTypeRemovedEvent.from_response",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_يفينت_يفينت": "gh_project_v2.models.events.event.Event",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_يفينت_يفينت_إنشاء_فروم_ريسبونس": "gh_project_v2.models.events.event.Event.create_from_response",
    "غ_بروجيكت_ف_2_موديلس_يفينتس_يفينت_يفينت_فروم_ريسبونس": "gh_project_v2.models.events.event.Event.from_response",
    "غ_بروجيكت_ف_2_وتيلس_سجل_ميساج": "gh_project_v2.utils.log_message",
    "غ_بروجيكت_ف_2_يكسيبتيونس_اوثينتيكاتيون_خطأ": "gh_project_v2.exceptions.AuthenticationError",
    "غ_بروجيكت_ف_2_يكسيبتيونس_جراف_QL_خطأ": "gh_project_v2.exceptions.GraphQLError",
    "غ_بروجيكت_ف_2_يكسيبتيونس_معدل_حد_خطأ": "gh_project_v2.exceptions.RateLimitError",
}

GH_PROJECT_V2_CONSTS = {
    "غ_بروجيكت_ف_2_بروجيكتس_ف_2_TYPE_تشيكينج": "gh_project_v2.projects_v2.TYPE_CHECKING",
    "غ_بروجيكت_ف_2_كلينتس_سيرتش_نوع_ISSUE": "gh_project_v2.clients.SearchType.ISSUE",
    "غ_بروجيكت_ف_2_كلينتس_سيرتش_نوع_ريبوسيتوري": "gh_project_v2.clients.SearchType.REPOSITORY",
    "غ_بروجيكت_ف_2_موديلس_بروجيكت_TYPE_تشيكينج": "gh_project_v2.models.project.TYPE_CHECKING",
    "غ_بروجيكت_ف_2_موديلس_بول_ريكويست_TYPE_تشيكينج": "gh_project_v2.models.pull_request.TYPE_CHECKING",
    "غ_بروجيكت_ف_2_موديلس_فيلد_فيلد_DATE": "gh_project_v2.models.field.Field.DATE",
    "غ_بروجيكت_ف_2_موديلس_فيلد_فيلد_TEXT": "gh_project_v2.models.field.Field.TEXT",
    "غ_بروجيكت_ف_2_موديلس_فيلد_فيلد_USER": "gh_project_v2.models.field.Field.USER",
    "غ_بروجيكت_ف_2_موديلس_فيلد_فيلد_رقم": "gh_project_v2.models.field.Field.NUMBER",
    "غ_بروجيكت_ف_2_موديلس_فيلد_فيلد_ريبوسيتوري": "gh_project_v2.models.field.Field.REPOSITORY",
    "غ_بروجيكت_ف_2_موديلس_فيلد_فيلد_سينجل_سيليكت": "gh_project_v2.models.field.Field.SINGLE_SELECT",
    "غ_بروجيكت_ف_2_موديلس_فيلد_فيلد_ميليستون": "gh_project_v2.models.field.Field.MILESTONE",
    "غ_بروجيكت_ف_2_موديلس_يسوي_TYPE_تشيكينج": "gh_project_v2.models.issue.TYPE_CHECKING",
}

IMPORT_MODULES = ['gh_project_v2', 'gh_project_v2.client', 'gh_project_v2.clients', 'gh_project_v2.exceptions', 'gh_project_v2.models.comment', 'gh_project_v2.models.draft_issue', 'gh_project_v2.models.events.added_to_project_event', 'gh_project_v2.models.events.assigned_event', 'gh_project_v2.models.events.closed_event', 'gh_project_v2.models.events.comment_deleted_event', 'gh_project_v2.models.events.cross_referenced_event', 'gh_project_v2.models.events.demilestoned_event', 'gh_project_v2.models.events.event', 'gh_project_v2.models.events.issue_comment_event', 'gh_project_v2.models.events.issue_type_added_event', 'gh_project_v2.models.events.issue_type_changed_event', 'gh_project_v2.models.events.issue_type_removed_event', 'gh_project_v2.models.events.labeled_event', 'gh_project_v2.models.events.locked_event', 'gh_project_v2.models.events.marked_as_duplicate_event', 'gh_project_v2.models.events.mentioned_event', 'gh_project_v2.models.events.merged_event', 'gh_project_v2.models.events.milestoned_event', 'gh_project_v2.models.events.moved_columns_in_project_event', 'gh_project_v2.models.events.parent_issue_added_event', 'gh_project_v2.models.events.parent_issue_removed_event', 'gh_project_v2.models.events.pinned_event', 'gh_project_v2.models.events.referenced_event', 'gh_project_v2.models.events.renamed_title_event', 'gh_project_v2.models.events.reopened_event', 'gh_project_v2.models.events.sub_issue_added_event', 'gh_project_v2.models.events.sub_issue_removed_event', 'gh_project_v2.models.events.subscribed_event', 'gh_project_v2.models.events.transferred_event', 'gh_project_v2.models.events.unassigned_event', 'gh_project_v2.models.events.unlabeled_event', 'gh_project_v2.models.events.unsubscribed_event', 'gh_project_v2.models.field', 'gh_project_v2.models.issue', 'gh_project_v2.models.label', 'gh_project_v2.models.milestone', 'gh_project_v2.models.option', 'gh_project_v2.models.organization', 'gh_project_v2.models.project', 'gh_project_v2.models.pull_request', 'gh_project_v2.models.repository', 'gh_project_v2.models.team', 'gh_project_v2.models.user', 'gh_project_v2.models.utils', 'gh_project_v2.models.view', 'gh_project_v2.models.workflow', 'gh_project_v2.projects_v2', 'gh_project_v2.queries', 'gh_project_v2.utils']
IMPORT_CHECK = r"(?<![\w.])(?:gh_project_v2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GH_PROJECT_V2_HELP = [
    "# gh_project_v2 - مكتبة gh_project_v2 للغة APL",
]

_GH_PROJECT_V2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gh_project_v2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GH_PROJECT_V2_CONSTS:
        return GH_PROJECT_V2_CONSTS[word]
    if word in GH_PROJECT_V2_FUNCS:
        return GH_PROJECT_V2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GH_PROJECT_V2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GH_PROJECT_V2_TOKEN.sub(_gh_project_v2_replace, text)
