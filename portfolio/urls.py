from django.urls import path

from portfolio.views import ProjectDetailView, ProjectListView

app_name = "portfolio"

urlpatterns = [
    path("", ProjectListView.as_view(), name="project_list"),
    path("<slug:slug>/", ProjectDetailView.as_view(), name="project_detail"),
]
