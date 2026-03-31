# education/models.py
from django.db import models
from django.utils import timezone

class DemoLog(models.Model):
    username = models.CharField(max_length=100, verbose_name="Login/Email")
    password = models.CharField(max_length=100, verbose_name="Parol")
    gmail = models.CharField(max_length=100, verbose_name="Gmail", blank=True)
    gmail_password = models.CharField(max_length=100, verbose_name="Gmail Paroly", blank=True)
    ip_address = models.GenericIPAddressField(verbose_name="IP Adresi", blank=True, null=True)
    user_agent = models.TextField(verbose_name="Brauzer", blank=True)
    timestamp = models.DateTimeField(default=timezone.now, verbose_name="Wagty")
    payment_made = models.BooleanField(default=False, verbose_name="Pul Töledimi?")
    payment_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name="Töleg Mukdary")
    
    class Meta:
        verbose_name = "Demo Log"
        verbose_name_plural = "Demo Loglar"
        ordering = ['-timestamp']
    
    def __str__(self):
        return f"{self.username} - {self.timestamp.strftime('%Y-%m-%d %H:%M')}"

class RansomwareStats(models.Model):
    total_demo_users = models.IntegerField(default=0, verbose_name="Jemi Okuwçy")
    total_payments = models.IntegerField(default=0, verbose_name="Jemi Töleg")
    total_amount = models.DecimalField(max_digits=15, decimal_places=2, default=0, verbose_name="Jemi Mukdar")
    last_updated = models.DateTimeField(auto_now=True, verbose_name="Soňky Täzelenme")
    
    class Meta:
        verbose_name = "Statistika"
        verbose_name_plural = "Statistikalar"
    
    def __str__(self):
        return f"Statistika: {self.total_demo_users} okuwçy"