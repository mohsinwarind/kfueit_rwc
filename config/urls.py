from django.urls import include, path

urlpatterns = [
    path("", include("club.urls")),
    path("team/", include("team.urls")),
    path("publications/", include("publications.urls")),
    path("events/", include("events.urls")),
    path("tabletalks/", include("tabletalk.urls")),
]
