from django.shortcuts import render, redirect
from django.views.generic import CreateView, UpdateView
from .forms import RegisterForm, ProfileForm
from django.contrib.auth import login
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth import get_user_model


# Create your views here.

User = get_user_model()
class RegisterView(CreateView):
    form_class = RegisterForm
    template_name = 'registration/register.html'
    success_url = reverse_lazy("users:profile")

    def form_valid(self, form):
        url = super().form_valid(form)
        login(self.request,self.object)
        return url

class ProfileUpdateView(LoginRequiredMixin,UpdateView):
    form_class = ProfileForm
    template_name = 'registration/profile.html'
    success_url = reverse_lazy("users:profile")

    def get_object(self):
        return self.request.user

