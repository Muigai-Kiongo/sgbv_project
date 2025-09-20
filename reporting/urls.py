from django.urls import path
from . import views

urlpatterns = [
    path('', views.CaseReportListView.as_view(), name='case-report-list'),
    path('submit/', views.submit_case_report, name='submit-case-report'),
    path('<int:pk>/', views.CaseReportDetailView.as_view(), name='case-report-detail'),
]