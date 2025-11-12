from .views import (CategorylistView, ProductListView,
                    ProductCreateView, ProductDetailView, ProductUpdateView, ProductDeleteView)
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('category/', CategorylistView.as_view(), name='category_list' ),
    path('', ProductListView.as_view(), name='product_list'),
    path('create/', ProductCreateView.as_view(), name='product_create'),
    path('<int:pk>/', ProductDetailView.as_view(), name='product_detail'),
    path('<int:pk>/update/', ProductUpdateView.as_view(), name='product_update'),
    path('<int:pk>/delete/', ProductDeleteView.as_view(), name='product_delete')

]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
