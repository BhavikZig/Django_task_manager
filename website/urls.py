from django.urls import path, include
from . import views

urlpatterns = [
    # path('', views.home, name='home'),
    # path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('register/', views.user_register, name='register'),
    # path('record/<int:pk>', views.user_record, name='record'),
    # path('delete_record/<int:pk>', views.delete_record, name='delete_record'),
    # path('add_record/', views.add_record, name='add_record'),
    # path('update_record/<int:pk>', views.update_record, name='update_record'),

    # tasks
    path('', views.tasks_home, name='tasks_home'),
    path('add_task/', views.add_task, name='add_task'),
    path('update_task/<int:pk>', views.update_task, name='update_task'),
    # mark as done
    path('mark_as_done/<int:id>', views.mark_as_done, name='mark_as_done'),
    # mark as undone
    path('masrk_as_undone/<int:id>', views.masrk_as_undone, name='masrk_as_undone'),
    # delete task
    path('delete_task/<int:id>', views.delete_task, name='delete_task'),
    # profile
    path('profile/', views.profile, name='profile'),
]