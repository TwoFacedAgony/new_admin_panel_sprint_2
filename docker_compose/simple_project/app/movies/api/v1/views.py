from django.db.models import Prefetch
from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from django.views.generic.detail import BaseDetailView
from django.views.generic.list import BaseListView

from movies.models import FilmWork, PersonFilmWork, Roles


def serialize_movie(film: FilmWork) -> dict:
    actors = []
    directors = []
    writers = []
    for relation in film.personfilmwork_set.all():
        name = relation.person.full_name
        if relation.role == Roles.ACTOR:
            actors.append(name)
        elif relation.role == Roles.DIRECTOR:
            directors.append(name)
        elif relation.role == Roles.WRITER:
            writers.append(name)

    creation_date = film.creation_date.isoformat() if film.creation_date else None
    rating = film.rating if film.rating is not None else 0.0
    return {
        'id': str(film.id),
        'title': film.title,
        'description': film.description,
        'creation_date': creation_date,
        'rating': rating,
        'type': film.type,
        'genres': [genre.name for genre in film.genres.all()],
        'actors': actors,
        'directors': directors,
        'writers': writers,
    }


def movies_queryset():
    return FilmWork.objects.prefetch_related(
        'genres',
        Prefetch(
            'personfilmwork_set',
            queryset=PersonFilmWork.objects.select_related('person'),
        ),
    ).order_by('id')


@method_decorator(csrf_exempt, name='dispatch')
class MoviesListApi(BaseListView):
    model = FilmWork
    paginate_by = 50
    http_method_names = ['get']

    def get_queryset(self):
        return movies_queryset()

    def get(self, request, *args, **kwargs):
        self.object_list = self.get_queryset()
        paginator, page, object_list, _ = self.paginate_queryset(
            self.object_list,
            self.get_paginate_by(self.object_list),
        )
        payload = {
            'count': paginator.count,
            'total_pages': paginator.num_pages,
            'prev': page.previous_page_number() if page.has_previous() else None,
            'next': page.next_page_number() if page.has_next() else None,
            'results': [serialize_movie(film) for film in object_list],
        }
        return JsonResponse(payload)


@method_decorator(csrf_exempt, name='dispatch')
class MoviesDetailApi(BaseDetailView):
    model = FilmWork
    pk_url_kwarg = 'pk'
    http_method_names = ['get']

    def get_queryset(self):
        return movies_queryset()

    def get(self, request, *args, **kwargs):
        self.object = self.get_object()
        return JsonResponse(serialize_movie(self.object))
