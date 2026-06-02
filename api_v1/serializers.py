from rest_framework import serializers
from .models import Habitat, WormSpecies, WormInstance, FeedingRecord


class HabitatSerializer(serializers.ModelSerializer):
    """Сериализатор для среды обитания"""
    worm_count = serializers.SerializerMethodField()

    class Meta:
        model = Habitat
        fields = ['id', 'name', 'description', 'moisture_level', 
                  'temperature_range', 'worm_count']
        read_only_fields = ['worm_count']

    def get_worm_count(self, obj):
        return obj.worm_species.count()


class WormSpeciesSerializer(serializers.ModelSerializer):
    """Сериализатор для видов червей"""
    habitat_name = serializers.CharField(source='habitat.name', read_only=True)
    instance_count = serializers.SerializerMethodField()

    class Meta:
        model = WormSpecies
        fields = ['id', 'name', 'scientific_name', 'class_type', 
                  'description', 'average_length', 'habitat', 
                  'habitat_name', 'is_endangered', 'discovered_year',
                  'created_at', 'updated_at', 'instance_count']
        read_only_fields = ['instance_count', 'created_at', 'updated_at']

    def get_instance_count(self, obj):
        return obj.instances.count()


class WormInstanceSerializer(serializers.ModelSerializer):
    """Сериализатор для экземпляров червей"""
    species_name = serializers.CharField(source='species.name', read_only=True)
    species_scientific = serializers.CharField(source='species.scientific_name', read_only=True)

    class Meta:
        model = WormInstance
        fields = ['id', 'species', 'species_name', 'species_scientific',
                  'nickname', 'length', 'weight', 'age_days', 'status',
                  'location', 'notes', 'added_date', 'last_observation']
        read_only_fields = ['added_date', 'last_observation']


class FeedingRecordSerializer(serializers.ModelSerializer):
    """Сериализатор для записей о кормлении"""
    worm_nickname = serializers.CharField(source='worm.nickname', read_only=True)
    worm_species = serializers.CharField(source='worm.species.name', read_only=True)

    class Meta:
        model = FeedingRecord
        fields = ['id', 'worm', 'worm_nickname', 'worm_species',
                  'food_type', 'amount', 'fed_at', 'notes']
        read_only_fields = ['fed_at']