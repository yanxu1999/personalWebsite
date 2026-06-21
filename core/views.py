from django.conf import settings
from django.views.generic import TemplateView

from core.site_content import (
    CONTACT_CHANNELS,
    HERO_STATS,
    PROFILE,
    SKILL_GROUPS,
    TIMELINE,
    WORK_STYLE,
)
from portfolio.models import Project


class HomeView(TemplateView):
    template_name = "core/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                "site_title": settings.SITE_TITLE,
                "profile": PROFILE,
                "hero_stats": HERO_STATS,
                "featured_projects": Project.objects.published().featured()[:3],
                "skill_groups": SKILL_GROUPS,
                "timeline": TIMELINE,
                "contact_channels": CONTACT_CHANNELS,
            }
        )
        return context


class AboutView(TemplateView):
    template_name = "core/about.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            {
                "profile": PROFILE,
                "skill_groups": SKILL_GROUPS,
                "timeline": TIMELINE,
                "work_style": WORK_STYLE,
                "contact_channels": CONTACT_CHANNELS,
            }
        )
        return context
