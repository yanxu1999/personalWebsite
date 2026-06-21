from django.test import TestCase
from django.urls import reverse

from contact.models import ContactMessage


class ContactViewTests(TestCase):
    def test_contact_page_renders(self):
        response = self.client.get(reverse("contact:contact"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "留言表单")

    def test_contact_form_submission_creates_message(self):
        response = self.client.post(
            reverse("contact:contact"),
            {
                "name": "测试用户",
                "email": "tester@example.com",
                "subject": "想聊合作",
                "message": "这里是测试消息。",
            },
            follow=True,
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(ContactMessage.objects.count(), 1)
        self.assertContains(response, "消息已收到")
