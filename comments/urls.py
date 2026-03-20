from django.urls import path, re_path
from .views import post_comment, reply

app_name = 'comments'

urlpatterns = [
    re_path(r'^comment/post/(?P<post_pk>[0-9]+)/$', post_comment, name='post_comment'),
    re_path(r'^reply/(\d+)$', reply, name='reply'),
]
