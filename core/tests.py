from django.test import TestCase
from django.urls import reverse

from portfolio.models import Project


class CorePagesTests(TestCase):
    def test_home_page_renders_featured_projects(self):
        project = Project.objects.create(
            title="作品集网站",
            summary="展示作品内容",
            description="项目背景",
            challenge="项目挑战",
            solution="解决方案",
            outcome="项目结果",
            featured=True,
        )

        response = self.client.get(reverse("core:home"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, project.title)

    def test_about_page_renders(self):
        response = self.client.get(reverse("core:about"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "关于我")
