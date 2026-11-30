from django.urls import path

from my_site.views import *

urlpatterns = [
    path('products/', ApiProductListView.as_view()),
    path('product/<int:id>/', ApiProductView.as_view()),
]