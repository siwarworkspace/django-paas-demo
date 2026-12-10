
from django.conf import settings

settings.configure(
    DEBUG=False,
    ROOT_URLCONF=__name__,
 ALLOWED_HOSTS=[
    "127.0.0.1",
    "localhost",
    "192.168.149.108",
    "192.168.149.109",
    "192.168.149.110",
    "192.168.149.111",
    "192.168.149.112"
],
    MIDDLEWARE=[
        "django.middleware.security.SecurityMiddleware",
        "django.middleware.common.CommonMiddleware"
    ]
)

from django.http import HttpResponse
from django.urls import path
from django.core.wsgi import get_wsgi_application


def home(request):

    return HttpResponse("""
    <!DOCTYPE html>
    <html lang="fr">

    <head>

        <meta charset="UTF-8">

        <meta name="viewport"
              content="width=device-width, initial-scale=1">

        <title>NovaCloud - Django</title>

        <style>

            body {
                margin: 0;
                background: #0f172a;
                color: white;
                font-family: Arial, sans-serif;
                min-height: 100vh;
                display: flex;
                align-items: center;
                justify-content: center;
            }

            .card {
                background: #1e293b;
                padding: 50px;
                border: 1px solid #334155;
                border-radius: 20px;
                text-align: center;
                box-shadow: 0 20px 50px #0005;
            }

            .logo {
                color: #60a5fa;
                font-size: 24px;
                font-weight: bold;
            }

            h1 {
                font-size: 36px;
            }

            p {
                color: #94a3b8;
                line-height: 1.8;
            }

            .badge {
                display: inline-block;
                background: #14532d;
                color: #86efac;
                padding: 12px 20px;
                border-radius: 30px;
                margin-top: 20px;
            }

            .footer {
                margin-top: 30px;
                color: #64748b;
                font-size: 14px;
            }

        </style>

    </head>

    <body>

        <div class="card">

            <div class="logo">NovaCloud</div>

            <h1>Deployment successful.</h1>

            <p>
                Votre application Django est accessible
                sur la plateforme NovaCloud.
            </p>

            <p>Django - Gunicorn - Nginx</p>

            <div class="badge">
                APPLICATION OPERATIONNELLE
            </div>

            <div class="footer">
                NovaCloud | From code to cloud.
            </div>

        </div>

    </body>

    </html>
    """)


urlpatterns = [
    path("", home)
]

application = get_wsgi_application()
