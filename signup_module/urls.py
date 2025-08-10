from django.urls import path
from .views import SignUpView, signup_page, LoginView, login_page, welcome_page

urlpatterns = [
    
    path('signup/', signup_page, name='signup_page'), 
    path('login/', login_page, name='login_page'), 
    path('welcome/', welcome_page, name='welcome_page'),
    path('api/signup/', SignUpView.as_view(), name='signup'),  
    path('login/submit/', LoginView.as_view(), name='login_submit'), 

]
