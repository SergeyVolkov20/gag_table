from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import *

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ('email', 'phone_number', 'registration_date', 'is_staff')
    list_filter = ('is_staff', 'is_superuser', 'is_active')
    search_fields = ('email', 'phone_number')
    ordering = ('-registration_date',)
    
    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Personal info', {'fields': ('phone_number',)}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login', 'registration_date')}),
    )
    
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'phone_number', 'password1', 'password2'),
        }),
    )

@admin.register(Position)
class PositionAdmin(admin.ModelAdmin):
    list_display = ('title', 'salary')
    search_fields = ('title',)

@admin.register(Staff)
class StaffAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'position', 'email', 'phone_number')
    list_filter = ('position',)
    search_fields = ('full_name', 'email', 'phone_number')

@admin.register(Shift)
class ShiftAdmin(admin.ModelAdmin):
    list_display = ('staff', 'start_time', 'end_time')
    list_filter = ('staff', 'start_time')
    date_hierarchy = 'start_time'

@admin.register(GameStation)
class GameStationAdmin(admin.ModelAdmin):
    list_display = ('name', 'status')
    list_filter = ('status',)
    search_fields = ('name',)

@admin.register(GameZone)
class GameZoneAdmin(admin.ModelAdmin):
    list_display = ('name', 'hourly_rate', 'is_active', 'game_station')
    list_filter = ('is_active', 'game_station')
    search_fields = ('name',)

@admin.register(Visitor)
class VisitorAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'phone_number', 'user')
    search_fields = ('full_name', 'phone_number')

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'status', 'total_cost', 'guest_count', 'game_zone')
    list_filter = ('status', 'game_zone')
    search_fields = ('user__email',)

@admin.register(Visit)
class VisitAdmin(admin.ModelAdmin):
    list_display = ('visitor', 'booking', 'arrival_time', 'departure_time')
    list_filter = ('arrival_time',)
    date_hierarchy = 'arrival_time'