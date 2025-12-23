from django.contrib import admin
from .models import Project, Tag, Task, Subtask, WeeklyPlan, WeeklyAssignment

# Register your models here.

admin.site.register(Project)
admin.site.register(Tag)
admin.site.register(Task)
admin.site.register(Subtask)
admin.site.register(WeeklyPlan)
admin.site.register(WeeklyAssignment)