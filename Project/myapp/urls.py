from django.urls import path
from . import views

urlpatterns = [
      path('', views.home, name='home'),  
      path('about/',views.about,name="about"),
      path('login/', views.user_login, name='login'),
      path('signup/', views.signup, name='signup'),
      path('logout/', views.user_logout, name='logout'),  # if you added logout
      path('sportscategory/',views.sportscategory,name="sportscategory"),
      path('sports_list/<str:category>/',views.sports_list, name='sports_list'),       
      path('levels/<int:sport_id>/',views.levels_page, name='levels_page'),
      path('quiz/<int:sport_id>/<int:level_id>/', views.quiz_page, name='quiz_page'),
      path('quiz_result/<int:sport_id>/<int:level_id>/', views.quiz_result, name='quiz_result'),
      path('view_answers/<int:sport_id>/<int:level_id>/', views.view_answers, name='view_answers'),
      path('facts/<int:sport_id>/<int:level_id>/', views.sport_facts_view, name='sport_facts'),
]
