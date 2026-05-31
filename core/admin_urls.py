from django.urls import path
from core import admin_views

urlpatterns = [
    path('', admin_views.admin_dashboard, name='admin_dashboard'),

    # Events
    path('events/', admin_views.admin_events, name='admin_events'),
    path('events/create/', admin_views.admin_event_create, name='admin_event_create'),
    path('events/<int:pk>/edit/', admin_views.admin_event_edit, name='admin_event_edit'),
    path('events/<int:pk>/delete/', admin_views.admin_event_delete, name='admin_event_delete'),

    # Organizations
    path('organizations/', admin_views.admin_organizations, name='admin_organizations'),
    path('organizations/create/', admin_views.admin_organization_create, name='admin_organization_create'),
    path('organizations/<int:pk>/edit/', admin_views.admin_organization_edit, name='admin_organization_edit'),
    path('organizations/<int:pk>/delete/', admin_views.admin_organization_delete, name='admin_organization_delete'),
    path('organizations/<int:pk>/verify/', admin_views.admin_organization_verify, name='admin_organization_verify'),

    # Categories
    path('categories/', admin_views.admin_categories, name='admin_categories'),
    path('categories/<int:pk>/delete/', admin_views.admin_category_delete, name='admin_category_delete'),

    # Registrations
    path('registrations/', admin_views.admin_registrations, name='admin_registrations'),
    path('registrations/<int:pk>/<str:action>/', admin_views.admin_registration_update, name='admin_registration_update'),

    # Users
    path('users/', admin_views.admin_users, name='admin_users'),
]
