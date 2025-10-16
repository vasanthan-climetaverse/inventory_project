"""from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import InventoryViewSet

router = DefaultRouter()
router.register(r'inventory', InventoryViewSet)

urlpatterns = [
    path('', include(router.urls)),
     path('items/', ItemListCreateView.as_view(), name='item-list-create'),
    path('items/<int:pk>/', ItemRetrieveUpdateDestroyView.as_view(), name='item-detail'),
    path('orders/',UserOrderListCreateView.as_view(),name='order-create')
]

"""



from django.urls import path
from .views import ItemListCreateView
from .views import ItemRetrieveUpdateDestroyView
from .views import UserOrderListCreateView
from .views import UserOrderRetrieveUpdateDestroyView
from .views import GeminiView
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from .views import UserRegisterView
from .views import UserLoginView
from .views import CurrentUserView
from .views import ImageUploadView


urlpatterns = [
    path('items/', ItemListCreateView.as_view(), name='item-details'),
    path('items/<int:pk>/', ItemRetrieveUpdateDestroyView.as_view(), name='item-update'),
    path('orders/',UserOrderListCreateView.as_view(),name='order-details'),
    path('orders/<int:pk>/',UserOrderRetrieveUpdateDestroyView.as_view(), name='order-update'),
    path('gemini/', GeminiView.as_view(), name='gemini-api'),
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('signup/', UserRegisterView.as_view(), name='user-signup'),
    path('login/', UserLoginView.as_view(), name='user-login'),
    path('user/', CurrentUserView.as_view(), name='current-user'),

    path('upload/',ImageUploadView.as_view(),name='image-upload'),

]

