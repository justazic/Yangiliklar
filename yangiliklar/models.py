from django.db import models

# Create your models here.

class YangilikKategoriyasi(models.Model):
    nomi = models.CharField(max_length=100)
    
    def __str__(self):
        return self.nomi
    
    class Meta:
        verbose_name = "Yangiliklar Kategoriyasi"
        verbose_name_plural = "Yangiliklar Kategoriyalari"


class Yangilik(models.Model):
    sarlavha = models.CharField(max_length=250)
    matn = models.TextField()
    kategoriya = models.ForeignKey(YangilikKategoriyasi, on_delete=models.CASCADE)
    chop_etilgan_sana = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.sarlavha} ({self.kategoriya.nomi})"


class Meta:
    verbose_name = "Yangilik"
    verbose_name_prular = "Yangiliklat"