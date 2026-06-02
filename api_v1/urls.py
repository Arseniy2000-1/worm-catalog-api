from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import HabitatViewSet, WormSpeciesViewSet, WormInstanceViewSet, FeedingRecordViewSet

# Создаем роутер (автоматический диспетчер маршрутов)
router = DefaultRouter()

# Регистрируем наши ViewSets
# Это создаст адреса: api/v1/habitats/, api/v1/species/, api/v1/instances/, api/v1/feeding/
router.register(r'habitats', HabitatViewSet, basename='habitat')
router.register(r'species', WormSpeciesViewSet, basename='species')
router.register(r'instances', WormInstanceViewSet, basename='instance')
router.register(r'feeding', FeedingRecordViewSet, basename='feeding')

# Подключаем маршруты роутера
urlpatterns = [
    path('', include(router.urls)),
]