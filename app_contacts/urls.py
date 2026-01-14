from django.urls import path
from.views import test_func, test2_func
    
urlpatterns = [
    path('bosh sahifa', test_func),
    path('ikkinchi-sahifa', test2_func),
]
