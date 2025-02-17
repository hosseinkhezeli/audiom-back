from asgiref.sync import async_to_sync

from django.db import models
from django.conf import settings

from base.models import BaseModel
from base.utils import extract_language_specific_content_info
from page.consts import ContentTypeChoices
from artist.models import Artist
from track.models import Track
from album.models import Album
from slider.models import Slider, SliderBanner
from video.models import Video
from playlist.models import Playlist, PlaylistTag


class CustomPageManager(models.Manager):

    def full_page_base_queryset(self):
        self.get_queryset().prefetch_related(
            models.Prefetch(
                'rows',
            ).prefetch_related(
                models.Prefetch(
                    'tracks',
                    queryset=TrackRow.objects.select_related('track'),
                ),
                models.Prefetch(
                    'videos',
                    queryset=VideoRow.objects.select_related('video'),
                ),
                models.Prefetch(
                    'artists',
                    queryset=ArtistRow.objects.select_related('artist'),
                ),
                models.Prefetch(
                    'albums',
                    queryset=AlbumRow.objects.select_related('album'),
                ),
                models.Prefetch(
                    'playlists',
                    queryset=(
                        PlaylistRow.objects
                        .select_related('playlist')
                        .prefetch_related(
                            models.Prefetch(
                                "playlist__tags",
                                queryset=PlaylistTag.objects.select_related("tag"),
                            ),
                        ).annotate(
                            tag_type="tag__type",
                        )
                    )
                ),
                models.Prefetch(
                    'sliders',
                    queryset=(
                        SliderRow.objects
                        .select_related('slider')
                        .prefetch_related(
                            models.Prefetch(
                                "slider__banners",
                                queryset=SliderBanner.objects.select_related("banner"),
                            ),
                        )
                    ),
                ),
            )
        )


class Page(BaseModel):
    info = models.JSONField()
    objects = models.Manager()
    custom_objects = CustomPageManager()

    def __str__(self):
        return self.title
    

class Row(BaseModel):
    page = models.ForeignKey(Page, on_delete=models.CASCADE, related_name='rows')
    title = models.CharField(max_length=255)
    content_type = models.CharField(max_length=32, choices=ContentTypeChoices.choices)
    description = models.TextField(null=True, blank=True)
    sort_order = models.FloatField()
    tracks = models.ManyToManyField(Track, through='TrackRow')
    videos = models.ManyToManyField(Video, through='VideoRow')
    artists = models.ManyToManyField(Artist, through='ArtistRow')
    albums = models.ManyToManyField(Album, through='AlbumRow')
    playlists = models.ManyToManyField(Playlist, through='PlaylistRow')
    sliders = models.ManyToManyField(Slider, through='SliderRow')

    def __str__(self):
        return self.title
    

class BaseContentRow(BaseModel):

    class Meta:
        abstract = True
    
    def __str__(self):
        row_content_info = (
            async_to_sync(
                extract_language_specific_content_info
            )(self.row.info, settings.DEFAULT_CONTENT_LANGUAGE)
        )
        variable_content_info = (
            async_to_sync(
                extract_language_specific_content_info
            )(getattr(self, self.variable_content), settings.DEFAULT_CONTENT_LANGUAGE)
        )
        return (
            row_content_info.get("title") 
            + ' - ' 
            + variable_content_info.get("title")
        )


class TrackRow(BaseContentRow):

    row = models.ForeignKey(Row, on_delete=models.CASCADE, related_name='tracks')
    track = models.ForeignKey(Track, on_delete=models.CASCADE, related_name='rows')

    class Meta:
        constraints = (
            models.UniqueConstraint(
                fields=['row', 'track'], name='unique_track_row'
            )
        )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.variable_content = 'track'
        

class VideoRow(BaseContentRow):
    
    row = models.ForeignKey(Row, on_delete=models.CASCADE, related_name='videos')
    video = models.ForeignKey(Video, on_delete=models.CASCADE, related_name='rows')

    class Meta:
        constraints = (
            models.UniqueConstraint(
                fields=['row', 'video'], name='unique_video_row'
            )
        )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.variable_content = 'video'
    

class ArtistRow(BaseContentRow):

    row = models.ForeignKey(Row, on_delete=models.CASCADE, related_name='artists')
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE, related_name='rows')

    class Meta:
        constraints = (
            models.UniqueConstraint(
                fields=['row', 'artist'], name='unique_artist_row'
            )
        )
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.variable_content = 'artist'


class AlbumRow(BaseContentRow):
    
    row = models.ForeignKey(Row, on_delete=models.CASCADE, related_name='albums')
    album = models.ForeignKey(Album, on_delete=models.CASCADE, related_name='rows')

    class Meta:
        constraints = (
            models.UniqueConstraint(
                fields=['row', 'album'], name='unique_album_row'
            )
        )
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.variable_content = 'album'


class PlaylistRow(BaseContentRow):

    row = models.ForeignKey(Row, on_delete=models.CASCADE, related_name='playlists')
    playlist = models.ForeignKey(
        Playlist, on_delete=models.CASCADE, related_name='rows'
    )
    
    class Meta:
        constraints = (
            models.UniqueConstraint(
                fields=['row', 'playlist'], name='unique_playlist_row'
            )
        )
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.variable_content = 'playlist'


class SliderRow(BaseContentRow):

    row = models.ForeignKey(Row, on_delete=models.CASCADE, related_name='sliders')
    slider = models.ForeignKey(Slider, on_delete=models.CASCADE, related_name='rows')
    
    class Meta:
        constraints = (
            models.UniqueConstraint(
                fields=['row', 'slider'], name='unique_slider_row'
            )
        )
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.variable_content = 'slider'
