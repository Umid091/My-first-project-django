from django.urls import path 
from .views import user_test1, user_test2 

urlpatterns = [ 
    path('user1/', user_test1),
    path('user2/', user_test2),
]