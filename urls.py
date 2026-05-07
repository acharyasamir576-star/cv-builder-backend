# urls.py
from django.urls import path
from .views import RegisterView, LoginView, ProfileView, RefreshTokenView, NotificationReadView, NotificationListView, \
    ForgotPasswordView, ResetPasswordView, MarkAllNotificationsAsReadView, UnreadNotificationCountView, \
    ChangePasswordView, UpdateProfilePicture, VerifyOTPView, SetNewPasswordView, AdminNotificationListView

urlpatterns = [
    path('api/register/', RegisterView.as_view(), name='register'),
    path('api/login/', LoginView.as_view(), name='login'),

    path('api/profile/', ProfileView.as_view(), name='profile'),

    path('api/notifications/', NotificationListView.as_view(), name='notification-list'),
    path('api/admin-notifications/', AdminNotificationListView.as_view(), name='admin-notification-list'),
    path('api/notifications/<int:notification_id>/read/', NotificationReadView.as_view(), name='notification-read'),
    path('api/notifications/mark-all-as-read/', MarkAllNotificationsAsReadView.as_view(), name='mark-all-notifications-read'),
    path('api/notifications/unread/count/', UnreadNotificationCountView.as_view(), name='unread-notification-count'),

    path('api/auth/forgot-password/', ForgotPasswordView.as_view(), name='forgot-password'),
    path('api/auth/verify-otp/', VerifyOTPView.as_view(), name='verify-otp'),  # New endpoint
    path('api/auth/set-new-password/', SetNewPasswordView.as_view(), name='set-new-password'),

    path('api/auth/change-password/', ChangePasswordView.as_view(), name='change-password'),
    path('api/profile/update-picture/', UpdateProfilePicture.as_view(), name='update-profile-picture'),

    path('api/token/refresh/', RefreshTokenView.as_view(), name='token_refresh'),
]
