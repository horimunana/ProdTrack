from django.contrib import admin
from django.contrib.admin import DateFieldListFilter
from .models import *

admin.site.site_header = "ProdTruck"
admin.site.site_title = "ProdTruck"
admin.site.index_title = "Gestion des produits"

# Register your models here.s
@admin.register(Profile)
class Admin_profile(admin.ModelAdmin):
    list_display = ('id','user','nom','tel','role')
    search_fields = ('nom','tel','role')
    list_filter = ('role','nom')


@admin.register(Categories)
class Categories_admin(admin.ModelAdmin):
    list_display = ('id','category_name')
    search_fields  = ['category_name']
    list_filter = ('category_name',)


@admin.register(Type)
class TypeAdmin(admin.ModelAdmin):
    list_display = ('id', 'type')        # or ('id', 'name') if the field is 'name'
    search_fields = ['type']             # must be a list or tuple
    list_filter = ['type']               # list or tuple is fine


@admin.register(Product)
class Product_admin(admin.ModelAdmin):
    list_display = ('id','product_name','description','category','price','created_at')
    search_fields  = ('product_name',)
    readonly_fields = ('created_at',)
    list_filter = ('created_at','category')
    list_editable = ('description','product_name','price')
    ordering = ('-created_at',)
    list_per_page = 20
    autocomplete_fields = ('category',)
    fieldsets = (
        (None, {
            'fields': ('product_name', 'description', 'category', 'price')
        }),
        ('Dates', {
            'fields': ('created_at',)
        }),
    )

@admin.register(Movement_product)
class Movement_product_admin(admin.ModelAdmin):
    list_display = ('id','product','created_at')
    search_fields  = ['created_at']
    ordering = ('-created_at',) 
    list_per_page = 10

@admin.register(Current_stock)
class Current_stock_admin(admin.ModelAdmin):
    list_display = ('product','quantity')
    list_filter = ('product',)
    list_per_page = 15
