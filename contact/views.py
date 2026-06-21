from django.contrib import messages
from django.shortcuts import redirect
from django.urls import reverse
from django.views.generic import TemplateView

from contact.forms import ContactMessageForm
from core.site_content import CONTACT_CHANNELS, PROFILE


class ContactView(TemplateView):
    template_name = "contact/contact.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["form"] = kwargs.get("form", ContactMessageForm())
        context["contact_channels"] = CONTACT_CHANNELS
        context["profile"] = PROFILE
        return context

    def post(self, request, *args, **kwargs):
        form = ContactMessageForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "消息已收到，我会尽快和你联系。")
            return redirect(reverse("contact:contact"))

        messages.error(request, "提交失败，请检查表单内容后重试。")
        return self.render_to_response(self.get_context_data(form=form))
