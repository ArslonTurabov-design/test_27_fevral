from django.urls import path
from .views import (
    CategoryListView,
    ProductCreateView,
    OrderUpdateView,
    CustomerDeleteView,
    OrderItemDetailView
)

urlpatterns = [
    path('categories/', CategoryListView.as_view()),
    path('products/create/', ProductCreateView.as_view()),
    path('orders/<int:pk>/update/', OrderUpdateView.as_view()),
    path('customers/<int:pk>/delete/', CustomerDeleteView.as_view()),
    path('order-items/<int:pk>/', OrderItemDetailView.as_view()),
]