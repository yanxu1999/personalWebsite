from django import forms

from contact.models import ContactMessage


class ContactMessageForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ["name", "email", "subject", "message"]
        widgets = {
            "name": forms.TextInput(
                attrs={
                    "placeholder": "怎么称呼你？",
                    "class": "form-input",
                }
            ),
            "email": forms.EmailInput(
                attrs={
                    "placeholder": "your@email.com",
                    "class": "form-input",
                }
            ),
            "subject": forms.TextInput(
                attrs={
                    "placeholder": "想聊什么项目或合作？",
                    "class": "form-input",
                }
            ),
            "message": forms.Textarea(
                attrs={
                    "placeholder": "可以简单描述你的需求、项目方向或交流主题。",
                    "class": "form-textarea",
                    "rows": 6,
                }
            ),
        }
