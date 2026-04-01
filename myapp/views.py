from django.shortcuts import render
from django.views.generic import TemplateView,ListView,DetailView,DeleteView,CreateView,UpdateView
from django.contrib.auth.views import LoginView,LogoutView
from django.views.generic.edit import FormView
from django.contrib.auth import login
from django.shortcuts import redirect
from.forms import SignUpForm,TaskForm
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Task
from django.urls import reverse_lazy




# Create your views here.
class HomeView(TemplateView):
    template_name="home.html"


class AboutView(TemplateView):
    template_name="about.html"


class ContactView(TemplateView):
    template_name="contact.html"


class UserLoginView(LoginView):
    template_name="login.html"


class UserLogoutView(LogoutView):
    next_page="login"


class SignUpView(FormView):
    template_name="signup.html"
    form_class=SignUpForm

    def form_valid(self,form):
        user=form.save()
        login(self.request,user)
        return redirect("task-list")
    

class TaskListView(LoginRequiredMixin,ListView):
    model=Task
    template_name="task_list.html"
    context_object_name="tasks"

    def get_queryset(self):
        return Task.objects.filter(user=self.request.user)


class TaskDetailView(LoginRequiredMixin,DetailView):
    model=Task
    template_name="task_detail.html"
    context_object_name="task"
    
    def get_queryset(self):
        return Task.objects.filter(user=self.request.user)


class TaskDeleteView(LoginRequiredMixin, DeleteView):
    model = Task
    template_name = "task_confirm_delete.html"
    success_url = reverse_lazy("task-list")

    def get_queryset(self):
        return Task.objects.filter(user=self.request.user)


class TaskCreateView(LoginRequiredMixin, CreateView):
    model = Task
    form_class = TaskForm
    template_name = "task_form.html"
    success_url = reverse_lazy("task-list")

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


class TaskUpdateView(LoginRequiredMixin, UpdateView):
    model = Task
    form_class = TaskForm
    template_name = "task_form.html"
    success_url = reverse_lazy("task-list")

    def get_queryset(self):
     
        return Task.objects.filter(user=self.request.user)

    def form_valid(self, form):
      
        form.instance.user = self.request.user
        return super().form_valid(form)