from django.db import models


class ContactMessage(models.Model):
    class Status(models.TextChoices):
        NEW = "new", "新消息"
        REPLIED = "replied", "已回复"
        ARCHIVED = "archived", "已归档"

    name = models.CharField("姓名", max_length=80)
    email = models.EmailField("邮箱")
    subject = models.CharField("主题", max_length=150)
    message = models.TextField("留言内容")
    status = models.CharField(
        "处理状态",
        max_length=20,
        choices=Status.choices,
        default=Status.NEW,
    )
    created_at = models.DateTimeField("提交时间", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "联系消息"
        verbose_name_plural = "联系消息"

    def __str__(self):
        return f"{self.name} - {self.subject}"
