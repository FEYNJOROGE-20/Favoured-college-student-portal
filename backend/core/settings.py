# Add to INSTALLED_APPS
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'rest_framework',     # Add this
    'corsheaders',        # Add this
    'portal',             # Add this
]

# Add to MIDDLEWARE (Place at the very top)
MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware', # Add this first
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.common.middleware.CommonMiddleware',
    # ... rest of middlewares
]

# Add this at the absolute bottom of the file
CORS_ALLOWED_ORIGINS = [
    "http://localhost:5173", # Vite local server address
]
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.TokenAuthentication',
    ],
}
