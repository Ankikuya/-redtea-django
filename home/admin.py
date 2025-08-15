from django.contrib import admin
from django.utils.html import format_html
from django import forms
from django.db import models as dj_models
from django.utils.safestring import mark_safe
from .models import Category, Product, Promo, Inquiry, Banner, HomeBlock

# #中文：你想顯示的提示文字（之後只改這裡就能全站套用）
IMAGE_NOTE_HTML = '<small style="color:#d9534f;font-weight:600;">建議尺寸：1920×600px，檔案小於 500KB（建議使用 WebP）</small>'

class ImageFieldNoteWidget(forms.ClearableFileInput):
    # #中文：覆寫 render，在原本檔案上傳欄位下再加一行提示
    def render(self, name, value, attrs=None, renderer=None):
        html = super().render(name, value, attrs, renderer)
        return mark_safe(f"{html}<div style='margin-top:6px'>{IMAGE_NOTE_HTML}</div>")

# #中文：把 ModelAdmin 的全域 formfield_overrides 擴充，套到所有 ImageField
admin.ModelAdmin.formfield_overrides = {
    **getattr(admin.ModelAdmin, "formfield_overrides", {}),
    dj_models.ImageField: {"widget": ImageFieldNoteWidget},
}

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'preview')
    def preview(self, obj):
        return format_html('<img src="{}" style="height:40px;border-radius:4px;">', obj.image_url)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'preview')
    search_fields = ('name',)
    def preview(self, obj):
        return format_html('<img src="{}" style="height:40px;border-radius:4px;">', obj.image_url)

@admin.register(Promo)
class PromoAdmin(admin.ModelAdmin):
    list_display = ('title', 'preview')
    def preview(self, obj):
        return format_html('<img src="{}" style="height:40px;border-radius:4px;">', obj.image_url)

@admin.register(Inquiry)
class InquiryAdmin(admin.ModelAdmin):
    list_display = ('product', 'name', 'email', 'created_at')
    list_filter = ('created_at',)

@admin.register(Banner)
class BannerAdmin(admin.ModelAdmin):
    list_display = ('title', 'ordering', 'is_active', 'preview')
    list_editable = ('ordering', 'is_active')
    list_display_links = ('title',)
    def preview(self, obj):
        return format_html('<img src="{}" style="height:60px;border-radius:6px;">', obj.image_url)

@admin.register(HomeBlock)
class HomeBlockAdmin(admin.ModelAdmin):
    list_display = ('key', 'title', 'preview')
    def preview(self, obj):
        return format_html('<img src="{}" style="height:60px;border-radius:6px;">', obj.image_url)
