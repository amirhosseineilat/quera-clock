from django.shortcuts import render
from django.views.generic import TemplateView
from .models import Workspace
from apps.projects.models import Project
from apps.clients.models import Client
from apps.tags.models import Tag
from apps.time_entries.models import TimeEntry
from apps.contact_notes.forms import ContactNoteForm
from django.views.generic import FormView
from django.contrib import messages
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Count

# Create your views here.


class LandingView(TemplateView):
    template_name = "pages/landing.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["workspace_count"] = Workspace.objects.count()
        context["project_count"] = Project.objects.count()
        return context


class StatusView(TemplateView):
    template_name = "pages/status.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["workspace_count"] = Workspace.objects.count()
        context["client_count"] = Client.objects.count()
        context["project_count"] = Project.objects.count()
        context["tag_count"] = Tag.objects.count()
        context["time_entry_count"] = TimeEntry.objects.count()
        context["running_timer_count"] = TimeEntry.objects.running().count()
        return context


class AboutView(FormView):
    form_class = ContactNoteForm
    template_name = "pages/about.html"
    success_url = reverse_lazy("workspaces:about")

    def form_valid(self, form):
        self.object = form.save()
        messages.add_message(
            self.request, messages.SUCCESS, "your message has been sent successfully."
        )
        return super().form_valid(form)


class DashboardPreviewView(LoginRequiredMixin, TemplateView):
    template_name = "pages/dashboard.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["worrkspace"] = Workspace.objects.visible_to(
            self.request.user
        ).annotate(member_count=Count("memberships"))
        context["running_timer_count"] = (
            TimeEntry.objects.visible_to(self.request.user).running().count()
        )
        context["recent_entries"] = (
            TimeEntry.objects.visible_to(self.request.user)
            .select_related("workspace", "project")
            .order_by("-created_at")[:5]
        )
        return context
