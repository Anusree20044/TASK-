from django.urls import path

from .import views

urlpatterns = [

    path('Task/',views.TaskListCreateView.as_views()),

    path('Task',views.TaskRetriveUpdateDestroyView.as_viewsI()),

]