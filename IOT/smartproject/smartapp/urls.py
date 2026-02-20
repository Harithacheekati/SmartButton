
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from . import views
urlpatterns=[
    path('openingpage/',views.openingpage,name='home'),
    path('login/',views.login,name="login"),
      path('signup/',views.signup,name="signup"),
        path('dashboard/',views.dashboard,name="dashboard"),
         path('forgotpass',views.forgotpass,name="forgotpass"),
         path('about/',views.about,name="about"),

]