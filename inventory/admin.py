from django.contrib import admin

# Register your models here.
from .models import Item,UploadedImage
admin.site.register(Item)
admin.site.register(UploadedImage)
