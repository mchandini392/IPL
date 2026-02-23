from django.urls import path
from rcb.views import *

app_name = 'many'

urlpatterns = [
    path('captain/',captain,name='captain')
]