from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.http import HttpResponse

from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
    SpectacularRedocView,
)


def api_home(request):
    return HttpResponse("""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>CareerConnect | Job Board API</title>
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }

            body {
                font-family: Arial, sans-serif;
                background: #f4f7fb;
                color: #172033;
                min-height: 100vh;
            }

            nav {
                display: flex;
                justify-content: space-between;
                align-items: center;
                padding: 24px 8%;
                background: white;
                border-bottom: 1px solid #e5eaf2;
            }

            .logo {
                font-size: 23px;
                font-weight: bold;
                color: #3157d5;
            }

            .nav-label {
                color: #64748b;
                font-size: 13px;
            }

            .hero {
                text-align: center;
                padding: 95px 20px 65px;
                max-width: 850px;
                margin: auto;
            }

            .tag {
                display: inline-block;
                background: #e7edff;
                color: #3157d5;
                padding: 9px 16px;
                border-radius: 30px;
                font-size: 13px;
                font-weight: bold;
                margin-bottom: 25px;
            }

            h1 {
                font-size: clamp(36px, 6vw, 55px);
                line-height: 1.15;
                margin-bottom: 22px;
                letter-spacing: -2px;
            }

            .highlight {
                color: #3157d5;
            }

            .description {
                color: #64748b;
                font-size: 17px;
                line-height: 1.8;
                max-width: 650px;
                margin: auto;
            }

            .actions {
                display: flex;
                justify-content: center;
                gap: 15px;
                flex-wrap: wrap;
                margin-top: 35px;
            }

            .button {
                display: inline-block;
                padding: 15px 25px;
                border-radius: 9px;
                text-decoration: none;
                font-weight: bold;
                transition: 0.2s;
            }

            .primary {
                background: #3157d5;
                color: white;
            }

            .primary:hover {
                background: #2444b5;
            }

            .secondary {
                background: white;
                color: #3157d5;
                border: 1px solid #dce3f0;
            }

            .secondary:hover {
                background: #eef2ff;
            }

            .features {
                max-width: 1050px;
                margin: 0 auto;
                padding: 15px 25px 80px;
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
                gap: 20px;
            }

            .feature {
                background: white;
                padding: 28px;
                border: 1px solid #e5eaf2;
                border-radius: 14px;
            }

            .feature h3 {
                margin-bottom: 12px;
                font-size: 17px;
            }

            .feature p {
                color: #64748b;
                line-height: 1.7;
                font-size: 14px;
            }

            footer {
                text-align: center;
                padding: 25px;
                border-top: 1px solid #e5eaf2;
                color: #94a3b8;
                font-size: 13px;
            }

            @media (max-width: 600px) {
                nav {
                    padding: 20px;
                }

                .hero {
                    padding-top: 65px;
                }
            }
        </style>
    </head>

    <body>
        <nav>
            <div class="logo">CareerConnect.</div>
            <div class="nav-label">Job Board API · Version 1.0</div>
        </nav>

        <section class="hero">
            <div class="tag">● API IS RUNNING</div>

            <h1>
                Connecting talent<br>
                with <span class="highlight">opportunity.</span>
            </h1>

            <p class="description">
                Welcome to CareerConnect, a job board platform API
                built to connect employers and job seekers.
                Explore the API documentation and discover the
                features available to developers.
            </p>

            <div class="actions">
                <a href="/api/docs/" class="button primary">
                    Explore Swagger →
                </a>

                <a href="/api/redoc/" class="button secondary">
                    View ReDoc →
                </a>
            </div>
        </section>

        <section class="features">
            <div class="feature">
                <h3>01. Job Management</h3>
                <p>Create, publish, search and filter job listings.</p>
            </div>

            <div class="feature">
                <h3>02. User Accounts</h3>
                <p>Separate registration and authentication for candidates and employers.</p>
            </div>

            <div class="feature">
                <h3>03. Resume Uploads</h3>
                <p>Allow candidates to upload and manage their resumes.</p>
            </div>

            <div class="feature">
                <h3>04. Applications</h3>
                <p>Submit applications, review candidates and track application statuses.</p>
            </div>
        </section>

        <footer>
            CareerConnect API · Built with Django REST Framework
        </footer>
    </body>
    </html>
    """)


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('jobs.urls')),
    path('api/', include('applications.urls')),
    path('', api_home, name='api-home'),

    # Authentication endpoints
    path('api/auth/', include('users.urls')),

    # Swagger documentation
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )