from django.core.paginator import Paginator
from django.templatetags.static import static
from django.shortcuts import render, get_object_or_404
from .models import Product, Banner, Category, Promo, HomeBlock

def _img(obj, field="image"):
    f = getattr(obj, field, None)
    try:
        return f.url if f else ""
    except Exception:
        return getattr(obj, "image_url", "") or ""

def home(request):
    # Banner（取啟用、排序最前面多張）
    banners = Banner.objects.filter(is_active=True).order_by("ordering")
    banner_list = [{"image_url": _img(b), "title": b.title, "subtitle": b.subtitle} for b in banners]
    if not banner_list:
        banner_list = [
            {"image_url": static('home/img/p1.jpg'), "title": "標題一", "subtitle": "副標一"},
            {"image_url": static('home/img/p2.jpg'), "title": "標題二", "subtitle": "副標二"},
            {"image_url": static('home/img/p3.jpg'), "title": "標題三", "subtitle": "副標三"},
        ]

    # 分類（取 4 個）
    cats = Category.objects.all()[:4]
    categories = [{"title": c.title, "image_url": _img(c), "url": "#"} for c in cats]
    if not categories:
        categories = [
            {"title":"分類A","image_url": static('home/img/p2.jpg'), "url":"#"},
            {"title":"分類B","image_url": static('home/img/p3.jpg'), "url":"#"},
            {"title":"分類C","image_url": static('home/img/p4.jpg'), "url":"#"},
            {"title":"分類D","image_url": static('home/img/p5.jpg'), "url":"#"},
        ]

    # 熱銷商品（取 6 個）
    ps = Product.objects.all()[:6]
    products_best = [{"id":p.id,"name":p.name,"image_url": _img(p),"price":p.price} for p in ps]
    if not products_best:
        products_best = [
            {"id":1,"name":"蜜香紅茶","image_url": static('home/img/p2.jpg'),"price":280},
            {"id":2,"name":"高山金萱","image_url": static('home/img/p3.jpg'),"price":300},
            {"id":3,"name":"杉林溪烏龍","image_url": static('home/img/p4.jpg'),"price":360},
            {"id":4,"name":"青心烏龍","image_url": static('home/img/p1.jpg'),"price":320},
            {"id":5,"name":"牧場綠茶","image_url": static('home/img/p5.jpg'),"price":5000},
            {"id":6,"name":"東方美人","image_url": static('home/img/p3.jpg'),"price":360},
        ]

    # 促銷圖（取 3 張）
    promos_qs = Promo.objects.all()[:3]
    promos = [{"title":p.title,"image_url": _img(p),"url":"#"} for p in promos_qs]
    if not promos:
        promos = [
            {"title":"促銷1","image_url": static('home/img/p1.jpg'),"url":"#"},
            {"title":"促銷2","image_url": static('home/img/p3.jpg'),"url":"#"},
            {"title":"促銷3","image_url": static('home/img/p5.jpg'),"url":"#"},
        ]

    ctx = {
        "banners": banner_list,
        "categories": categories,
        "products_best": products_best,
        "promos": promos,
        "videos_block": {"image_url": static('home/img/placeholder.png')},
        "catalogue_block": {"image_url": static('home/img/placeholder.png')},
    }
    return render(request, "home/index.html", ctx)

# 分類頁：示範用 DB，若無資料就 fallback 假資料
def category(request, slug="green-tea"):
    qs = Product.objects.all()
    if not qs.exists():
        # 假資料（可先使用）
        items = [
            {"id":1, "name":"阿里山高山茶", "image_url": static('home/img/p1.jpg'), "price":320},
            {"id":2, "name":"紅玉紅茶",   "image_url": static('home/img/p2.jpg'), "price":280},
            {"id":3, "name":"東方美人",   "image_url": static('home/img/p3.jpg'), "price":360},
            {"id":4, "name":"四季春",     "image_url": static('home/img/p4.jpg'), "price":220},
            {"id":5, "name":"杉林溪",     "image_url": static('home/img/p5.jpg'), "price":340},
            {"id":6, "name":"蜜香紅茶",   "image_url": static('home/img/p6.jpg'), "price":260},
        ]
    else:
        items = [{"id":p.id, "name":p.name, "image_url": getattr(p, "image_url", static('home/img/p1.jpg')), "price":p.price} for p in qs]

    paginator = Paginator(items, 12)  # 每頁 12
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    return render(request, "home/category.html", {
        "category_title": "Green Tea",
        "page_obj": page_obj,
    })

# 產品頁：示範假資料；有 DB 就換成實抓
def product_detail(request, product_id):
    # DB 版（有 Model 就打開）
    # product = get_object_or_404(Product, pk=product_id)
    # data = {
    #   "name": product.name,
    #   "price": product.price,
    #   "image_main": product.image_url,
    #   "thumbs": [product.image_url]*4,
    #   "summary": product.summary or "好茶日常，清香回甘。",
    # }

    # 假資料版
    data = {
        "name": "有機茉莉綠茶（茶包 15 入）",
        "price": 340,
        "image_main": static('home/img/p1.jpg'),
        "thumbs": [static('home/img/p1.jpg'), static('home/img/p2.jpg'), static('home/img/p3.jpg'), static('home/img/p4.jpg')],
        "summary": "花香淡雅、口感清新，日常飲用不膩口。",
    }

    related = [
        {"id":2,"name":"紅玉紅茶","image_url": static('home/img/p2.jpg'),"price":280},
        {"id":3,"name":"東方美人","image_url": static('home/img/p3.jpg'),"price":360},
        {"id":4,"name":"四季春","image_url": static('home/img/p4.jpg'),"price":220},
        {"id":6,"name":"蜜香紅茶","image_url": static('home/img/p6.jpg'),"price":260},
    ]
    return render(request, "home/product_detail.html", {"product": data, "related": related})
