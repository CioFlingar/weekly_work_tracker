from django.db import models
from django.conf import settings

class Project(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)

class Tag(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    name = models.CharField(max_length=50)

class Task(models.Model):
    STATUS = [('todo','To Do'), ('doing','Doing'), ('done','Done')]
    PRIORITY = [(1,'Low'), (2,'Medium'), (3,'High'), (4,'Critical')]

    project = models.ForeignKey(Project, null=True, blank=True, on_delete=models.SET_NULL)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=300)
    description = models.TextField(blank=True)
    estimate_minutes = models.IntegerField(null=True, blank=True)
    priority = models.IntegerField(choices=PRIORITY, default=2)
    status = models.CharField(max_length=10, choices=STATUS, default='todo')
    due_date = models.DateField(null=True, blank=True)
    tags = models.ManyToManyField(Tag, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    recurring_rule = models.JSONField(null=True, blank=True)  # store a rrule-like dict

class Subtask(models.Model):
    task = models.ForeignKey(Task, related_name='subtasks', on_delete=models.CASCADE)
    title = models.CharField(max_length=250)
    completed = models.BooleanField(default=False)

class WeeklyPlan(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    week_start = models.DateField()  # Monday of the week
    tasks = models.ManyToManyField(Task, through='WeeklyAssignment')

class WeeklyAssignment(models.Model):
    plan = models.ForeignKey(WeeklyPlan, on_delete=models.CASCADE)
    task = models.ForeignKey(Task, on_delete=models.CASCADE)
    assigned_day = models.DateField(null=True, blank=True)  # actual day in that week
    order = models.IntegerField(default=0)
