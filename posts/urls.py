from django.urls import re_path
import posts.views as views
import posts.update as update
from .views import IndexView
app_name = 'posts'

urlpatterns = [
    re_path(r'^index/$', IndexView.as_view(), name='index'),
    re_path(r'^categories/(?P<pk>\d+)/$', views.categories, name='categories'),
    re_path(r'^tags/(?P<pk>\d+)/$', views.tags, name='tags'),
    re_path(r'^best/(?P<pk>\d+)/$', views.tags, name='best'),
    re_path(r'^detail/(?P<pk>\d+)/$', views.detail, name='detail'),
    re_path(r'^add/$', views.add_post, name='add'),

    # 个人页面
    re_path(r'^profile/(\d+)$', views.profile, name='profile'),
    re_path(r'^favorite/(\d+)$', views.favorite, name='favorite'),
    re_path(r'^like/(\d+)$', views.like, name='like'),
    re_path(r'^comment/(\d+)$', views.comment, name='comment'),
    re_path(r'^tranmite/(\d+)$', views.transmite, name='tranmite'),

    re_path(r'^update_ava/$', update.update_ava, name='update_ava'),
    re_path(r'^update_name/$', update.update_name, name='update_name'),
    re_path(r'^update_ph/$', update.update_ph, name='update_ph'),
    re_path(r'^update_maj/$', update.update_maj, name='update_maj'),
    re_path(r'^update_qq/$', update.update_qq, name='update_qq'),
    re_path(r'^update_signature/$', update.update_signature, name='update_signature'),

    re_path(r'^favorite/$', views.add_favorite, name='favorite'),
    re_path(r'^like/$', views.add_like, name='like'),
    re_path(r'^transmit/$', views.add_transmit, name='transmit'),

    re_path(r'^search/$', views.search, name='search'),
]