from django.db import models
from django.urls import reverse
from django.utils.text import slugify
from uuid import uuid4


class PublishedProjectQuerySet(models.QuerySet):
    def published(self):
        return self.filter(status=Project.Status.PUBLISHED)

    def featured(self):
        return self.filter(featured=True)


class Tag(models.Model):
    name = models.CharField("标签名", max_length=50, unique=True)
    slug = models.SlugField("标签标识", max_length=60, unique=True, blank=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "项目标签"
        verbose_name_plural = "项目标签"

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name) or f"tag-{uuid4().hex[:8]}"
        super().save(*args, **kwargs)


class Project(models.Model):
    class Status(models.TextChoices):
        DRAFT = "draft", "草稿"
        PUBLISHED = "published", "已发布"

    title = models.CharField("项目名称", max_length=120)
    slug = models.SlugField("项目标识", max_length=140, unique=True, blank=True)
    summary = models.CharField("项目摘要", max_length=255)
    description = models.TextField("项目背景")
    challenge = models.TextField("问题定义")
    solution = models.TextField("解决方案")
    outcome = models.TextField("结果与复盘")
    role = models.CharField("角色职责", max_length=120, blank=True)
    status = models.CharField(
        "状态",
        max_length=30,
        choices=Status.choices,
        default=Status.PUBLISHED,
    )
    cover_image = models.URLField("封面图", blank=True)
    accent = models.CharField("强调色", max_length=20, default="#7be0d6")
    demo_url = models.URLField("演示地址", blank=True)
    source_url = models.URLField("源码地址", blank=True)
    featured = models.BooleanField("首页精选", default=False)
    tags = models.ManyToManyField(Tag, related_name="projects", blank=True, verbose_name="标签")
    created_at = models.DateTimeField("创建时间", auto_now_add=True)
    updated_at = models.DateTimeField("更新时间", auto_now=True)

    objects = PublishedProjectQuerySet.as_manager()

    class Meta:
        ordering = ["-featured", "-updated_at"]
        verbose_name = "项目"
        verbose_name_plural = "项目"

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("portfolio:project_detail", kwargs={"slug": self.slug})

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title) or f"project-{uuid4().hex[:8]}"
        super().save(*args, **kwargs)


class ProjectSection(models.Model):
    class SectionType(models.TextChoices):
        CONTEXT = "context", "项目背景"
        BUILD = "build", "技术实现"
        RESULT = "result", "结果展示"

    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name="sections",
        verbose_name="所属项目",
    )
    section_type = models.CharField("内容类型", max_length=30, choices=SectionType.choices)
    heading = models.CharField("标题", max_length=120)
    body = models.TextField("正文")
    display_order = models.PositiveIntegerField("排序", default=0)

    class Meta:
        ordering = ["display_order", "id"]
        verbose_name = "项目分节"
        verbose_name_plural = "项目分节"

    def __str__(self):
        return f"{self.project.title} - {self.heading}"
