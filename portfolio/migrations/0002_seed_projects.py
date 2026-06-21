from django.db import migrations


def seed_projects(apps, schema_editor):
    Project = apps.get_model("portfolio", "Project")
    ProjectSection = apps.get_model("portfolio", "ProjectSection")
    Tag = apps.get_model("portfolio", "Tag")

    django_tag, _ = Tag.objects.get_or_create(name="Django", defaults={"slug": "django"})
    sqlite_tag, _ = Tag.objects.get_or_create(name="SQLite", defaults={"slug": "sqlite"})
    ui_tag, _ = Tag.objects.get_or_create(name="UI", defaults={"slug": "ui"})
    automation_tag, _ = Tag.objects.get_or_create(name="Automation", defaults={"slug": "automation"})

    projects = [
        {
            "title": "个人项目展示网站",
            "slug": "django-portfolio-site",
            "summary": "使用 Django 模板与后台管理构建的个人作品展示站点，强调内容表达与后续维护。",
            "description": "希望把零散项目整理成统一入口，便于招聘方与合作方快速理解项目能力与个人定位。",
            "challenge": "既要兼顾视觉展示，也要保证内容不是写死在模板里，后续新增项目时不需要反复改代码。",
            "solution": "采用 Django 服务端渲染 + Admin 后台，抽象项目、标签、项目分节与联系消息等模型。",
            "outcome": "形成了一个可以长期迭代的作品集底座，新增项目只需要在后台录入即可同步展示。",
            "role": "产品梳理 / Django 开发 / 界面设计",
            "featured": True,
            "accent": "#82dccf",
            "tags": [django_tag, sqlite_tag, ui_tag],
            "sections": [
                ("context", "为什么选择 Django", "使用服务端渲染可以快速完成页面、后台与内容管理的一体化交付。"),
                ("build", "内容结构拆分", "通过项目主表与分节表组合，允许每个项目自由扩展技术实现和复盘内容。"),
                ("result", "最终效果", "站点同时满足项目展示、后台维护和联系转化三个目标。"),
            ],
        },
        {
            "title": "任务流管理面板",
            "slug": "workflow-dashboard",
            "summary": "一个聚焦任务状态跟踪与信息聚合的管理面板原型，用于优化个人开发流程。",
            "description": "在多项目并行的场景下，需要一个简洁但足够清晰的状态面板汇总任务推进情况。",
            "challenge": "既要保留信息密度，又不能让界面显得拥挤或失去主次层级。",
            "solution": "按任务卡、状态标签、进度分组和时间线复盘进行信息组织，并保持统一视觉节奏。",
            "outcome": "让任务状态在同一页面中更容易理解，也为后续扩展成完整后台提供基础。",
            "role": "需求整理 / 后台设计 / 页面实现",
            "featured": True,
            "accent": "#f1c98b",
            "tags": [ui_tag, automation_tag],
            "sections": [
                ("context", "问题来源", "任务信息分散在多个文档与聊天记录中，难以统一查看。"),
                ("build", "设计重点", "通过高对比色块、筛选栏和面板布局建立清晰的视觉层级。"),
                ("result", "价值沉淀", "后续可以衍生成团队协作后台或个人项目运营面板。"),
            ],
        },
        {
            "title": "自动化内容归档工具",
            "slug": "content-archive-tool",
            "summary": "用于统一归档项目资料、记录迭代信息并生成结构化描述的轻量工具。",
            "description": "随着项目变多，很多截图、文案和复盘内容容易散落，难以形成系统性沉淀。",
            "challenge": "需要既支持快速记录，又能让资料后续被检索和复用。",
            "solution": "采用标签、状态与结构化分节设计，把内容组织成可检索、可引用的素材集。",
            "outcome": "显著降低了后续整理项目介绍与编写作品说明的时间成本。",
            "role": "产品思考 / 数据结构设计 / 工具开发",
            "featured": False,
            "accent": "#c4b5fd",
            "tags": [automation_tag, django_tag],
            "sections": [
                ("context", "使用场景", "适合管理项目截图、说明文案、版本记录等资料。"),
                ("build", "实现策略", "通过结构化字段与标签体系提升整理效率。"),
                ("result", "最终收益", "为作品集、简历与项目复盘提供统一素材来源。"),
            ],
        },
    ]

    for item in projects:
        project, _ = Project.objects.get_or_create(
            slug=item["slug"],
            defaults={
                "title": item["title"],
                "summary": item["summary"],
                "description": item["description"],
                "challenge": item["challenge"],
                "solution": item["solution"],
                "outcome": item["outcome"],
                "role": item["role"],
                "featured": item["featured"],
                "accent": item["accent"],
                "status": "published",
            },
        )
        project.tags.add(*item["tags"])

        for index, section in enumerate(item["sections"], start=1):
            ProjectSection.objects.get_or_create(
                project=project,
                heading=section[1],
                defaults={
                    "section_type": section[0],
                    "body": section[2],
                    "display_order": index,
                },
            )


def reverse_seed_projects(apps, schema_editor):
    Project = apps.get_model("portfolio", "Project")
    Project.objects.filter(
        slug__in=[
            "django-portfolio-site",
            "workflow-dashboard",
            "content-archive-tool",
        ]
    ).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("portfolio", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(seed_projects, reverse_seed_projects),
    ]
