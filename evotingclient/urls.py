from django.contrib import admin
from django.urls import path,include
from evotingclient import views

urlpatterns = [
    path('candidate',views.admin_add_candidate,name="root_candidate"),
    path('root',views.admin_dahsboard,name="root_dahsboard"),
    path('party',views.admin_party,name="root_party"),
    path('root_add_election',views.admin_add_election,name="root_add_election"),
    path('root_view_election',views.admin_view_election,name="root_view_election"),
    path('root_view_result',views.admin_view_result,name="root_view_result"),

    path('parties',views.user_parties,name="user_party"),
    path('parties/<id>',views.user_candidates,name="user_candidates"),
    path('',views.register,name="register"),
    path('login',views.login,name="login"),
    path('home',views.home,name="home"),
    path('vote',views.user_vote,name="user_vote"),
    path('result',views.user_result,name="user_result"),
    path('logout',views.user_logout,name="user_logout"),
]