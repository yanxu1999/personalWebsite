from django.contrib import admin
from django.db.models import Count

from portfolio.models import Project, ProjectSection, Tag


class ProjectSectionInline(admin.TabularInline):
    model = ProjectSection
    extra = 1


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ("name", "project_total")
    prepopulated_fields = {"slug": ("name",)}

    def get_queryset(self, request):
        return super().get_queryset(request).annotate(project_total_count=Count("projects"))

    @admin.display(description="项目数")
    def project_total(self, obj):
        return obj.project_total_count


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "status", "featured", "updated_at")
    list_filter = ("status", "featured", "tags")
    list_editable = ("featured",)
    search_fields = ("title", "summary", "description")
    prepopulated_fields = {"slug": ("title",)}
    filter_horizontal = ("tags",)
    inlines = [ProjectSectionInline]
    fieldsets = (
        ("基础信息", {"fields": ("title", "slug", "summary", "role", "status", "featured")}),
        ("内容说明", {"fields": ("description", "challenge", "solution", "outcome")}),
        ("展示资源", {"fields": ("cover_image", "accent", "demo_url", "source_url", "tags")}),
    )
