# home/models.py
from django.db import models
from django.templatetags.static import static  # #中文：提供預設圖用

def _safe_url(f):  # #中文：沒圖回預設圖
    try:
        if f:
            return f.url
    except Exception:
        pass
    return static('img/placeholder.png')


class Category(models.Model):
    title = models.CharField(max_length=100)
    url = models.URLField(blank=True)  # #中文：可留白
    image = models.ImageField(upload_to='categories/', blank=True, null=True)  # #中文：上傳到 media/categories/，可留白

    class Meta:
        ordering = ['id']  # #中文：預設照建立順序

    def __str__(self):
        return self.title

    @property
    def image_url(self):
        """
        #中文：統一取圖網址（有圖用上傳圖；沒圖回傳 static 預設圖）
        使用方式：c.image_url
        """
        try:
            if self.image:
                return self.image.url
        except Exception:
            pass
        return static('img/placeholder.png')


class Product(models.Model):
    name = models.CharField(max_length=120)
    price = models.PositiveIntegerField()
    image = models.ImageField(upload_to='products/', blank=True, null=True)  # #中文：上傳到 media/products/，可留白

    class Meta:
        ordering = ['id']  # #中文：預設照建立順序

    def __str__(self):
        return self.name

    @property
    def image_url(self):
        """
        #中文：統一取圖網址；模板可用 {{ p.image_url }} 或 {{ p.image.url|default:'...' }}
        """
        try:
            if self.image:
                return self.image.url
        except Exception:
            pass
        return static('img/placeholder.png')


class Promo(models.Model):
    title = models.CharField(max_length=120)
    url = models.URLField(blank=True)
    image = models.ImageField(upload_to='promos/', blank=True, null=True)  # #中文：上傳到 media/promos/，可留白

    class Meta:
        ordering = ['id']

    def __str__(self):
        return self.title

    @property
    def image_url(self):
        """
        #中文：統一取圖網址
        """
        try:
            if self.image:
                return self.image.url
        except Exception:
            pass
        return static('img/placeholder.png')


class Inquiry(models.Model):
    product = models.ForeignKey(
        'Product',
        on_delete=models.CASCADE,
        related_name='inquiries',  # #中文：之後可用 product.inquiries.all()
        verbose_name='商品'
    )
    name = models.CharField(max_length=50, verbose_name='姓名')
    email = models.EmailField(verbose_name='Email')
    message = models.TextField(verbose_name='訊息')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='建立時間')

    class Meta:
        ordering = ['-created_at']  # #中文：最新在前
        verbose_name = '詢問單'
        verbose_name_plural = '詢問單'

    def __str__(self):
        return f"{self.name} - {self.product.name}"


class Banner(models.Model):
    # #中文：首頁最上方大圖（取一筆啟用中的）
    title = models.CharField(max_length=150, blank=True)
    subtitle = models.CharField(max_length=200, blank=True)
    image = models.ImageField(upload_to='banners/', blank=True, null=True)
    cta1_text = models.CharField(max_length=50, blank=True)
    cta1_url = models.URLField(blank=True)
    cta2_text = models.CharField(max_length=50, blank=True)
    cta2_url = models.URLField(blank=True)
    is_active = models.BooleanField(default=True)
    ordering = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ['ordering', 'id']

    def __str__(self):
        return self.title or f"Banner #{self.pk}"

    @property
    def image_url(self):
        return _safe_url(self.image)


class HomeBlock(models.Model):
    # #中文：首頁底部兩張圖（Videos / Catalogue）
    KEY_CHOICES = [
        ('videos', 'Videos 區塊圖'),
        ('catalogue', 'Catalogue 區塊圖'),
    ]
    key = models.CharField(max_length=20, choices=KEY_CHOICES, unique=True)
    title = models.CharField(max_length=120, blank=True)
    image = models.ImageField(upload_to='home_blocks/', blank=True, null=True)

    class Meta:
        ordering = ['key']

    def __str__(self):
        return dict(self.KEY_CHOICES).get(self.key, self.key)

    @property
    def image_url(self):
        return _safe_url(self.image)
