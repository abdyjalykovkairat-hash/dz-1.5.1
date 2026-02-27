from django.db import models

class Settings(models.Model):
    key = models.SlugField(
        max_length=100,
        unique=True
    )
    is_public = models.BooleanField(default=False)
    updated_at = models.DateTimeField(auto_now=True)

    title = models.CharField(max_length=255)
    description = models.TextField()

    def __str__(self):
        return self.key

    class Meta:
        verbose_name = 'Настройка'
        verbose_name_plural = 'Настройки'
        ordering = ['key']