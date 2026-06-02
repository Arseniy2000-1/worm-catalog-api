from rest_framework import viewsets, status, filters
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import Habitat, WormSpecies, WormInstance, FeedingRecord
from .serializers import (
    HabitatSerializer, WormSpeciesSerializer, 
    WormInstanceSerializer, FeedingRecordSerializer
)


class HabitatViewSet(viewsets.ModelViewSet):
    """
    ViewSet для работы со средами обитания.
    
    Поддерживает все CRUD-операции, включая массовое создание,
    обновление и удаление. Фильтрация по name и moisture_level.
    """
    queryset = Habitat.objects.all()
    serializer_class = HabitatSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'moisture_level']

    def create(self, request, *args, **kwargs):
        """POST - создание одной или нескольких сред обитания"""
        many = isinstance(request.data, list)
        serializer = self.get_serializer(data=request.data, many=many)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(
            serializer.data, 
            status=status.HTTP_201_CREATED, 
            headers=headers
        )

    def update(self, request, *args, **kwargs):
        """PATCH/PUT - обновление среды обитания"""
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        return Response(serializer.data)

    def destroy(self, request, *args, **kwargs):
        """DELETE - удаление среды обитания"""
        instance = self.get_object()
        self.perform_destroy(instance)
        return Response(status=status.HTTP_204_NO_CONTENT)


class WormSpeciesViewSet(viewsets.ModelViewSet):
    """
    ViewSet для работы с видами червей.
    
    Поддерживает все CRUD-операции. 
    Фильтрация по class_type, habitat, is_endangered.
    """
    queryset = WormSpecies.objects.select_related('habitat').all()
    serializer_class = WormSpeciesSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['class_type', 'habitat', 'is_endangered']
    search_fields = ['name', 'scientific_name', 'description']
    ordering_fields = ['name', 'scientific_name', 'average_length', 'created_at']

    def create(self, request, *args, **kwargs):
        """POST - создание одного или нескольких видов"""
        many = isinstance(request.data, list)
        serializer = self.get_serializer(data=request.data, many=many)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(
            serializer.data, 
            status=status.HTTP_201_CREATED, 
            headers=headers
        )

    def update(self, request, *args, **kwargs):
        """PATCH/PUT - обновление вида"""
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        return Response(serializer.data)

    def destroy(self, request, *args, **kwargs):
        """DELETE - удаление вида"""
        instance = self.get_object()
        self.perform_destroy(instance)
        return Response(status=status.HTTP_204_NO_CONTENT)


class WormInstanceViewSet(viewsets.ModelViewSet):
    """
    ViewSet для работы с экземплярами червей.
    
    Поддерживает все CRUD-операции.
    Фильтрация по species, status, location.
    """
    queryset = WormInstance.objects.select_related('species').all()
    serializer_class = WormInstanceSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['species', 'status', 'location']
    search_fields = ['nickname', 'notes', 'species__name']
    ordering_fields = ['length', 'weight', 'age_days', 'added_date']

    def create(self, request, *args, **kwargs):
        """POST - создание одного или нескольких экземпляров"""
        many = isinstance(request.data, list)
        serializer = self.get_serializer(data=request.data, many=many)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(
            serializer.data, 
            status=status.HTTP_201_CREATED, 
            headers=headers
        )

    def update(self, request, *args, **kwargs):
        """PATCH/PUT - обновление экземпляра"""
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        return Response(serializer.data)

    def destroy(self, request, *args, **kwargs):
        """DELETE - удаление экземпляра"""
        instance = self.get_object()
        self.perform_destroy(instance)
        return Response(status=status.HTTP_204_NO_CONTENT)


class FeedingRecordViewSet(viewsets.ModelViewSet):
    """
    ViewSet для работы с записями о кормлении.
    
    Поддерживает все CRUD-операции.
    Фильтрация по worm, food_type.
    """
    queryset = FeedingRecord.objects.select_related('worm__species').all()
    serializer_class = FeedingRecordSerializer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['worm', 'food_type']
    ordering_fields = ['fed_at']

    def create(self, request, *args, **kwargs):
        """POST - создание одной или нескольких записей о кормлении"""
        many = isinstance(request.data, list)
        serializer = self.get_serializer(data=request.data, many=many)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(
            serializer.data, 
            status=status.HTTP_201_CREATED, 
            headers=headers
        )

    def update(self, request, *args, **kwargs):
        """PATCH/PUT - обновление записи о кормлении"""
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        return Response(serializer.data)

    def destroy(self, request, *args, **kwargs):
        """DELETE - удаление записи о кормлении"""
        instance = self.get_object()
        self.perform_destroy(instance)
        return Response(status=status.HTTP_204_NO_CONTENT)