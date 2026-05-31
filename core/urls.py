from django.urls import path
from . import views, volunteer_views, organizer_views, admin_views

urlpatterns = [
    # Public
    path('', views.home, name='home'),
    path('events/', views.event_list, name='event_list'),
    path('events/<int:pk>/', views.event_detail, name='event_detail'),
    path('events/<int:pk>/apply/', views.event_apply, name='event_apply'),
    path('events/<int:pk>/save/', views.toggle_save_event, name='toggle_save_event'),
    path('organizations/', views.organization_list, name='organization_list'),

    # Volunteer
    path('volunteer/', volunteer_views.dashboard, name='volunteer_dashboard'),
    path('volunteer/registrations/', volunteer_views.registrations, name='volunteer_registrations'),
    path('volunteer/registrations/<int:pk>/cancel/', volunteer_views.cancel_registration, name='volunteer_cancel'),
    path('volunteer/saved/', volunteer_views.saved_events, name='volunteer_saved'),
    path('volunteer/profile/', volunteer_views.profile, name='volunteer_profile'),

    # Organizer
    path('organizer/', organizer_views.dashboard, name='organizer_dashboard'),
    path('organizer/events/', organizer_views.events, name='organizer_events'),
    path('organizer/events/create/', organizer_views.event_create, name='organizer_event_create'),
    path('organizer/events/<int:pk>/edit/', organizer_views.event_edit, name='organizer_event_edit'),
    path('organizer/events/<int:pk>/delete/', organizer_views.event_delete, name='organizer_event_delete'),
    path('organizer/registrations/', organizer_views.registrations, name='organizer_registrations'),
    path('organizer/registrations/<int:pk>/<str:action>/', organizer_views.registration_update, name='organizer_reg_update'),
    path('organizer/profile/', organizer_views.profile, name='organizer_profile'),

    # Admin
    path('admin-panel/', admin_views.dashboard, name='admin_dashboard'),
    path('admin-panel/events/', admin_views.events, name='admin_events'),
    path('admin-panel/events/create/', admin_views.event_create, name='admin_event_create'),
    path('admin-panel/events/<int:pk>/edit/', admin_views.event_edit, name='admin_event_edit'),
    path('admin-panel/events/<int:pk>/delete/', admin_views.event_delete, name='admin_event_delete'),
    path('admin-panel/organizations/', admin_views.organizations, name='admin_organizations'),
    path('admin-panel/organizations/create/', admin_views.organization_create, name='admin_org_create'),
    path('admin-panel/organizations/<int:pk>/edit/', admin_views.organization_edit, name='admin_org_edit'),
    path('admin-panel/organizations/<int:pk>/delete/', admin_views.organization_delete, name='admin_org_delete'),
    path('admin-panel/organizations/<int:pk>/verify/', admin_views.organization_verify, name='admin_org_verify'),
    path('admin-panel/categories/', admin_views.categories, name='admin_categories'),
    path('admin-panel/categories/<int:pk>/delete/', admin_views.category_delete, name='admin_cat_delete'),
    path('admin-panel/registrations/', admin_views.registrations, name='admin_registrations'),
    path('admin-panel/registrations/<int:pk>/<str:action>/', admin_views.registration_update, name='admin_reg_update'),
    path('admin-panel/volunteers/', admin_views.volunteers, name='admin_volunteers'),
    path('admin-panel/organizers/', admin_views.organizers, name='admin_organizers'),
    path('admin-panel/users/<int:pk>/toggle-ban/', admin_views.user_toggle_ban, name='admin_toggle_ban'),
]
