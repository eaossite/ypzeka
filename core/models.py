from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.utils import timezone

# ----------------- KULLANICI VE PROFİL MODELLERİ -----------------

class UserProfile(models.Model):
    """
    Django'nun User modelini genişleten profil modeli.
    Kullanıcının rolünü (Diyetisyen/Danışan) ve role özel bilgileri tutar.
    """
    ROLE_CHOICES = (
        ('DIETITIAN', 'Diyetisyen'),
        ('CLIENT', 'Danışan'),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, verbose_name="Kullanıcı Rolü")
    phone_number = models.CharField(max_length=15, blank=True, null=True, verbose_name="Telefon Numarası")

    # Danışana özel alanlar
    dietitian = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='clients',
        limit_choices_to={'role': 'DIETITIAN'},
        verbose_name="Bağlı Olduğu Diyetisyen"
    )
    start_weight = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name="Başlangıç Kilosu")
    target_weight = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, verbose_name="Hedef Kilo")
    height = models.PositiveIntegerField(null=True, blank=True, verbose_name="Boy (cm)")
    medical_history = models.TextField(blank=True, null=True, verbose_name="Sağlık Geçmişi")

    def __str__(self):
        return f"{self.user.username} ({self.get_role_display()})"

# Her yeni User oluşturulduğunda otomatik olarak bir UserProfile oluşturmak için sinyal.
@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    instance.profile.save()

# ----------------- BESİN VERİTABANI MODELLERİ -----------------

class FoodItem(models.Model):
    """
    Besinlerin detaylı bilgilerini içeren model.
    """
    name = models.CharField(max_length=200, verbose_name="Besin Adı")
    portion_info = models.CharField(max_length=100, verbose_name="Porsiyon Bilgisi (örn: 100g, 1 adet, 1 su bardağı)")
    calories = models.DecimalField(max_digits=7, decimal_places=2, verbose_name="Kalori (kcal)")
    protein = models.DecimalField(max_digits=5, decimal_places=2, verbose_name="Protein (g)")
    carbohydrates = models.DecimalField(max_digits=5, decimal_places=2, verbose_name="Karbonhidrat (g)")
    fat = models.DecimalField(max_digits=5, decimal_places=2, verbose_name="Yağ (g)")

    def __str__(self):
        return f"{self.name} ({self.portion_info})"

# ----------------- DİYET PLANI MODELLERİ -----------------

class DietPlan(models.Model):
    """
    Bir danışan için oluşturulan genel diyet planı.
    """
    client = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='diet_plans', limit_choices_to={'role': 'CLIENT'})
    dietitian = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='created_diet_plans', limit_choices_to={'role': 'DIETITIAN'})
    start_date = models.DateField(verbose_name="Başlangıç Tarihi")
    end_date = models.DateField(verbose_name="Bitiş Tarihi")
    notes = models.TextField(blank=True, null=True, verbose_name="Diyetisyen Notları")

    def __str__(self):
        return f"{self.client.user.username} için Diyet Planı ({self.start_date} - {self.end_date})"

class DailyMealPlan(models.Model):
    """
    Diyet planının bir gününü temsil eder.
    """
    diet_plan = models.ForeignKey(DietPlan, on_delete=models.CASCADE, related_name='daily_plans')
    day_number = models.PositiveIntegerField(verbose_name="Gün Numarası") # Örneğin 1. gün, 2. gün

    def __str__(self):
        return f"{self.diet_plan.client.user.username} - {self.day_number}. Gün"

class MealItem(models.Model):
    """
    Bir öğünde tüketilecek besini ve miktarını belirtir.
    """
    MEAL_CHOICES = (
        ('BREAKFAST', 'Kahvaltı'),
        ('LUNCH', 'Öğle Yemeği'),
        ('DINNER', 'Akşam Yemeği'),
        ('SNACK', 'Ara Öğün'),
    )
    daily_plan = models.ForeignKey(DailyMealPlan, on_delete=models.CASCADE, related_name='meals')
    meal_type = models.CharField(max_length=10, choices=MEAL_CHOICES, verbose_name="Öğün Tipi")
    food_item = models.ForeignKey(FoodItem, on_delete=models.PROTECT, verbose_name="Besin")
    quantity = models.DecimalField(max_digits=5, decimal_places=2, verbose_name="Miktar") # Örneğin 1.5 (porsiyon)

    def __str__(self):
        return f"{self.get_meal_type_display()} - {self.food_item.name} ({self.quantity} porsiyon)"

# ----------------- DANIŞAN TAKİP MODELLERİ -----------------

class FoodLog(models.Model):
    """
    Danışanın gün içinde tükettiği besinlerin kaydı.
    """
    client = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='food_logs', limit_choices_to={'role': 'CLIENT'})
    food_item = models.ForeignKey(FoodItem, on_delete=models.PROTECT, verbose_name="Tüketilen Besin")
    quantity = models.DecimalField(max_digits=5, decimal_places=2, verbose_name="Miktar")
    log_date = models.DateTimeField(default=timezone.now, verbose_name="Kayıt Tarihi")

    def __str__(self):
        return f"{self.client.user.username} - {self.food_item.name} ({self.log_date.strftime('%Y-%m-%d')})"

class ProgressUpdate(models.Model):
    """
    Danışanın kilo gibi ilerleme güncellemeleri.
    """
    client = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='progress_updates', limit_choices_to={'role': 'CLIENT'})
    weight = models.DecimalField(max_digits=5, decimal_places=2, verbose_name="Güncel Kilo (kg)")
    update_date = models.DateField(default=timezone.now, verbose_name="Güncelleme Tarihi")
    notes = models.TextField(blank=True, null=True, verbose_name="Danışan Notları")

    def __str__(self):
        return f"{self.client.user.username} - {self.weight} kg ({self.update_date})"
