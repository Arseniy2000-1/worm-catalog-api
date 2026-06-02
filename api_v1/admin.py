from django.contrib import admin
from .models import Habitat, WormSpecies, WormInstance, FeedingRecord


@admin.register(Habitat)
class HabitatAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'moisture_level', 'temperature_range')
    list_filter = ('moisture_level',)
    search_fields = ('name', 'description')


@admin.register(WormSpecies)
class WormSpeciesAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'scientific_name', 'class_type', 
                    'habitat', 'is_endangered')
    list_filter = ('class_type', 'habitat', 'is_endangered')
    search_fields = ('name', 'scientific_name', 'description')
    list_select_related = ('habitat',)


@admin.register(WormInstance)
class WormInstanceAdmin(admin.ModelAdmin):
    list_display = ('id', 'species', 'nickname', 'length', 'status', 
                    'location', 'added_date')
    list_filter = ('species', 'status', 'location')
    search_fields = ('nickname', 'notes', 'species__name')
    list_select_related = ('species',)
    date_hierarchy = 'added_date'


@admin.register(FeedingRecord)
class FeedingRecordAdmin(admin.ModelAdmin):
    list_display = ('id', 'worm', 'food_type', 'amount', 'fed_at')
    list_filter = ('food_type', 'fed_at')
    search_fields = ('worm__nickname', 'food_type', 'notes')
    list_select_related = ('worm', 'worm__species')
    date_hierarchy = 'fed_at'