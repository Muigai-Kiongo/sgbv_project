from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import CaseReportForm, EvidenceForm
from .models import CaseReport, Evidence
from django.contrib.auth.decorators import login_required
from django.views.generic import ListView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin

@login_required
def submit_case_report(request):
    if request.method == 'POST':
        report_form = CaseReportForm(request.POST)
        evidence_form = EvidenceForm(request.POST, request.FILES)

        if report_form.is_valid() and evidence_form.is_valid():
            case_report = report_form.save(commit=False)
            case_report.reporter = request.user
            case_report.anonymous = report_form.cleaned_data.get('anonymous', True)
            case_report.save()

            if evidence_form.cleaned_data.get('file'):
                evidence = evidence_form.save(commit=False)
                evidence.case_report = case_report
                evidence.save()

            messages.success(request, "Your case report has been submitted successfully.")
            return redirect('case-report-list')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        report_form = CaseReportForm()
        evidence_form = EvidenceForm()

    context = {
        'report_form': report_form,
        'evidence_form': evidence_form,
    }
    return render(request, 'submit_case_report.html', context)



class CaseReportListView(LoginRequiredMixin, ListView):
    model = CaseReport
    template_name = 'case_report_list.html'
    context_object_name = 'case_reports'
    paginate_by = 10
    ordering = ['-date_reported']

    def get_queryset(self):
        user = self.request.user
        # Survivors see only their reports; staff/admin see all
        if user.is_staff:
            return CaseReport.objects.all()
        return CaseReport.objects.filter(reporter=user)

class CaseReportDetailView(LoginRequiredMixin, DetailView):
    model = CaseReport
    template_name = 'case_report_detail.html'
    context_object_name = 'case_report'

    def get_queryset(self):
        user = self.request.user
        if user.is_staff:
            return CaseReport.objects.all()
        return CaseReport.objects.filter(reporter=user)

