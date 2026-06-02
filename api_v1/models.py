from django.db import models
from django.conf import settings


class Habitat(models.Model):
    """Среда обитания червей (почва, вода, компост и т.д.)"""
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    moisture_level = models.CharField(
        max_length=20,
        choices=[
            ('dry', 'Сухая'),
            ('moderate', 'Умеренная'),
            ('wet', 'Влажная'),
            ('aquatic', 'Водная'),
        ],
        default='moderate'
    )
    temperature_range = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return self.name


class WormSpecies(models.Model):
    """Виды червей"""
    SCIENTIFIC_CLASS = [
        ('oligochaeta', 'Малощетинковые'),
        ('polychaeta', 'Многощетинковые'),
        ('hirudinea', 'Пиявки'),
        ('nematoda', 'Нематоды'),
        ('platyhelminthes', 'Плоские черви'),
    ]

    name = models.CharField(max_length=200)
    scientific_name = models.CharField(max_length=200, unique=True)
    class_type = models.CharField(max_length=50, choices=SCIENTIFIC_CLASS)
    description = models.TextField(blank=True)
    average_length = models.DecimalField(
        max_digits=5, 
        decimal_places=2, 
        help_text="Средняя длина в см",
        null=True, 
        blank=True
    )
    habitat = models.ForeignKey(
        Habitat, 
        on_delete=models.CASCADE, 
        related_name='worm_species'
    )
    is_endangered = models.BooleanField(default=False)
    discovered_year = models.IntegerField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['scientific_name']

    def __str__(self):
        return f"{self.name} ({self.scientific_name})"


class WormInstance(models.Model):
    """Конкретные экземпляры червей в каталоге"""
    STATUS_CHOICES = [
        ('alive', 'Живой'),
        ('deceased', 'Мертвый'),
        ('studying', 'Изучается'),
        ('released', 'Выпущен'),
    ]

    species = models.ForeignKey(
        WormSpecies, 
        on_delete=models.CASCADE, 
        related_name='instances'
    )
    nickname = models.CharField(max_length=100, blank=True)
    length = models.DecimalField(
        max_digits=5, 
        decimal_places=2, 
        help_text="Длина в см"
    )
    weight = models.DecimalField(
        max_digits=6, 
        decimal_places=3, 
        help_text="Вес в граммах",
        null=True, 
        blank=True
    )
    age_days = models.IntegerField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='alive')
    location = models.CharField(max_length=200, blank=True)
    notes = models.TextField(blank=True)
    added_date = models.DateTimeField(auto_now_add=True)
    last_observation = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-added_date']

    def __str__(self):
        return f"{self.species.name} - {self.nickname or f'#{self.id}'}"


class FeedingRecord(models.Model):
    """Записи о кормлении червей"""
    worm = models.ForeignKey(
        WormInstance, 
        on_delete=models.CASCADE, 
        related_name='feeding_records'
    )
    food_type = models.CharField(max_length=100)
    amount = models.CharField(max_length=50, help_text="Количество еды")
    fed_at = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ['-fed_at']

    def __str__(self):
        return f"{self.worm} - {self.food_type} ({self.fed_at.strftime('%Y-%m-%d')})"