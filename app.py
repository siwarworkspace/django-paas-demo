
import os

from django.conf import settings

settings.configure(
    DEBUG=False,
    SECRET_KEY=os.environ["DJANGO_SECRET_KEY"],
    ROOT_URLCONF=__name__,
    ALLOWED_HOSTS=[
        "127.0.0.1",
        "localhost",
        "192.168.149.108",
        "192.168.149.109"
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
              content="width=device-width, initial-scale=1.0">
        <title>NovaCloud - Django</title>

        <style>
            body {
                margin: 0;
                min-height: 100vh;
                display: flex;
                align-items: center;
                justify-content: center;
                background: #0f172a;
                color: white;
                font-family: Arial, sans-serif;
            }

            .card {
                background: #1e293b;
                padding: 50px;
                border-radius: 20px;
                text-align: center;
                max-width: 600px;
                box-shadow: 0 20px 50px #0004;
            }

            .brand {
                color: #60a5fa;
                font-size: 22px;
                font-weight: bold;
            }

            h1 {
                font-size: 36px;
            }

            p {
                color: #94a3b8;
                line-height: 1.7;
            }

            .status {
                display: inline-block;
                margin-top: 20px;
                padding: 12px 20px;
                background: #064e3b;
                color: #6ee7b7;
                border-radius: 30px;
            }

            .tech {
                margin-top: 30px;
                color: #60a5fa;
            }
        </style>
    </head>

    <body>
        <div class="card">

            <div class="brand">NovaCloud</div>

            <h1>Deployment successful.</h1>

            <p>
                Votre application Django est accessible
                sur la plateforme NovaCloud.
            </p>

            <p>From code to cloud.</p>

            <div class="status">
                APPLICATION OPERATIONNELLE
            </div>

            <div class="tech">
                Django | Python | Gunicorn | Nginx
            </div>

        </div>
    </body>
    </html>
    """)


urlpatterns = [
    path("", home)
]

application = get_wsgi_application()

