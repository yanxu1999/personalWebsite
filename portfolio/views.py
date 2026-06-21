from django.views.generic import DetailView, ListView

from portfolio.models import Project, Tag


class ProjectListView(ListView):
    model = Project
    template_name = "portfolio/project_list.html"
    context_object_name = "projects"

    def get_queryset(self):
        queryset = Project.objects.published().prefetch_related("tags")
        self.selected_tag = self.request.GET.get("tag", "").strip()
        if self.selected_tag:
            queryset = queryset.filter(tags__slug=self.selected_tag)
        return queryset.distinct()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["selected_tag"] = self.selected_tag
        context["tags"] = Tag.objects.filter(projects__status=Project.Status.PUBLISHED).distinct()
        return context


class ProjectDetailView(DetailView):
    model = Project
    slug_field = "slug"
    slug_url_kwarg = "slug"
    template_name = "portfolio/project_detail.html"
    context_object_name = "project"

    def get_queryset(self):
        return (
            Project.objects.published()
            .prefetch_related("tags", "sections")
        )
