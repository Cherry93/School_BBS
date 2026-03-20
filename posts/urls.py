from django.urls import path, re_path
import posts.views as views
import posts.update as update
from .views import IndexView

app_name = 'posts'

urlpatterns = [
    path('index/', IndexView.as_view(), name='index'),
    # path('index/', views.posts, name='index'),
    re_path(r'^categories/(?P<pk>\d+)/$', views.categories, name='categories'),
    re_path(r'^tags/(?P<pk>\d+)/$', views.tags, name='tags'),
    re_path(r'^best/(?P<pk>\d+)/$', views.tags, name='best'),
    re_path(r'^detail/(?P<pk>\d+)/$', views.detail, name='detail'),
    path('add/', views.add_post, name='add'),

    # 个人页面
    re_path(r'^profile/(\d+)$', views.profile, name='profile'),
    re_path(r'^favorite/(\d+)$', views.favorite, name='favorite'),
    re_path(r'^like/(\d+)$', views.like, name='like'),
    re_path(r'^comment/(\d+)$', views.comment, name='comment'),
    re_path(r'^tranmite/(\d+)$', views.transmite, name='tranmite'),

    path('update_ava/', update.update_ava, name='update_ava'),
    path('update_name/', update.update_name, name='update_name'),
    path('update_ph/', update.update_ph, name='update_ph'),
    path('update_maj/', update.update_maj, name='update_maj'),
    path('update_qq/', update.update_qq, name='update_qq'),
    path('update_signature/', update.update_signature, name='update_signature'),

    path('favorite/', views.add_favorite, name='favorite'),
    path('like/', views.add_like, name='like'),
    path('transmit/', views.add_transmit, name='transmit'),

    path('search/', views.search, name='search'),
]
