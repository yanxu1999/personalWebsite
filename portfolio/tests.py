from django.test import TestCase
from django.urls import reverse

from portfolio.models import Project, Tag


class PortfolioViewsTests(TestCase):
    def setUp(self):
        self.tag = Tag.objects.create(name="Playwright", slug="playwright")
        self.project = Project.objects.create(
            title="项目展示站",
            summary="一个个人网站项目",
            description="项目背景",
            challenge="项目挑战",
            solution="解决方案",
            outcome="项目结果",
            featured=True,
        )
        self.project.tags.add(self.tag)

        Project.objects.create(
            title="草稿项目",
            summary="不应展示",
            description="项目背景",
            challenge="项目挑战",
            solution="解决方案",
            outcome="项目结果",
            status=Project.Status.DRAFT,
        )

    def test_project_list_filters_by_tag(self):
        response = self.client.get(reverse("portfolio:project_list"), {"tag": self.tag.slug})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.project.title)
        self.assertNotContains(response, "草稿项目")

    def test_project_detail_only_shows_published_project(self):
        response = self.client.get(reverse("portfolio:project_detail", kwargs={"slug": self.project.slug}))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.project.title)
