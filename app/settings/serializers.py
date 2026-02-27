import re
from rest_framework import serializers
from rest_framework.exceptions import ValidationError

from app.settings.models import Settings

class SettingsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Settings
        fields = ['id', 'key', 'title', 'description', 'is_public', 'updated_at']
        read_only_fields = ['updated_at']
    
    def validate_key(self, value):
        if not re.match(r'^[a-z][a-z0-9_]*$', value):
            raise ValidationError(
                'Ключ должен содержать только латинские буквы в нижнем регистре, цифры и нижнее подчеркивание, и начинаться с буквы.'
            )
        return value
    
    def validate_title(self, value):
        if len(value.strip()) < 3:
            raise ValidationError('Заголовок должен содержать минимум 3 символа.')
        return value
    
    def validate_description(self, value):
        if len(value.strip()) < 10:
            raise ValidationError('Описание должно содержать минимум 10 символов.')
        return value