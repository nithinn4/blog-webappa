from django.urls import path
from.import views
urlpatterns=[
    path("new/",views.new,name="new"),
    path("home/",views.home,name="home"),
    path("login/",views.login,name="login"),
    path("regform/",views.regform,name="regform"),
    path("blog/",views.blog,name="blog")]
