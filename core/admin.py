from django.contrib import admin
from .models import (
    UserProfile,
    FoodItem,
    DietPlan,
    DailyMealPlan,
    MealItem,
    FoodLog,
    ProgressUpdate
)

# Modelleri admin paneline kaydetme
admin.site.register(UserProfile)
admin.site.register(FoodItem)
admin.site.register(DietPlan)
admin.site.register(DailyMealPlan)
admin.site.register(MealItem)
admin.site.register(FoodLog)
admin.site.register(ProgressUpdate)
