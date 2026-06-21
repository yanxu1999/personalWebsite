from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("core.urls")),
    path("projects/", include("portfolio.urls")),
    path("contact/", include("contact.urls")),
]

admin.site.site_header = "项目展示网站后台"
admin.site.site_title = "项目展示网站后台"
admin.site.index_title = "内容管理"
